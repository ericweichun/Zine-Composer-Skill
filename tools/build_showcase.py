#!/usr/bin/env python3
"""Build the web-facing showcase assets from curated renderer artifacts.

Every artifact listed here was checked against the SKILL.md quality gate before
being allowed into the showcase. Artifacts carrying visible production defects
(placeholder text, colliding type, empty control shells) are excluded on purpose
and listed in EXCLUDED below, so the reason survives with the code.

Outputs web-sized JPEGs into docs/images/showcase/ plus a captioned grid. The
grid is composed here rather than reusing the renderer-gate contact sheet, whose
QA title and run ID are burned into the pixels.

Requires Pillow (see tools/requirements.txt).

    python3 tools/build_showcase.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = ROOT / "artifacts" / "renderer-run-20260808-openai-imagegen-wm1"
OUT_DIR = ROOT / "docs" / "images" / "showcase"

# Long edge for individually published images, and JPEG quality. Chosen to sit
# in the same weight class as the existing docs/images assets (~150-250 KB).
LONG_EDGE = 1600
QUALITY = 82

# (source filename, published name, caption under the grid cell)
SHOWCASE = [
    ("02-temple-of-heaven.png", "temple-of-heaven", "A landmark, without the postcard"),
    ("03-personal-bilingual.png", "personal-bilingual", "Photos, a ticket, a chat log"),
]

# Kept out of the showcase, with the reason. See docs/SHOWCASE-SELECTION.md.
EXCLUDED = {
    "04-product-handout.png": "placeholder text in three regions; headline collides with the 37% figure",
    "06a-night-transit.png": "the platform display board renders as generated pseudo-text — the same defect that disqualified the handout",
    "06c-process.png": "dense micro-text is unreadable at any published size",
    "04-product-overview.png": "composite of frames that individually read better",
}

# Additional images published on their own but not placed in the grid.
SINGLES = []

# From the source-coverage run. Same treatment, different run directory.
COVERAGE_RUN = ROOT / "artifacts" / "renderer-run-20260809-codex-imagegen-aa-coverage"
COVERAGE = [
    ("sources/person.png", "aa-person-source"),
    ("sources/product.png", "aa-product-source"),
    ("product-tactile.png", "aa-product-transformed"),
]

# The passing re-gate. Both material languages from the same source.
REGATE_RUN = ROOT / "artifacts" / "renderer-run-20260809-codex-imagegen-aa-regate"
REGATE = [
    ("person-tactile.png", "aa-person-tactile"),
    ("person-clean.png", "aa-person-clean"),
]

# Hard cases from the coverage gate, shown in the grid alongside the FAST work.
# The new STUDIO demonstration: a locked system that is still a zine.
GRID_EXTRA = [("studio/studio-spread-2.png", "A locked system, still a zine")]

# Editorial pages built from ordinary subjects. These replaced a batch of
# subject-plus-material-swap posters that were retired for being formulaic:
# the pages argue, the posters only announced.
POSTER_RUN = ROOT / "artifacts" / "renderer-run-20260809-showcase-v2"
POSTERS = [
    ("seam/seam-smoke.png", "seam-smoke", "流過今夜, page 02 — the smoke"),
    ("journal/journal-trip.png", "journal-trip", "An expedition of 0.8 km"),
    ("pages/page-noodles.png", "page-noodles", "A bowl, argued like a case file"),
    ("pages/page-dog.png", "page-dog", "A park, mapped by a dog"),
    ("pages/page-temple.png", "page-temple", "Incense as a unit of time"),
]

# Published individually but not in the grid.
PAGE_SINGLES = [("pages/page-scooter.png", "page-scooter"), ("pages/page-concert.png", "page-concert"), ("seam/seam-light.png", "seam-light"), ("seam/seam-steam.png", "seam-steam"), ("issue/issue-cover.png", "issue-cover"), ("issue/issue-closing.png", "issue-closing")]

# The old paper-night-market hero was retired: its paper was wallpaper, not a
# boundary. The steam-seam piece replaced it — the tear traces the real steam.
HERO_SINGLES = []

GRID_COLUMNS = 4
CELL = 520
CELL_PAD = 26
CAPTION_H = 58
MARGIN = 34
BG = "#EFEFEF"
CARD = "#FFFFFF"
INK = "#111111"

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/opentype/urw-base35/NimbusSans-Regular.otf",
]


def font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if Path(path).is_file():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def to_web(image: Image.Image) -> Image.Image:
    image = image.convert("RGB")
    scale = LONG_EDGE / max(image.size)
    if scale < 1:
        image = image.resize(
            (round(image.width * scale), round(image.height * scale)),
            Image.LANCZOS,
        )
    return image


def fit(image: Image.Image, box: int) -> Image.Image:
    copy = image.copy()
    copy.thumbnail((box, box), Image.LANCZOS)
    return copy


def build() -> int:
    missing = [name for name, _, _ in SHOWCASE if not (RUN_DIR / name).is_file()]
    missing += [name for name, _ in SINGLES if not (RUN_DIR / name).is_file()]
    if missing:
        print("missing source artifacts:", ", ".join(missing), file=sys.stderr)
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    thumbnails = []
    for source, published, caption in SHOWCASE:
        image = to_web(Image.open(RUN_DIR / source))
        target = OUT_DIR / f"{published}.jpg"
        image.save(target, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")
        thumbnails.append((image, caption))

    for source, published in HERO_SINGLES:
        image = to_web(Image.open(POSTER_RUN / source))
        target = OUT_DIR / f"{published}.jpg"
        image.save(target, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")

    for source, published in SINGLES:
        image = to_web(Image.open(RUN_DIR / source))
        target = OUT_DIR / f"{published}.jpg"
        image.save(target, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")

    for source, published in COVERAGE + REGATE:
        path = (COVERAGE_RUN if (source, published) in COVERAGE else REGATE_RUN) / source
        if not path.is_file():
            print(f"skipping missing coverage artifact: {source}", file=sys.stderr)
            continue
        image = to_web(Image.open(path))
        target = OUT_DIR / f"{published}.jpg"
        image.save(target, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")

    for source, published in PAGE_SINGLES:
        path = POSTER_RUN / source
        if path.is_file():
            image = to_web(Image.open(path))
            target = OUT_DIR / f"{published}.jpg"
            image.save(target, "JPEG", quality=QUALITY, optimize=True, progressive=True)
            print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")

    for source, caption in GRID_EXTRA:
        path = POSTER_RUN / source
        if path.is_file():
            thumbnails.append((to_web(Image.open(path)), caption))

    for source, published, caption in POSTERS:
        path = POSTER_RUN / source
        if not path.is_file():
            print(f"skipping missing poster: {source}", file=sys.stderr)
            continue
        image = to_web(Image.open(path))
        target = OUT_DIR / f"{published}.jpg"
        image.save(target, "JPEG", quality=QUALITY, optimize=True, progressive=True)
        print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")
        thumbnails.append((image, caption))

    rows = (len(thumbnails) + GRID_COLUMNS - 1) // GRID_COLUMNS
    cell_h = CELL + CAPTION_H
    sheet = Image.new(
        "RGB",
        (GRID_COLUMNS * CELL + 2 * MARGIN, rows * cell_h + 2 * MARGIN),
        BG,
    )
    draw = ImageDraw.Draw(sheet)
    caption_font = font(21)

    for index, (image, caption) in enumerate(thumbnails):
        column, row = index % GRID_COLUMNS, index // GRID_COLUMNS
        x0 = MARGIN + column * CELL
        y0 = MARGIN + row * cell_h
        draw.rectangle([x0, y0, x0 + CELL - 1, y0 + cell_h - 1], fill=CARD)

        thumb = fit(image, CELL - 2 * CELL_PAD)
        sheet.paste(
            thumb,
            (x0 + (CELL - thumb.width) // 2, y0 + CELL_PAD + (CELL - 2 * CELL_PAD - thumb.height) // 2),
        )
        draw.text(
            (x0 + CELL // 2, y0 + CELL + CAPTION_H // 2 - 8),
            caption,
            fill=INK,
            font=caption_font,
            anchor="mm",
        )

    target = OUT_DIR / "showcase-grid.jpg"
    sheet.save(target, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
