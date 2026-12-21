#!/usr/bin/env python3
"""Put the source photograph's subject back into a rendered page, pixel for pixel.

A generative renderer asked to "keep the subject" still redraws it. This tool
takes the source photo, the rendered page and a subject mask, places the
source's own pixels into the page, and proves it: inside the protected region
the published page is byte-identical to the source.

Subcommands

    mask       make a subject mask (GrabCut from a box, or rembg if installed)
    composite  align source to render, paste the subject, write page + report
    verify     check that a page carries the source subject unchanged
    check      verify every entry in a manifest (used by CI)

Alignment modes for ``composite``

    identity   render and source are the same size and the subject did not move
    resize     render is the same framing at another resolution
    features   the renderer moved or rescaled the subject; estimated with ORB
               features + RANSAC (needs OpenCV). Rotation is refused.
    manual     you give --scale and --offset

The subject is never resampled. When the render is at another scale, the
*render* is resampled to the source's scale instead, so the output page can be
a different size from the render. See docs/PIXEL-TRUE.md for the limits.

Requires Pillow and numpy; OpenCV only for ``mask --method grabcut`` and
``--align features``; rembg only for ``mask --method rembg``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# Bounds. Anything above these is refused instead of being slowly processed.
MAX_PIXELS = 40_000_000  # per input image
MAX_FEATHER = 64  # px
ORB_FEATURES = 4000
RANSAC_MAX_ITERS = 2000
RANSAC_THRESHOLD = 3.0  # px
MIN_INLIERS = 12
MAX_ROTATION_DEG = 1.5
SCALE_SNAP = 0.004  # |scale - 1| below this is treated as exactly 1
GRABCUT_ITERS = 5
LOSSLESS_SUFFIXES = {".png", ".webp"}

Image.MAX_IMAGE_PIXELS = MAX_PIXELS


class PixelTrueError(Exception):
    """A problem with the inputs. The message says what to change."""


# ---------------------------------------------------------------- image io --


def load_rgb(path: Path, role: str) -> np.ndarray:
    return _load(path, role, "RGB")


def load_rgba(path: Path, role: str) -> np.ndarray:
    return _load(path, role, "RGBA")


def _load(path: Path, role: str, mode: str) -> np.ndarray:
    path = Path(path)
    if not path.is_file():
        raise PixelTrueError(f"{role} not found: {path}")
    try:
        with Image.open(path) as image:
            if image.width * image.height > MAX_PIXELS:
                raise PixelTrueError(
                    f"{role} is {image.width}x{image.height}; the limit is {MAX_PIXELS} pixels"
                )
            image.load()
            return np.asarray(image.convert(mode)).copy()
    except Image.DecompressionBombError as exc:
        raise PixelTrueError(f"{role} is too large: {exc}") from exc
    except OSError as exc:
        raise PixelTrueError(f"{role} could not be read as an image: {path} ({exc})") from exc


def load_mask(path: Path, shape: tuple[int, int]) -> np.ndarray:
    """Return a boolean mask. White (>=128) is subject. Uses alpha if present."""
    path = Path(path)
    if not path.is_file():
        raise PixelTrueError(f"mask not found: {path}")
    with Image.open(path) as image:
        image.load()
        if image.mode in ("RGBA", "LA") or "transparency" in image.info:
            channel = image.convert("RGBA").getchannel("A")
        else:
            channel = image.convert("L")
        mask = np.asarray(channel) >= 128
    if mask.shape != shape:
        raise PixelTrueError(
            f"mask is {mask.shape[1]}x{mask.shape[0]} but the source is {shape[1]}x{shape[0]}; "
            "the mask must be drawn on the source photo"
        )
    if not mask.any():
        raise PixelTrueError(f"mask is empty (no pixel >= 128): {path}")
    return mask


def save_image(array: np.ndarray, path: Path, *, allow_lossy: bool = False) -> None:
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix not in LOSSLESS_SUFFIXES and not allow_lossy:
        raise PixelTrueError(
            f"{path.name}: {suffix or 'no extension'} is lossy or unknown; a lossy page cannot be "
            "pixel-identical. Use .png or .webp (written lossless)"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    image = Image.fromarray(array)
    if suffix == ".webp":
        image.save(path, "WEBP", lossless=True, quality=100, method=6, exact=True)
    elif suffix == ".png":
        image.save(path, "PNG", optimize=True)
    else:
        image.convert("RGB").save(path, quality=90, optimize=True)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


# ------------------------------------------------------------------- masks --


def protected_core(mask: np.ndarray, feather: int) -> np.ndarray:
    """The part of the mask that stays exact after feathering: mask eroded by `feather`."""
    if feather == 0:
        return mask
    image = Image.fromarray(mask.astype(np.uint8) * 255)
    eroded = image.filter(ImageFilter.MinFilter(2 * feather + 1))
    core = np.asarray(eroded) >= 128
    if not core.any():
        raise PixelTrueError(
            f"feather {feather}px erodes the whole mask; use a smaller --feather"
        )
    return core


def blend_alpha(mask: np.ndarray, feather: int) -> np.ndarray:
    """uint8 alpha: 255 on the protected core, a soft ramp across the feather band."""
    core = protected_core(mask, feather)
    if feather == 0:
        return core.astype(np.uint8) * 255
    soft = Image.fromarray(mask.astype(np.uint8) * 255).filter(
        ImageFilter.GaussianBlur(feather / 2)
    )
    alpha = np.asarray(soft).astype(np.uint8).copy()
    alpha[core] = 255
    return alpha


def make_mask_grabcut(source: np.ndarray, box: tuple[int, int, int, int]) -> np.ndarray:
    cv2 = _require_cv2("mask --method grabcut")
    height, width = source.shape[:2]
    x, y, w, h = box
    if w <= 1 or h <= 1 or x < 0 or y < 0 or x + w > width or y + h > height:
        raise PixelTrueError(f"--box {box} is not inside the {width}x{height} source")
    cv2.setRNGSeed(0)
    labels = np.zeros((height, width), np.uint8)
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    bgr = np.ascontiguousarray(source[:, :, ::-1])
    cv2.grabCut(bgr, labels, (x, y, w, h), bgd, fgd, GRABCUT_ITERS, cv2.GC_INIT_WITH_RECT)
    mask = (labels == cv2.GC_FGD) | (labels == cv2.GC_PR_FGD)
    if not mask.any():
        raise PixelTrueError("GrabCut found no subject inside --box; draw the mask by hand")
    return _largest_component(mask)


def make_mask_rembg(source_path: Path) -> np.ndarray:
    try:
        from rembg import remove  # type: ignore
    except ImportError as exc:
        raise PixelTrueError(
            "rembg is not installed (pip install rembg). It downloads a model on first use, "
            "so it is not used in CI. Use --method grabcut or draw the mask by hand"
        ) from exc
    with Image.open(source_path) as image:
        cutout = remove(image.convert("RGB"))
    mask = np.asarray(cutout.getchannel("A")) >= 128
    if not mask.any():
        raise PixelTrueError("rembg found no subject; use --method grabcut or draw the mask")
    return mask


def _largest_component(mask: np.ndarray) -> np.ndarray:
    cv2 = _require_cv2("mask cleanup")
    count, labels, stats, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    if count > 2:
        largest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        mask = labels == largest
    # Fill holes: background not reachable from the image border is subject.
    outside = np.zeros((mask.shape[0] + 4, mask.shape[1] + 4), np.uint8)
    canvas = np.pad(mask.astype(np.uint8) * 255, 1)
    cv2.floodFill(canvas, outside, (0, 0), 128)
    return canvas[1:-1, 1:-1] != 128


def _require_cv2(feature: str):
    try:
        import cv2  # type: ignore
    except ImportError as exc:
        raise PixelTrueError(
            f"{feature} needs OpenCV (pip install opencv-python-headless)"
        ) from exc
    return cv2


# --------------------------------------------------------------- alignment --


@dataclass
class Placement:
    """Where the source subject sits on the output page.

    scale: render pixels per source pixel. The render is resampled by 1/scale so
    the subject can be pasted at 1:1. offset: integer top-left of the source
    frame on the output page (may be negative; only the subject must fit).
    """

    method: str
    scale: float
    offset: tuple[int, int]
    page_size: tuple[int, int]
    inliers: int | None = None
    rotation_deg: float | None = None


def align(source: np.ndarray, render: np.ndarray, mask: np.ndarray, method: str,
          scale: float | None = None, offset: tuple[int, int] | None = None) -> Placement:
    sh, sw = source.shape[:2]
    rh, rw = render.shape[:2]

    if method == "identity":
        if (sw, sh) != (rw, rh):
            raise PixelTrueError(
                f"--align identity needs equal sizes; source {sw}x{sh}, render {rw}x{rh}. "
                "Try --align resize or --align features"
            )
        return Placement("identity", 1.0, (0, 0), (rw, rh))

    if method == "resize":
        sx, sy = rw / sw, rh / sh
        if abs(sx - sy) / max(sx, sy) > 0.01:
            raise PixelTrueError(
                f"--align resize needs the same aspect ratio; source {sw}x{sh}, render {rw}x{rh}. "
                "The renderer reframed the page: try --align features"
            )
        return _placement("resize", (sx + sy) / 2, (0.0, 0.0), (rw, rh))

    if method == "manual":
        if scale is None or offset is None:
            raise PixelTrueError("--align manual needs --scale and --offset")
        if scale <= 0:
            raise PixelTrueError("--scale must be positive")
        return _placement("manual", scale, (float(offset[0]), float(offset[1])), (rw, rh))

    if method == "features":
        return _align_features(source, render, mask)

    raise PixelTrueError(f"unknown --align {method!r}")


def _placement(method: str, scale: float, translation: tuple[float, float],
               render_size: tuple[int, int], **extra) -> Placement:
    """Turn a source->render similarity (scale, translation) into a 1:1 placement."""
    if abs(scale - 1.0) < SCALE_SNAP:
        scale = 1.0
    rw, rh = render_size
    page = (max(1, round(rw / scale)), max(1, round(rh / scale)))
    offset = (round(translation[0] / scale), round(translation[1] / scale))
    return Placement(method, scale, offset, page, **extra)


def _align_features(source: np.ndarray, render: np.ndarray, mask: np.ndarray) -> Placement:
    cv2 = _require_cv2("--align features")
    cv2.setRNGSeed(0)
    orb = cv2.ORB_create(nfeatures=ORB_FEATURES)
    src_gray = cv2.cvtColor(np.ascontiguousarray(source), cv2.COLOR_RGB2GRAY)
    dst_gray = cv2.cvtColor(np.ascontiguousarray(render), cv2.COLOR_RGB2GRAY)
    # Look for keypoints on the subject only: the background is expected to change.
    region = cv2.dilate(mask.astype(np.uint8) * 255, np.ones((9, 9), np.uint8))
    kp_src, des_src = orb.detectAndCompute(src_gray, region)
    kp_dst, des_dst = orb.detectAndCompute(dst_gray, None)
    if des_src is None or des_dst is None or len(kp_src) < MIN_INLIERS:
        raise PixelTrueError(
            "too few features on the subject to align; use --align manual with --scale/--offset"
        )
    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = sorted(matcher.match(des_src, des_dst), key=lambda m: (m.distance, m.queryIdx))
    if len(matches) < MIN_INLIERS:
        raise PixelTrueError(
            f"only {len(matches)} feature matches between source and render; "
            "the renderer changed the subject too much to align automatically. "
            "Use --align manual"
        )
    src_pts = np.float32([kp_src[m.queryIdx].pt for m in matches])
    dst_pts = np.float32([kp_dst[m.trainIdx].pt for m in matches])
    matrix, inliers = cv2.estimateAffinePartial2D(
        src_pts, dst_pts, method=cv2.RANSAC, ransacReprojThreshold=RANSAC_THRESHOLD,
        maxIters=RANSAC_MAX_ITERS, confidence=0.995, refineIters=10,
    )
    count = int(inliers.sum()) if inliers is not None else 0
    if matrix is None or count < MIN_INLIERS:
        raise PixelTrueError(
            f"RANSAC kept {count} inliers (need {MIN_INLIERS}); alignment is not trustworthy. "
            "Use --align manual"
        )
    a, b = float(matrix[0, 0]), float(matrix[1, 0])
    scale = math.hypot(a, b)
    rotation = math.degrees(math.atan2(b, a))
    if abs(rotation) > MAX_ROTATION_DEG:
        raise PixelTrueError(
            f"the renderer rotated the subject by {rotation:.1f} degrees; rotation cannot be undone "
            "without resampling the subject, so it is not supported"
        )
    translation = (float(matrix[0, 2]), float(matrix[1, 2]))
    return _placement("features", scale, translation, (render.shape[1], render.shape[0]),
                      inliers=count, rotation_deg=round(rotation, 3))


def page_background(render: np.ndarray, placement: Placement) -> np.ndarray:
    if placement.scale == 1.0 and placement.page_size == (render.shape[1], render.shape[0]):
        return render.copy()
    with Image.fromarray(render) as image:
        return np.asarray(image.resize(placement.page_size, Image.LANCZOS)).copy()


def _subject_window(mask_shape: tuple[int, int], mask: np.ndarray, offset: tuple[int, int],
                    page_size: tuple[int, int]) -> tuple[slice, slice, slice, slice]:
    """Slices (page_y, page_x, src_y, src_x) covering the source frame on the page.

    Raises if any subject pixel would land off the page.
    """
    sh, sw = mask_shape
    pw, ph = page_size
    ox, oy = offset
    ys, xs = np.nonzero(mask)
    top, bottom = ys.min() + oy, ys.max() + oy
    left, right = xs.min() + ox, xs.max() + ox
    if top < 0 or left < 0 or bottom >= ph or right >= pw:
        raise PixelTrueError(
            f"at offset {offset} the subject falls outside the {pw}x{ph} page; "
            "check the alignment"
        )
    y0, x0 = max(0, oy), max(0, ox)
    y1, x1 = min(ph, oy + sh), min(pw, ox + sw)
    return slice(y0, y1), slice(x0, x1), slice(y0 - oy, y1 - oy), slice(x0 - ox, x1 - ox)


# ------------------------------------------------------- composite / verify --


@dataclass
class Verification:
    protected_pixels: int
    mismatched_pixels: int
    max_abs_diff: int
    mean_abs_diff: float

    @property
    def passed(self) -> bool:
        return self.protected_pixels > 0 and self.mismatched_pixels == 0


def composite(source: np.ndarray, render: np.ndarray, mask: np.ndarray, placement: Placement,
              feather: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (page, background) where page carries the source subject at 1:1."""
    if not 0 <= feather <= MAX_FEATHER:
        raise PixelTrueError(f"--feather must be between 0 and {MAX_FEATHER}")
    background = page_background(render, placement)
    alpha = blend_alpha(mask, feather)
    py, px, sy, sx = _subject_window(mask.shape, alpha > 0, placement.offset, placement.page_size)
    page = background.copy()
    a = alpha[sy, sx].astype(np.uint32)[..., None]
    src = source[sy, sx].astype(np.uint32)
    bg = background[py, px].astype(np.uint32)
    # Integer blend: where a == 255 this returns src exactly.
    page[py, px] = ((src * a + bg * (255 - a) + 127) // 255).astype(np.uint8)
    return page, background


def verify(source: np.ndarray, page: np.ndarray, protected: np.ndarray,
           offset: tuple[int, int]) -> tuple[Verification, np.ndarray]:
    """Compare page and source over the protected region. Returns (result, per-pixel diff)."""
    page_size = (page.shape[1], page.shape[0])
    py, px, sy, sx = _subject_window(protected.shape, protected, offset, page_size)
    region = protected[sy, sx]
    diff = np.abs(page[py, px].astype(np.int16) - source[sy, sx].astype(np.int16)).max(axis=2)
    inside = diff[region]
    result = Verification(
        protected_pixels=int(region.sum()),
        mismatched_pixels=int((inside > 0).sum()),
        max_abs_diff=int(inside.max()) if inside.size else 0,
        mean_abs_diff=round(float(inside.mean()), 4) if inside.size else 0.0,
    )
    full = np.full(page.shape[:2], -1, np.int16)  # -1 = not protected
    window = full[py, px]
    window[region] = diff[region]
    return result, full


def heatmap(page: np.ndarray, diff: np.ndarray) -> np.ndarray:
    """Dimmed page; protected pixels green when identical, red (brighter = larger) when not."""
    gray = (page.astype(np.float32) @ np.float32([0.299, 0.587, 0.114])) * 0.35
    out = np.repeat(gray[..., None], 3, axis=2).astype(np.uint8)
    same = diff == 0
    changed = diff > 0
    out[same] = (0, 168, 96)
    level = np.clip(110 + diff[changed].astype(np.int32) * 4, 110, 255).astype(np.uint8)
    out[changed] = np.stack([level, np.zeros_like(level), np.zeros_like(level)], axis=1)
    return out


def board(panels: list[tuple[np.ndarray, str]], height: int = 560) -> np.ndarray:
    """Side-by-side panels with a caption strip. Deterministic: default bitmap font only."""
    gap, caption_h = 16, 40
    scaled = []
    for array, label in panels:
        with Image.fromarray(array) as image:
            width = max(1, round(image.width * height / image.height))
            scaled.append((image.resize((width, height), Image.LANCZOS), label))
    total = sum(image.width for image, _ in scaled) + gap * (len(scaled) + 1)
    sheet = Image.new("RGB", (total, height + caption_h + 2 * gap), "#F2F0EB")
    draw = ImageDraw.Draw(sheet)
    font = _caption_font()
    x = gap
    for image, label in scaled:
        sheet.paste(image, (x, gap))
        draw.text((x, gap + height + 10), label, fill="#111111", font=font)
        x += image.width + gap
        image.close()
    return np.asarray(sheet).copy()


def _caption_font():
    from PIL import ImageFont

    try:
        return ImageFont.load_default(size=18)
    except TypeError:  # Pillow without FreeType
        return ImageFont.load_default()


# --------------------------------------------------------------------- cli --


def _pair(text: str, kind=int) -> tuple:
    try:
        a, b = (kind(part) for part in text.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"expected two comma-separated numbers, got {text!r}") from exc
    return a, b


def _box(text: str) -> tuple[int, int, int, int]:
    try:
        x, y, w, h = (int(part) for part in text.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"expected x,y,w,h, got {text!r}") from exc
    return x, y, w, h


def cmd_mask(args: argparse.Namespace) -> int:
    source = load_rgb(args.source, "source")
    if args.method == "grabcut":
        if args.box is None:
            raise PixelTrueError("--method grabcut needs --box x,y,w,h around the subject")
        mask = make_mask_grabcut(source, args.box)
    else:
        mask = make_mask_rembg(args.source)
    save_image(mask.astype(np.uint8) * 255, args.out)
    print(f"mask: {args.out}  ({int(mask.sum())} subject pixels). Check it by eye; edit it by hand if needed.")
    return 0


def cmd_composite(args: argparse.Namespace) -> int:
    source = load_rgb(args.source, "source")
    render = load_rgb(args.render, "render")
    mask = load_mask(args.mask, source.shape[:2])
    placement = align(source, render, mask, args.align, args.scale, args.offset)
    page, background = composite(source, render, mask, placement, args.feather)
    save_image(page, args.out)

    protected = protected_core(mask, args.feather)
    before, before_diff = verify(source, background, protected, placement.offset)
    after, after_diff = verify(source, page, protected, placement.offset)
    if not after.passed:  # would be a bug in this tool, not in the inputs
        raise PixelTrueError(f"internal error: composite is not pixel-true ({after})")

    report = {
        "source": str(args.source), "source_sha256": sha256(args.source),
        "render": str(args.render), "render_sha256": sha256(args.render),
        "mask": str(args.mask), "page": str(args.out), "page_sha256": sha256(args.out),
        "feather": args.feather, "placement": asdict(placement),
        "render_vs_source": asdict(before), "page_vs_source": asdict(after),
    }
    if args.heatmap:
        save_image(heatmap(page, after_diff), args.heatmap)
    if args.board:
        save_image(board([
            (background, "render (resampled to source scale)" if placement.scale != 1 else "render"),
            (heatmap(background, before_diff),
             f"render vs photo: {before.mismatched_pixels:,} of {before.protected_pixels:,} px differ"),
            (page, "composited page"),
            (heatmap(page, after_diff),
             f"page vs photo: {after.mismatched_pixels:,} of {after.protected_pixels:,} px differ"),
        ]), args.board, allow_lossy=True)
    if args.report:
        Path(args.report).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"placement": asdict(placement), "render_vs_source": asdict(before),
                      "page_vs_source": asdict(after)}, indent=2))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    result = verify_files(args.source, args.mask, args.page, args.offset, args.feather, args.heatmap)
    print(json.dumps(asdict(result) | {"passed": result.passed}, indent=2))
    return 0 if result.passed else 1


