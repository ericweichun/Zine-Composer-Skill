# Pixel-true pages

The skill asks the renderer to keep the photographed subject and transform only
the rest. Renderers mostly do, by eye. They still redraw every pixel. On the
thermos page published in this repository in August 2026 (from the author's own photo), 258,998 of the
260,744 pixels inside the subject differ from the source photo (mean difference
7 levels out of 255, worst 118). Nobody would notice by looking. It is still
not the photo.

[`tools/pixel_true.py`](../tools/pixel_true.py) closes that gap after
rendering. It takes the source photo, the rendered page and a subject mask, puts
the source's own pixels back, and writes a report and a heatmap that show the
protected region is byte-identical to the source.

## On a real page

The closing page of 《仰角／俯角》 was rendered from the author's photo of a cutlet.
The renderer was asked to keep the cutlet photographic and true; it redrew it.

![Render, heatmap, composited page, heatmap](images/pixel-true/05-cutlet-board.jpg)

| | |
|---|---|
| Source | The author's photo, scaled to 750×1000 (SHA-256 `985b292a2751…` for that scaled PNG) |
| Mask | GrabCut from the box `345,555,404,330`, holes filled |
| Alignment | `features`: 551 RANSAC inliers, scale 1.473 (render pixels per photo pixel), rotation 0.18° |
| Render vs photo | 82,873 of 82,874 protected pixels differ (mean 44, worst 239) |
| Published page vs photo | 0 of 82,874 differ, feather 2 px |

The published files are in [`images/pixel-true/`](images/pixel-true/): the
lossless page, the subject cut out of the photo (everything else transparent,
so the stranger diners behind the table are not in it), and
[`manifest.json`](images/pixel-true/manifest.json), which CI checks. The page
is the render resampled to the photo's scale, 762×952; the JPEG page in the
issue is the plain render.

When you crop the cut-out, keep a margin of at least the feather width around
the mask. The first attempt here cropped tight, and the check failed on 4
edge pixels: at the crop border the mask could not be eroded the same way.

## Use

```bash
pip install -r tools/requirements.txt opencv-python-headless

# 1. A mask, drawn on the source. GrabCut from a box runs offline.
python tools/pixel_true.py mask --source photo.jpg --box 320,215,360,1160 --out mask.png
#    Look at mask.png. If it is wrong, paint it by hand: white = keep.

# 2. Composite. --align features finds where the renderer put the subject.
python tools/pixel_true.py composite --source photo.jpg --render page.png \
    --mask mask.png --align features --feather 3 \
    --out page-true.png --board board.jpg --report report.json

# 3. Anyone can re-check it later.
python tools/pixel_true.py verify --source photo.jpg --mask mask.png \
    --page page-true.png --offset 1,-1 --feather 3 --heatmap heat.png
```

`verify` exits 0 only when every protected pixel matches. `check` runs
`verify` over a manifest of published pages, and CI runs `check` on every pull
request, so a page that claims to be pixel-true cannot quietly stop being one.

Alignment modes:

| Mode | When |
|---|---|
| `identity` | render and source are the same size and the subject did not move |
| `resize` | same framing, different resolution |
| `features` | the renderer moved or rescaled the subject (ORB features + RANSAC, fixed seed, bounded iterations) |
| `manual` | you give `--scale` and `--offset` |

Masks: `grabcut` (OpenCV, offline, deterministic), `rembg` if you install it
(it downloads a model on first use, so CI never uses it), or any PNG you paint.

## What it guarantees, and what it does not

- **Guaranteed:** inside the protected region the page's pixels equal the
  source's pixels, checked exactly, not within a tolerance. The report records
  SHA-256 hashes of the source, render and page.
- **The subject is never resampled.** If the renderer changed the scale, the
  *render* is resampled to the source's scale instead. The output page can
  therefore be a different size from the render.
- **Rotation is refused.** Undoing a rotation would resample the subject.
  Above 1.5 degrees the tool stops and says so.
- **Alignment can fail.** If the renderer changed the subject's shape, pose or
  perspective, there is no offset that lines it up; feature matching then finds
  too few inliers and the tool stops instead of guessing. Use `manual`, or
  accept that this page is not pixel-true.
- **Edges are a blend, not a guarantee.** `--feather N` softens the seam over
  N pixels. Only the mask shrunk by N pixels is guaranteed identical; the band
  is a mix of source and render by design, and the report counts only the core.
- **The mask is a judgement.** The guarantee covers what the mask covers. A
  mask that misses the thermos cap leaves the cap as the renderer drew it.
- **Lossy files cannot be pixel-identical.** Pages are written as PNG or
  lossless WebP. A JPEG copy for the web is fine for looking at but is not what
  CI verifies.
- **Lighting can disagree.** The pasted subject keeps the source's light. If
  the renderer relit the scene, the seam can show.
- Bounds: inputs above 40 megapixels are refused; RANSAC stops at 2,000
  iterations; GrabCut runs 5 iterations; there are no retries.

## Tests

`tests/test_pixel_true.py` uses images of 96×72 pixels generated by
`tests/fixtures/pixel_true/make_fixtures.py`. The gate test checks the
published fixture page. With the raw render in its place it fails:

```text
FAIL page.png: 1032 of 1033 protected pixels differ (max diff 6)
1 failed, 13 passed
```

After `pixel_true.py composite` writes the page, it passes. The
same gate runs on every manifest of published pages.
