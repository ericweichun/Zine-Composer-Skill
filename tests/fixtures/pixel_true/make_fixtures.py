#!/usr/bin/env python3
"""Regenerate the tiny pixel-true fixtures. Deterministic: same bytes every run.

    source.png  a "photo": textured subject on a busy background
    mask.png    the subject mask, drawn on the source
    render.png  what a renderer returns: new background, subject redrawn
                (slightly different pixels) and moved by (+6, +4)

page.png is the published page and is NOT written here. It starts as a copy of
render.png (the uncomposited state) and is replaced by the output of
tools/pixel_true.py composite. tests/test_pixel_true.py checks it.
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
W, H = 96, 72
SHIFT = (6, 4)


def subject_mask() -> np.ndarray:
    image = Image.new("L", (W, H), 0)
    ImageDraw.Draw(image).ellipse((30, 18, 66, 58), fill=255)
    return np.asarray(image) >= 128


def main() -> None:
    rng = np.random.default_rng(20261221)
    yy, xx = np.mgrid[0:H, 0:W]
    background = np.stack([xx * 2, yy * 3, 255 - xx * 2], axis=2) + rng.integers(0, 40, (H, W, 3))
    texture = rng.integers(0, 256, (H, W, 3))
    mask = subject_mask()
    source = np.where(mask[..., None], texture, background).clip(0, 255).astype(np.uint8)

    # The renderer's version: a calm new background, the subject redrawn with
    # small errors everywhere, and placed a few pixels away.
    render = np.zeros_like(source)
    render[:] = (232, 226, 214)
    render[H // 2 :] = (40, 70, 120)
    redrawn = (source.astype(np.int16) + rng.integers(-6, 7, source.shape)).clip(0, 255).astype(np.uint8)
    dx, dy = SHIFT
    shifted_mask = np.zeros_like(mask)
    shifted_mask[dy:, dx:] = mask[: H - dy, : W - dx]
    render[dy:, dx:][mask[: H - dy, : W - dx]] = redrawn[: H - dy, : W - dx][mask[: H - dy, : W - dx]]

    Image.fromarray(source).save(HERE / "source.png")
    Image.fromarray(mask.astype(np.uint8) * 255).save(HERE / "mask.png")
    Image.fromarray(render).save(HERE / "render.png")


if __name__ == "__main__":
    main()