def verify_files(source_path: Path, mask_path: Path, page_path: Path, offset: tuple[int, int],
                 feather: int, heatmap_out: Path | None = None) -> Verification:
    source = load_rgb(source_path, "source")
    mask = load_mask(mask_path, source.shape[:2])
    page = load_rgb(page_path, "page")
    result, diff = verify(source, page, protected_core(mask, feather), offset)
    if heatmap_out:
        save_image(heatmap(page, diff), heatmap_out)
    return result


def cmd_check(args: argparse.Namespace) -> int:
    manifest_path = Path(args.manifest)
    try:
        entries = json.loads(manifest_path.read_text(encoding="utf-8"))["pages"]
    except (OSError, ValueError, KeyError) as exc:
        raise PixelTrueError(f"cannot read manifest {manifest_path}: {exc}") from exc
    base = manifest_path.parent
    failures = 0
    for entry in entries:
        page = base / entry["page"]
        if page.suffix.lower() not in LOSSLESS_SUFFIXES:
            print(f"FAIL {entry['page']}: lossy format cannot be pixel-identical")
            failures += 1
            continue
        result = verify_files(base / entry["source"], base / entry["mask"], page,
                              tuple(entry["offset"]), int(entry.get("feather", 0)))
        status = "ok  " if result.passed else "FAIL"
        print(f"{status} {entry['page']}: {result.mismatched_pixels} of "
              f"{result.protected_pixels} protected pixels differ (max diff {result.max_abs_diff})")
        failures += 0 if result.passed else 1
    if not entries:
        raise PixelTrueError(f"manifest {manifest_path} lists no pages")
    return 1 if failures else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("mask", help="make a subject mask from the source photo")
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--method", choices=["grabcut", "rembg"], default="grabcut")
    p.add_argument("--box", type=_box, help="x,y,w,h around the subject (grabcut)")
    p.add_argument("--out", type=Path, required=True)
    p.set_defaults(func=cmd_mask)

    p = sub.add_parser("composite", help="paste the source subject into the render")
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--render", type=Path, required=True)
    p.add_argument("--mask", type=Path, required=True)
    p.add_argument("--align", choices=["identity", "resize", "features", "manual"], default="identity")
    p.add_argument("--scale", type=float, help="manual: render pixels per source pixel")
    p.add_argument("--offset", type=lambda t: _pair(t, float), help="manual: x,y of the source origin in render pixels")
    p.add_argument("--feather", type=int, default=0, help="edge blend width in px (inside the mask)")
    p.add_argument("--out", type=Path, required=True, help="composited page (.png or .webp)")
    p.add_argument("--heatmap", type=Path)
    p.add_argument("--board", type=Path, help="before/after board (any format)")
    p.add_argument("--report", type=Path, help="JSON report with hashes and placement")
    p.set_defaults(func=cmd_composite)

    p = sub.add_parser("verify", help="check one page against the source subject")
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--mask", type=Path, required=True)
    p.add_argument("--page", type=Path, required=True)
    p.add_argument("--offset", type=_pair, default=(0, 0), help="x,y of the source origin on the page")
    p.add_argument("--feather", type=int, default=0)
    p.add_argument("--heatmap", type=Path)
    p.set_defaults(func=cmd_verify)

    p = sub.add_parser("check", help="verify every page in a manifest")
    p.add_argument("manifest", type=Path)
    p.set_defaults(func=cmd_check)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except PixelTrueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
