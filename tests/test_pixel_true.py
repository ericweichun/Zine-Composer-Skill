"""Tests for tools/pixel_true.py. Offline, CPU only, tiny images.

The first test is the gate: the published fixture page must carry the source
subject unchanged. It fails while page.png is the raw render and passes once
page.png is the output of `pixel_true.py composite`.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import pixel_true as pt  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures" / "pixel_true"
MANIFESTS = [FIXTURES / "manifest.json", ROOT / "docs" / "images" / "pixel-true" / "manifest.json"]


def fixture(name: str) -> np.ndarray:
    return pt.load_rgb(FIXTURES / name, name)


def fixture_mask() -> np.ndarray:
    return pt.load_mask(FIXTURES / "mask.png", fixture("source.png").shape[:2])


# ---------------------------------------------------------------- the gate --


@pytest.mark.parametrize("manifest", [m for m in MANIFESTS if m.is_file()], ids=lambda p: str(p.relative_to(ROOT)))
def test_published_pages_are_pixel_true(manifest, capsys):
    assert pt.main(["check", str(manifest)]) == 0, capsys.readouterr().out


def test_raw_render_is_not_pixel_true():
    """The renderer's own output fails the check: it redrew the subject."""
    result = pt.verify_files(FIXTURES / "source.png", FIXTURES / "mask.png",
                             FIXTURES / "render.png", (6, 4), 1)
    assert not result.passed
    assert result.mismatched_pixels > 0.5 * result.protected_pixels


# -------------------------------------------------------------- composite --


def test_composite_makes_protected_region_identical():
    source, render, mask = fixture("source.png"), fixture("render.png"), fixture_mask()
    placement = pt.align(source, render, mask, "manual", 1.0, (6, 4))
    page, background = pt.composite(source, render, mask, placement, feather=0)
    before, _ = pt.verify(source, background, mask, placement.offset)
    after, diff = pt.verify(source, page, mask, placement.offset)
    assert not before.passed
    assert after.passed and after.protected_pixels == int(mask.sum())
    # Outside the subject the page is the render, untouched.
    assert np.array_equal(page[diff == -1], render[diff == -1])


def test_feather_keeps_core_exact_and_blends_the_band():
    source, render, mask = fixture("source.png"), fixture("render.png"), fixture_mask()
    placement = pt.align(source, render, mask, "manual", 1.0, (6, 4))
    page, _ = pt.composite(source, render, mask, placement, feather=2)
    core = pt.protected_core(mask, 2)
    assert pt.verify(source, page, core, (6, 4))[0].passed
    # The full mask is not exact any more: the band is a blend, by design.
    assert not pt.verify(source, page, mask, (6, 4))[0].passed


def test_resize_alignment_resamples_render_not_subject(tmp_path):
    source, mask = fixture("source.png"), fixture_mask()
    big = np.asarray(Image.fromarray(fixture("render.png")).resize((192, 144), Image.NEAREST))
    placement = pt.align(source, big, mask, "resize")
    assert placement.scale == 2.0 and placement.page_size == (96, 72) and placement.offset == (0, 0)
    page, _ = pt.composite(source, big, mask, placement, feather=0)
    assert pt.verify(source, page, mask, placement.offset)[0].passed


def test_features_alignment_recovers_the_shift():
    cv2 = pytest.importorskip("cv2")
    del cv2
    rng = np.random.default_rng(7)
    source = rng.integers(0, 256, (240, 320, 3), dtype=np.uint8)
    mask_img = Image.new("L", (320, 240), 0)
    ImageDraw.Draw(mask_img).rectangle((80, 60, 240, 180), fill=255)
    mask = np.asarray(mask_img) >= 128
    blocky = np.asarray(Image.fromarray(source).resize((40, 30), Image.NEAREST).resize((320, 240), Image.NEAREST))
    source = np.where(mask[..., None], blocky, source)
    render = np.full_like(source, 200)
    render[13:, 9:] = source[:-13, :-9]  # moved by (+9, +13)
    placement = pt.align(source, render, mask, "features")
    assert placement.scale == 1.0
    assert placement.offset == (9, 13)
    page, _ = pt.composite(source, render, mask, placement, feather=0)
    assert pt.verify(source, page, mask, placement.offset)[0].passed


# --------------------------------------------------------- errors / bounds --


def test_identity_refuses_different_sizes():
    with pytest.raises(pt.PixelTrueError, match="equal sizes"):
        pt.align(fixture("source.png"), np.zeros((10, 10, 3), np.uint8), fixture_mask(), "identity")


def test_mask_must_match_source(tmp_path):
    Image.new("L", (5, 5), 255).save(tmp_path / "m.png")
    with pytest.raises(pt.PixelTrueError, match="must be drawn on the source"):
        pt.load_mask(tmp_path / "m.png", (72, 96))


def test_empty_mask_is_refused(tmp_path):
    Image.new("L", (96, 72), 0).save(tmp_path / "m.png")
    with pytest.raises(pt.PixelTrueError, match="empty"):
        pt.load_mask(tmp_path / "m.png", (72, 96))


def test_lossy_page_is_refused(tmp_path):
    with pytest.raises(pt.PixelTrueError, match="lossy"):
        pt.save_image(fixture("source.png"), tmp_path / "page.jpg")


def test_subject_off_page_is_refused():
    source, render, mask = fixture("source.png"), fixture("render.png"), fixture_mask()
    placement = pt.align(source, render, mask, "manual", 1.0, (80, 0))
    with pytest.raises(pt.PixelTrueError, match="outside"):
        pt.composite(source, render, mask, placement, feather=0)


def test_oversized_image_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(pt, "MAX_PIXELS", 100)
    with pytest.raises(pt.PixelTrueError, match="limit"):
        pt.load_rgb(FIXTURES / "source.png", "source")


def test_cli_reports_errors_with_exit_code_2(capsys):
    code = pt.main(["verify", "--source", str(FIXTURES / "nope.png"),
                    "--mask", str(FIXTURES / "mask.png"), "--page", str(FIXTURES / "page.png")])
    assert code == 2
    assert "source not found" in capsys.readouterr().err


def test_cli_composite_round_trip(tmp_path):
    out = tmp_path / "page.webp"
    report = tmp_path / "report.json"
    code = pt.main(["composite", "--source", str(FIXTURES / "source.png"),
                    "--render", str(FIXTURES / "render.png"), "--mask", str(FIXTURES / "mask.png"),
                    "--align", "manual", "--scale", "1", "--offset", "6,4", "--feather", "1",
                    "--out", str(out), "--report", str(report), "--heatmap", str(tmp_path / "h.png")])
    assert code == 0
    data = json.loads(report.read_text())
    assert data["page_vs_source"]["mismatched_pixels"] == 0
    assert data["render_vs_source"]["mismatched_pixels"] > 0
    # Lossless WebP round-trips exactly.
    assert pt.main(["verify", "--source", str(FIXTURES / "source.png"), "--mask", str(FIXTURES / "mask.png"),
                    "--page", str(out), "--offset", "6,4", "--feather", "1"]) == 0
