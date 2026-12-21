#!/usr/bin/env python3
"""Post-render corrections for docs/images/real/v2. Deterministic, no generation.

Each correction starts from the renderer's own first-valid output (kept
privately; its SHA-256 is recorded in docs/images/real/v2/RECORD.md) and does
one documented thing:

  river   the renderer set the page line with a doubled comma. The line's pixels
          are inpainted from the surrounding water (OpenCV Telea) and the exact
          line is typeset in Noto Sans CJK TC at the same place and size.
  basket  the banknote serial areas get a soft Gaussian blur, limited to two
          rectangles with feathered edges, so no serial fragment stays legible.
  basket-source
          the published source panel: Eric's original photo scaled to 975x1300
          with the same soft blur on both serial numbers. No EXIF is written.

    python3 tools/correct_real_pages.py river  RAW.png  docs/images/real/v2/S1-river.jpg  --font NotoSansCJKtc-Regular.otf
    python3 tools/correct_real_pages.py basket RAW.png  docs/images/real/v2/04-basket.jpg

Requires Pillow, numpy and opencv-python-headless.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

JPEG_QUALITY = 88

RIVER_LINE = "船一開，水一讓，江水分出一條路"
RIVER_TEXT_BOX = (30, 948, 362, 980)  # x0, y0, x1, y1 around the rendered line
RIVER_TEXT_LEFT = 38
RIVER_TEXT_WIDTH = 312  # measured width of the rendered line
RIVER_TEXT_TOP = 954
RIVER_INK = (234, 236, 236)  # mean colour of the rendered glyphs

BASKET_SERIALS = [(290, 669, 400, 697), (578, 616, 715, 696)]
BASKET_SOURCE_SIZE = (975, 1300)
BASKET_SOURCE_SERIALS = [(254, 664, 330, 697), (504, 649, 584, 679)]
BASKET_BLUR = 7
BASKET_FEATHER = 6


def fail(message: str) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(2)


def load(path: Path, size: tuple[int, int]) -> np.ndarray:
    if not path.is_file():
        fail(f"raw render not found: {path}")
    with Image.open(path) as image:
        if image.size != size:
            fail(f"{path.name} is {image.size}, expected {size}: is this the right render?")
        return np.asarray(image.convert("RGB")).copy()


def save(array: np.ndarray, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(array).save(out, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)


def river(raw: Path, out: Path, font_path: Path) -> None:
    page = load(raw, (1536, 1024))
    x0, y0, x1, y1 = RIVER_TEXT_BOX
    region = page[y0:y1, x0:x1]
    glyphs = (region.min(axis=2) > 120).astype(np.uint8) * 255
    glyphs = cv2.dilate(glyphs, np.ones((5, 5), np.uint8))
    mask = np.zeros(page.shape[:2], np.uint8)
    mask[y0:y1, x0:x1] = glyphs
    bgr = cv2.inpaint(np.ascontiguousarray(page[:, :, ::-1]), mask, 5, cv2.INPAINT_TELEA)
    image = Image.fromarray(np.ascontiguousarray(bgr[:, :, ::-1]))

    if not font_path.is_file():
        fail(f"font not found: {font_path}")
    size = 8
    while size < 64:  # bounded: grow until the line is as wide as the rendered one
        font = ImageFont.truetype(str(font_path), size + 1)
        if font.getlength(RIVER_LINE) > RIVER_TEXT_WIDTH:
            break
        size += 1
    font = ImageFont.truetype(str(font_path), size)
    top_offset = font.getbbox(RIVER_LINE)[1]
    ImageDraw.Draw(image).text((RIVER_TEXT_LEFT, RIVER_TEXT_TOP - top_offset), RIVER_LINE,
                               font=font, fill=RIVER_INK)
    save(np.asarray(image), out)
    print(f"river: font size {size}px, wrote {out}")


def soft_blur(image: Image.Image, boxes, out: Path) -> None:
    blurred = image.filter(ImageFilter.GaussianBlur(BASKET_BLUR))
    mask = Image.new("L", image.size, 0)
    draw = ImageDraw.Draw(mask)
    for box in boxes:
        draw.rectangle(box, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(BASKET_FEATHER))
    save(np.asarray(Image.composite(blurred, image, mask)), out)


def basket_source(original: Path, out: Path) -> None:
    if not original.is_file():
        fail(f"original photo not found: {original}")
    with Image.open(original) as image:
        if image.size != (1500, 2000):
            fail(f"{original.name} is {image.size}, expected (1500, 2000)")
        scaled = image.convert("RGB").resize(BASKET_SOURCE_SIZE, Image.LANCZOS)
    soft_blur(scaled, BASKET_SOURCE_SERIALS, out)
    print(f"basket-source: blurred {len(BASKET_SOURCE_SERIALS)} serial areas, wrote {out}")


def basket(raw: Path, out: Path) -> None:
    page = load(raw, (1122, 1402))
    soft_blur(Image.fromarray(page), BASKET_SERIALS, out)
    print(f"basket: blurred {len(BASKET_SERIALS)} serial areas, wrote {out}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page", choices=["river", "basket", "basket-source"])
    parser.add_argument("raw", type=Path, help="the renderer's first-valid output")
    parser.add_argument("out", type=Path)
    parser.add_argument("--font", type=Path, help="Noto Sans CJK TC Regular (river only)")
    args = parser.parse_args()
    digest = hashlib.sha256(args.raw.read_bytes()).hexdigest() if args.raw.is_file() else "missing"
    print(f"raw sha256: {digest}")
    if args.page == "river":
        if args.font is None:
            fail("river needs --font")
        river(args.raw, args.out, args.font)
    elif args.page == "basket":
        basket(args.raw, args.out)
    else:
        basket_source(args.raw, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
