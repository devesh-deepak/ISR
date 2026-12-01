#!/usr/bin/env python3
"""Draw the figures for Chapter 1 · Images as sampled signals.

Writes docs/assets/img/image-formation/signals-*.png and docs/assets/diagrams/signals-*.svg:
  - signals-ycc-{luma,cb,cr}.png: the cat in luma and chroma (BT.601, full range), chroma contrast tripled;
  - signals-levels-{256,16,4}.png: an 80 x 80 crop with smooth areas, quantized to 256, 16, and 4 levels;
  - signals-stripes.png, signals-gray-{128,188}.png: 1-pixel black and white stripes and the two averages;
  - signals-centers-{half,corners,shifted}.svg: where four output pixels sample a two-pixel input.
It also prints the numbers the chapter quotes about these figures.

The SVG panels use the helpers and bbd-* classes of tools/interpolation_diagrams.py, so their colors follow the
light or dark theme when the chapter includes them inline.

Run from the repository root:  python3 tools/signals_figures.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from interpolation_diagrams import H, Panel, gray

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "docs" / "assets" / "img" / "lessons"
IMG = ROOT / "docs" / "assets" / "img" / "image-formation"
SVG = ROOT / "docs" / "assets" / "diagrams"

# BT.601, full range (as in Pillow and JPEG): one row each for Y', Cb, and Cr
M = np.array([[0.299, 0.587, 0.114],
              [-0.168736, -0.331264, 0.5],
              [0.5, -0.418688, -0.081312]])
OFFSET = np.array([0, 128, 128])
CHROMA_GAIN = 3                      # chroma contrast around 128 in the figure
LEVELS_CROP = (slice(176, 256), slice(0, 80))  # whiskers on smooth fur, bottom left
TILE = 160                           # gamma tiles, shown at 1x


def save(array: np.ndarray, name: str) -> None:
    Image.fromarray(np.asarray(array, dtype=np.uint8)).save(IMG / name, optimize=True)
    print("wrote", (IMG / name).relative_to(ROOT))


def quantize(a: np.ndarray, levels: int) -> np.ndarray:
    """Round each value to the nearest of `levels` evenly spaced levels from 0 to 255."""
    step = 255 / (levels - 1)
    return np.round(np.round(a / step) * step)


def to_srgb(light: float) -> float:
    """Linear light 0-1 to an sRGB value 0-255 (not rounded)."""
    v = 12.92 * light if light <= 0.0031308 else 1.055 * light ** (1 / 2.4) - 0.055
    return 255 * v


def to_linear(value: float) -> float:
    """sRGB value 0-255 to linear light 0-1."""
    v = value / 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def images() -> None:
    IMG.mkdir(parents=True, exist_ok=True)
    x = np.asarray(Image.open(LESSONS / "cat-original.png"), dtype=float)

    ycc = np.round(x @ M.T + OFFSET)
    save(ycc[..., 0], "signals-ycc-luma.png")
    for ch, name in ((1, "cb"), (2, "cr")):
        save(np.clip(np.round(128 + CHROMA_GAIN * (ycc[..., ch] - 128)), 0, 255), f"signals-ycc-{name}.png")
    for ch, name in enumerate(("Y'", "Cb", "Cr")):
        a = ycc[..., ch]
        steps = np.concatenate([np.abs(np.diff(a, axis=0)).ravel(), np.abs(np.diff(a, axis=1)).ravel()])
        print(f"  {name}: mean difference between neighboring pixels {steps.mean():.2f} levels")

    crop = x[LEVELS_CROP]
    for levels in (256, 16, 4):
        save(quantize(crop, levels), f"signals-levels-{levels}.png")

    stripes = np.tile(np.array([0, 255]), (TILE, TILE // 2))
    save(stripes, "signals-stripes.png")
    stored, light = round(127.5), round(to_srgb(0.5))
    print(f"  black and white: stored average {stored}, linear-light average {light} "
          f"(V = {to_srgb(0.5) / 255:.4f}); stored {stored} is {to_linear(stored):.1%} of white's light")
    for v in (stored, light):
        save(np.full((TILE, TILE), v), f"signals-gray-{v}.png")


# ----------------------------------------------------------------------------- pixel centers
X0, DX = 95, 90        # x of the input center u = 0; drawing units per input pixel


def X(u: float) -> float:
    return X0 + DX * u


def cell(p: Panel, cx: float, y: float, w: float, v: int) -> None:
    """A pixel drawn as a square in its own gray, with its value inside."""
    p.add("bbd-pixel", "rect", x=f"{cx - w / 2:g}", y=y, width=f"{w:g}", height=32, fill=gray(v), stroke_width=1)
    ink = "#ffffff" if v <= 128 else "#141413"
    size = 12 if w >= 40 else 10.5    # three digits must fit a narrow cell
    p.parts.append(f'<text x="{cx:g}" y="{y + 20:g}" text-anchor="middle" font-size="{size:g}" font-weight="600" '
                   f'fill="{ink}">{v}</text>')


def centers(title: str, us: list[float], labels: list[str], note: str, note_cls: str, aria: str) -> Panel:
    p = Panel(260, H, title, aria)
    for edge in (-0.5, 0.5, 1.5):     # the input pixels' edges
        p.line([(X(edge), 34), (X(edge), 164)], "bbd-guide", width=1, dash="3 3")
    p.text(12, 64, "input", "bbd-muted", anchor="start", size=10.5)
    for u, v in ((0, 0), (1, 255)):
        cell(p, X(u), 44, DX, v)
        p.text(X(u), 92, str(u), "bbd-muted", size=10.5)
    p.text(12, 92, "u", "bbd-muted", anchor="start", size=10.5)
    values = [int(np.round(255 * np.clip(u, 0, 1))) for u in us]   # bilinear blend of 0 and 255, edges repeated
    width = DX * (us[1] - us[0])
    p.text(12, 148, "output", "bbd-muted", anchor="start", size=10.5)
    for u, v, label in zip(us, values, labels):
        cell(p, X(u), 128, width, v)
        p.text(X(u), 178, label, "bbd-accent", size=10.5, weight=600)
    p.text(12, 178, "u", "bbd-muted", anchor="start", size=10.5)
    p.text(130, 222, note, note_cls, size=10.5)
    print(f"  {title}: u = {[round(float(u), 3) for u in us]}, values {values}")
    return p


def diagrams() -> None:
    s, w_in, w_out = 2, 2, 4
    i = np.arange(w_out)
    panels = {
        "signals-centers-half.svg": centers(
            "Half-pixel centers", list((i + 0.5) / s - 0.5), ["−0.25", "0.25", "0.75", "1.25"],
            "Pillow; PyTorch align_corners=False", "bbd-muted",
            "Half-pixel centers. Two input pixels, 0 and 255, have centers at u = 0 and u = 1. Four output pixels "
            "cover the same area, with centers at u = −0.25, 0.25, 0.75, and 1.25 and bilinear values 0, 64, 191, "
            "and 255."),
        "signals-centers-corners.svg": centers(
            "Corner centers aligned", list(i * (w_in - 1) / (w_out - 1)), ["0", "⅓", "⅔", "1"],
            "PyTorch align_corners=True", "bbd-muted",
            "Corner centers aligned. The outer output centers sit on the input centers at u = 0 and u = 1, and the "
            "inner ones at one third and two thirds. Bilinear values 0, 85, 170, and 255. The output pixels cover "
            "less than the input's area."),
        "signals-centers-shifted.svg": centers(
            "Output i sampled at u = i/s", list(i / s), ["0", "0.5", "1", "1.5"],
            "the edge moves ½ output pixel left", "bbd-cool",
            "Output pixel i sampled at u = i/s. Centers at u = 0, 0.5, 1, and 1.5, a quarter of an input pixel to "
            "the right of the half-pixel positions. Values 0, 128, 255, and 255: the edge moves half an output "
            "pixel to the left."),
    }
    for name, panel in panels.items():
        (SVG / name).write_text(panel.svg(), encoding="utf-8")
        print("wrote", (SVG / name).relative_to(ROOT))


if __name__ == "__main__":
    images()
    diagrams()
