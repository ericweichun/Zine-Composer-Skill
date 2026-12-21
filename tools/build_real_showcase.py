#!/usr/bin/env python3
"""Build the README boards and the social preview from docs/images/real/v2.

Deterministic: the same inputs and font give the same bytes. Nothing here is
generated; pages and source panels are only scaled and placed.

    python3 tools/build_real_showcase.py --font /path/to/NotoSansCJKtc-Regular.otf

Outputs (docs/images/real/):
    issue-book.jpg          the five-page issue laid out as a book: cover, 02-03, 04-05
    issue-sources.jpg       each page under the photo it came from
    river-2up.jpg           S1 source and page
    cathedral-2up.jpg       S2 source and page
and docs/images/social-preview.png (1280x640, under 1 MB).

Requires Pillow.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
V2 = ROOT / "docs" / "images" / "real" / "v2"
OUT = ROOT / "docs" / "images" / "real"
SOCIAL = ROOT / "docs" / "images" / "social-preview.png"

PAGES = ["01-tower", "02-moon", "03-guabao", "04-basket", "05-cutlet"]
SOURCES = ["source-01", "source-02", "source-03", "source-04", "source-05"]

TABLE = "#2B2A28"
PAPER_SHADOW = (0, 0, 0, 120)
LIGHT = "#F2F0EB"
INK = "#151515"
QUALITY = 86


def page(name: str) -> Image.Image:
    path = V2 / f"{name}.jpg"
    if not path.is_file():
        print(f"error: missing {path.relative_to(ROOT)}", file=sys.stderr)
        raise SystemExit(2)
    with Image.open(path) as image:
        return image.convert("RGB")


def fit_height(image: Image.Image, height: int) -> Image.Image:
    return image.resize((round(image.width * height / image.height), height), Image.LANCZOS)


def shadowed(canvas: Image.Image, item: Image.Image, xy: tuple[int, int], blur: int = 14) -> None:
    shadow = Image.new("RGBA", (item.width + 4 * blur, item.height + 4 * blur), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((2 * blur, 2 * blur, 2 * blur + item.width, 2 * blur + item.height),
                                     fill=PAPER_SHADOW)
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste(shadow, (xy[0] - 2 * blur + blur // 2, xy[1] - 2 * blur + blur), shadow)
    canvas.paste(item, xy)


def spread(left: Image.Image, right: Image.Image) -> Image.Image:
    sheet = Image.new("RGB", (left.width + right.width, left.height))
    sheet.paste(left, (0, 0))
    sheet.paste(right, (left.width, 0))
    # A gutter: a soft fold shadow either side of the spine.
    fold = Image.new("L", (40, left.height), 0)
    draw = ImageDraw.Draw(fold)
    for x in range(40):
        draw.line((x, 0, x, left.height), fill=int(70 * (1 - abs(x - 20) / 20) ** 2))
    shade = Image.new("RGB", fold.size, (0, 0, 0))
    sheet.paste(shade, (left.width - 20, 0), fold)
    return sheet


def issue_book(height: int = 600) -> Image.Image:
    cover = fit_height(page(PAGES[0]), height)
    s1 = spread(fit_height(page(PAGES[1]), height), fit_height(page(PAGES[2]), height))
    s2 = spread(fit_height(page(PAGES[3]), height), fit_height(page(PAGES[4]), height))
    gap, margin = 56, 48
    width = cover.width + s1.width + s2.width + 2 * gap + 2 * margin
    canvas = Image.new("RGB", (width, height + 2 * margin), TABLE)
    x = margin
    for item in (cover, s1, s2):
        shadowed(canvas, item, (x, margin))
        x += item.width + gap
    return canvas


def labelled_grid(pairs: list[tuple[Image.Image, Image.Image]], cell_h: int, font, labels) -> Image.Image:
    gap, margin, label_h = 24, 32, 34
    tops = [fit_height(a, cell_h) for a, _ in pairs]
    bottoms = [fit_height(b, cell_h) for _, b in pairs]
    col_w = [max(t.width, b.width) for t, b in zip(tops, bottoms)]
    width = sum(col_w) + gap * (len(pairs) - 1) + 2 * margin
    height = 2 * cell_h + gap + label_h * 2 + 2 * margin
    canvas = Image.new("RGB", (width, height), LIGHT)
    draw = ImageDraw.Draw(canvas)
    x = margin
    draw.text((margin, margin - 4), labels[0], fill=INK, font=font)
    draw.text((margin, margin + label_h + cell_h + gap - 4), labels[1], fill=INK, font=font)
    for top, bottom, w in zip(tops, bottoms, col_w):
        canvas.paste(top, (x + (w - top.width) // 2, margin + label_h))
        canvas.paste(bottom, (x + (w - bottom.width) // 2, margin + 2 * label_h + cell_h + gap))
        x += w + gap
    return canvas



def labelled_grid_row(images: list[Image.Image], height: int, font, labels) -> Image.Image:
    gap, margin, label_h = 24, 32, 34
    scaled = [fit_height(image, height) for image in images]
    width = sum(i.width for i in scaled) + gap * (len(scaled) - 1) + 2 * margin
    canvas = Image.new("RGB", (width, height + label_h + 2 * margin), LIGHT)
    draw = ImageDraw.Draw(canvas)
    x = margin
    for image, label in zip(scaled, labels):
        draw.text((x, margin - 4), label, fill=INK, font=font)
        canvas.paste(image, (x, margin + label_h))
        x += image.width + gap
    return canvas


def social_preview(font_path: Path) -> Image.Image:
    width, height = 1280, 640
    canvas = Image.new("RGB", (width, height), TABLE)
    page_h = 500
    cover = fit_height(page(PAGES[0]), page_h)
    s2 = spread(fit_height(page(PAGES[3]), page_h), fit_height(page(PAGES[4]), page_h))
    top = 46
    shadowed(canvas, cover, (48, top))
    shadowed(canvas, s2, (48 + cover.width + 40, top))
    draw = ImageDraw.Draw(canvas)
    title = ImageFont.truetype(str(font_path), 30)
    body = ImageFont.truetype(str(font_path), 21)
    y = top + page_h + 26
    draw.text((48, y), "Editorial Zine Composer", fill="#F2F0EB", font=title)
    draw.text((48 + title.getlength("Editorial Zine Composer") + 28, y + 9),
              "It reads your photos, decides what the issue is about, then makes the issue.",
              fill="#BDB8AE", font=body)
    return canvas


def save_jpeg(image: Image.Image, path: Path) -> None:
    image.save(path, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    print(f"{path.relative_to(ROOT)}  {image.width}x{image.height}  {path.stat().st_size // 1024} KB")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--font", type=Path, required=True, help="a CJK-capable font, e.g. Noto Sans CJK TC Regular")
    args = parser.parse_args()
    if not args.font.is_file():
        print(f"error: font not found: {args.font}", file=sys.stderr)
        return 2
    label = ImageFont.truetype(str(args.font), 20)

    save_jpeg(issue_book(), OUT / "issue-book.jpg")
    save_jpeg(labelled_grid([(page(s), page(p)) for s, p in zip(SOURCES, PAGES)], 420, label,
                            ["The author's photos (cropped or blurred where a stranger, plate or serial showed)",
                             "The pages, first valid render, no rerolls"]),
              OUT / "issue-sources.jpg")
    save_jpeg(labelled_grid_row([page("source-S1"), page("S1-river")], 520, label,
                                ["Source photo", "Page: the tear follows the boat's wake"]), OUT / "river-2up.jpg")
    save_jpeg(labelled_grid_row([page("source-S2"), page("S2-cathedral")], 640, label,
                                ["Source photo (cropped above the crowd)", "Page: the rain is the boundary"]),
              OUT / "cathedral-2up.jpg")

    preview = social_preview(args.font)
    preview.save(SOCIAL, "PNG", optimize=True)
    size = SOCIAL.stat().st_size
    print(f"{SOCIAL.relative_to(ROOT)}  {preview.width}x{preview.height}  {size // 1024} KB")
    if preview.size != (1280, 640) or size >= 1_000_000:
        print("error: social preview must be 1280x640 and under 1 MB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
