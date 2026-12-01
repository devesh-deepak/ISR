#!/usr/bin/env python3
"""Draw the figures of Chapter 2 · Sampling, aliasing, and blur.

Images (docs/assets/img/image-formation/sampling-*.png):
  - the 256 x 256 zone plate from Lesson 3 decimated to 64 x 64 in three ways: keep every fourth pixel, average
    4 x 4 blocks, and Pillow's bicubic resize;
  - a 96 x 96 crop around the cat's left eye, sharp and blurred with the chapter's three point spread functions.
Diagrams (docs/assets/diagrams/sampling-*.svg), drawn with the helpers of tools/interpolation_diagrams.py so that
their colors follow the light or dark theme:
  - a fast and a slow wave through the same samples, and how frequencies fold back below the limit;
  - the weights and frequency responses of the two antialiasing filters;
  - the three point spread functions and their MTFs;
  - the Bayer color filter mosaic.

Every number is computed here, with the same kernels as docs/assets/code/psf_mtf.py.
Run from the repository root:  python3 tools/sampling_figures.py
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image

from interpolation_diagrams import Panel, gray, keys

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "docs" / "assets" / "img" / "lessons"
IMG = ROOT / "docs" / "assets" / "img" / "image-formation"
SVG = ROOT / "docs" / "assets" / "diagrams"
H = 236  # panel height, as in Lesson 2


# ----------------------------------------------------------------------------- the chapter's kernels
def psfs() -> dict[str, np.ndarray]:
    """The three point spread functions of psf_mtf.py, on a 40 x 40 grid centered at (20, 20)."""
    t = np.arange(40) - 20
    X, Y = np.meshgrid(t, t)
    kernels = {
        "gaussian": np.exp(-(X**2 + Y**2) / (2 * 1.6**2)) * ((abs(X) <= 3) & (abs(Y) <= 3)),
        "disk": (X**2 + Y**2 <= 3**2) * 1.0,
        "motion": ((Y == 0) & (-5 <= X) & (X < 5)) * 1.0,
    }
    return {name: k / k.sum() for name, k in kernels.items()}


def blur(image: np.ndarray, k: np.ndarray) -> np.ndarray:
    """Convolve an H x W x C image with a kernel on the 40 x 40 grid, repeating the edge pixels."""
    taps = [(dy - 20, dx - 20, k[dy, dx]) for dy, dx in zip(*np.nonzero(k))]
    r = max(max(abs(dy), abs(dx)) for dy, dx, _ in taps)
    pad = np.pad(image.astype(float), ((r, r), (r, r), (0, 0)), mode="edge")
    h, w = image.shape[:2]
    out = np.zeros((h, w, image.shape[2]))
    for dy, dx, wt in taps:  # out(y, x) = sum of k(dy, dx) * image(y - dy, x - dx)
        out += wt * pad[r - dy:r - dy + h, r - dx:r - dx + w]
    return out


def response(weights, offsets, f: np.ndarray) -> np.ndarray:
    """Frequency response of a symmetric 1D filter."""
    return sum(w * np.cos(2 * np.pi * f * o) for w, o in zip(weights, offsets))


def row_mtf(k: np.ndarray, f: np.ndarray) -> np.ndarray:
    """MTF along x: the magnitude of the Fourier transform of the kernel, at vertical frequency 0."""
    line = k.sum(axis=0)
    x = np.arange(40) - 20
    return np.abs(sum(v * np.exp(-2j * np.pi * f * o) for v, o in zip(line, x) if v))


BOX_OFFSETS = np.array([-1.5, -0.5, 0.5, 1.5])  # HR pixel centers around an LR pixel center, s = 4
BOX = np.full(4, 0.25)
BIC_OFFSETS = np.arange(-7.5, 8, 1.0)
BIC = np.array([keys(o / 4) for o in BIC_OFFSETS])
BIC /= BIC.sum()  # Pillow normalizes the stretched kernel; here the raw weights sum to 4


# ----------------------------------------------------------------------------- images
def images() -> None:
    IMG.mkdir(parents=True, exist_ok=True)
    hr = Image.open(LESSONS / "zoneplate-hr.png")
    z = np.asarray(hr, dtype=float)
    lr = {
        "every4": z[::4, ::4],
        "box": z.reshape(64, 4, 64, 4).mean(axis=(1, 3)),
        "bicubic": np.asarray(hr.resize((64, 64), Image.Resampling.BICUBIC), dtype=float),
    }
    i = np.arange(64) - 31.5
    far = np.hypot(i[:, None], i[None, :]) > 16
    for name, y in lr.items():
        out = np.clip(np.round(y), 0, 255).astype(np.uint8)
        Image.fromarray(out).save(IMG / f"sampling-zoneplate-{name}.png")
        print(f"zone plate {name:8s} std beyond 16 LR pixels: {y[far].std():5.1f}")

    cat = np.asarray(Image.open(LESSONS / "cat-original.png").convert("RGB"))
    crop = (slice(18, 114), slice(22, 118))  # 96 x 96 around the left eye
    Image.fromarray(cat[crop]).save(IMG / "sampling-eye-original.png")
    for name, k in psfs().items():
        out = np.clip(np.round(blur(cat, k)), 0, 255).astype(np.uint8)
        Image.fromarray(out[crop]).save(IMG / f"sampling-eye-{name}.png")
    for path in sorted(IMG.glob("sampling-*.png")):
        print("wrote", path.relative_to(ROOT))


# ----------------------------------------------------------------------------- diagrams
def frac_label(v: float) -> str:
    return f"{v:g}".replace("-", "−")


def legend(p: Panel, x, y, entries) -> None:
    """Short line samples with labels, one per row: (line class, width, dash, label, label class)."""
    for i, (cls, width, dash, label, label_cls) in enumerate(entries):
        yy = y + 16 * i
        p.line([(x, yy - 4), (x + 20, yy - 4)], cls, width=width, dash=dash)
        p.text(x + 25, yy, label, label_cls, anchor="start", size=10.5,
               weight=600 if label_cls == "bbd-accent" else None)


def axes(p: Panel, x0, x1, y0, ytop) -> None:
    p.line([(x0, y0), (x1, y0)], "bbd-axis", width=1)
    p.line([(x0, y0), (x0, ytop)], "bbd-axis", width=1)


def alias_wave() -> Panel:
    p = Panel(260, H, "Same samples, two waves",
              "A fast wave at 7/8 cycle per sample and a slow wave at 1/8 cycle per sample. Both pass through the "
              "same nine samples, so the samples alone cannot tell them apart.")
    px = lambda t: 26 + t * 26
    py = lambda v: 122 - 58 * v
    p.line([(px(0), 196), (px(8), 196)], "bbd-axis", width=1)
    for t in range(0, 9, 2):
        p.text(px(t), 212, str(t), "bbd-muted", size=10.5)
    p.text(130, 230, "sample", "bbd-muted", size=10)
    fast = [(px(t / 50), py(math.cos(2 * math.pi * 7 / 8 * t / 50))) for t in range(0, 401)]
    slow = [(px(t / 50), py(math.cos(2 * math.pi / 8 * t / 50))) for t in range(0, 401)]
    p.line(fast, "bbd-axis", width=1.25)
    p.line(slow, width=2.25)
    for t in range(9):
        p.add("bbd-dot", "circle", cx=f"{px(t):.1f}", cy=f"{py(math.cos(2 * math.pi * t / 8)):.1f}", r=4.5)
    p.line([(142, 33), (160, 33)], "bbd-axis", width=1.25)
    p.text(165, 37, "7/8 cycle", "bbd-muted", anchor="start", size=10.5)
    p.line([(142, 48), (160, 48)], width=2.25)
    p.text(165, 52, "1/8 cycle", "bbd-accent", anchor="start", size=10.5, weight=600)
    return p


def alias_fold() -> Panel:
    p = Panel(260, H, "Apparent frequency",
              "Apparent frequency against true frequency, in cycles per sample. It rises from 0 to the limit of "
              "0.5, then falls back to 0 at 1. A true frequency of 7/8 appears as 1/8, the same as a true 1/8.")
    px = lambda f: 34 + f * 196
    py = lambda a: 188 - a * 272
    axes(p, px(0), 238, py(0), 44)
    p.line([(px(0.5), py(0)), (px(0.5), 46)], "bbd-guide", width=1, dash="3 3")
    p.text(px(0.5) + 5, 58, "limit", "bbd-muted", anchor="start", size=10.5)
    p.line([(px(0), py(0)), (px(0.5), py(0.5)), (px(1), py(0))], width=2.25)
    a = 1 / 8
    p.line([(px(a), py(a)), (px(1 - a), py(a))], "bbd-line", width=1.25, dash="3 3")
    for f in (a, 1 - a):
        p.line([(px(f), py(0)), (px(f), py(a))], "bbd-guide", width=1, dash="3 3")
        p.add("bbd-dot", "circle", cx=f"{px(f):.1f}", cy=f"{py(a):.1f}", r=4.5)
    p.text(px(0.5), py(a) - 8, "both look like 1/8", "bbd-accent", size=10.5, weight=600)
    for f, s in ((0, "0"), (a, "1/8"), (0.5, "0.5"), (1 - a, "7/8"), (1, "1")):
        cls = "bbd-accent" if s in ("1/8", "7/8") else "bbd-muted"
        p.text(px(f), 204, s, cls, size=10.5, weight=600 if cls == "bbd-accent" else None)
    p.text(28, py(0) + 4, "0", "bbd-muted", anchor="end", size=10.5)
    p.text(28, py(0.5) + 4, "0.5", "bbd-muted", anchor="end", size=10.5)
    p.text(130, 224, "true frequency, cycles per sample", "bbd-muted", size=10)
    return p


def weights_panel(title: str, offsets, weights, span: int, aria: str, note: str) -> Panel:
    p = Panel(260, H, title, aria)
    px = lambda o: 138 + o * 12.5
    py = lambda w: 150 - w * 400
    p.line([(px(-8.6), py(0.25)), (px(8.6), py(0.25))], "bbd-guide", width=1, dash="3 3")
    p.line([(px(-8.6), py(0)), (px(8.6), py(0))], "bbd-axis", width=1)
    p.text(24, py(0.25) + 4, "¼", "bbd-muted", anchor="end", size=10.5)
    p.text(24, py(0) + 4, "0", "bbd-muted", anchor="end", size=10.5)
    for o in (-8, -4, 0, 4, 8):
        p.text(px(o), 202, frac_label(o), "bbd-muted", size=10.5)
    p.text(px(0), 222, "offset in HR pixels", "bbd-muted", size=10)
    for o, w in zip(offsets, weights):
        p.line([(px(o), py(0)), (px(o), py(w))], "bbd-axis", width=1)
        p.add("bbd-cool" if w < 0 else "bbd-dot", "circle", cx=f"{px(o):.1f}", cy=f"{py(w):.1f}", r=3.6)
    y = 172
    p.line([(px(-span / 2), y), (px(span / 2), y)], "bbd-axis", width=1)
    for o in (-span / 2, span / 2):
        p.line([(px(o), y - 4), (px(o), y + 4)], "bbd-axis", width=1)
    p.text(px(0), y + 15, note, "bbd-muted", size=10)
    return p


def filter_response() -> Panel:
    p = Panel(260, H, "Contrast kept",
              "Fraction of contrast each filter keeps, from 0 to 0.5 cycles per HR pixel. The ideal filter keeps "
              "everything up to the LR limit of 0.125 and nothing above it. The bicubic filter keeps about half at "
              "the limit and less than 1 percent beyond 0.25. The 4 by 4 average keeps up to 27 percent beyond 0.25.")
    px = lambda f: 34 + f * 400
    py = lambda h: 180 - h * 128
    axes(p, px(0), 238, py(0), 44)
    p.line([(px(0.125), py(0)), (px(0.125), 46)], "bbd-guide", width=1, dash="3 3")
    p.text(px(0.125) + 5, 62, "LR limit", "bbd-muted", anchor="start", size=10.5)
    p.line([(px(0), py(1)), (px(0.125), py(1)), (px(0.125), py(0)), (px(0.5), py(0))], "bbd-axis", width=1.75)
    f = np.linspace(0, 0.5, 251)
    box = np.abs(response(BOX, BOX_OFFSETS, f))
    bic = np.abs(response(BIC, BIC_OFFSETS, f))
    p.line(list(zip(px(f), py(box))), width=2, dash="5 4")
    p.line(list(zip(px(f), py(bic))), width=2.25)
    legend(p, 150, 56, [("bbd-axis", 1.75, None, "ideal", "bbd-muted"),
                        ("bbd-line", 2, "5 4", "average", "bbd-accent"),
                        ("bbd-line", 2.25, None, "bicubic", "bbd-accent")])
    for v, s in ((0, "0"), (0.125, "0.125"), (0.25, "0.25"), (0.5, "0.5")):
        p.text(px(v), 196, s, "bbd-muted", size=10.5)
    p.text(28, py(1) + 4, "1", "bbd-muted", anchor="end", size=10.5)
    p.text(28, py(0) + 4, "0", "bbd-muted", anchor="end", size=10.5)
    p.text(136, 216, "cycles per HR pixel", "bbd-muted", size=10)
    return p


def psf_shapes() -> Panel:
    k = psfs()
    p = Panel(260, H, "Three point spread functions",
              "The image of one bright point under each blur, brighter for larger weights. The Gaussian is a soft "
              "spot 7 pixels across, the disk is a flat round spot of radius 3, and motion is a flat line 10 pixels "
              "long.")
    c = 11

    def grid(kernel, rows, cols, x0, y0):
        sub = kernel[20 - rows // 2:20 - rows // 2 + rows, 20 - cols // 2:20 - cols // 2 + cols]
        top = sub.max()
        for r in range(rows):
            for q in range(cols):
                p.add("bbd-pixel", "rect", x=x0 + q * c, y=y0 + r * c, width=c, height=c,
                      fill=gray(255 * sub[r, q] / top), stroke_width=0.5)

    grid(k["gaussian"], 9, 9, 20, 34)
    grid(k["disk"], 9, 9, 141, 34)
    p.text(20 + 4.5 * c, 148, "Gaussian, σ = 1.6", "bbd-label", size=10.5)
    p.text(141 + 4.5 * c, 148, "disk, radius 3", "bbd-label", size=10.5)
    grid(k["motion"], 3, 12, 130 - 6 * c, 164)
    p.text(130, 214, "motion, 10 pixels", "bbd-label", size=10.5)
    return p


def mtf_panel() -> Panel:
    k = psfs()
    p = Panel(260, H, "Contrast kept (MTF)",
              "MTF along a row, from 0 to 0.5 cycles per pixel. The Gaussian falls smoothly toward zero. The disk "
              "reaches almost zero near 0.2 and then rises a little. The motion blur reaches exactly zero at 0.1, "
              "0.2, 0.3, and 0.4.")
    px = lambda f: 34 + f * 400
    py = lambda h: 180 - h * 128
    axes(p, px(0), 238, py(0), 44)
    f = np.linspace(0, 0.5, 501)
    p.line(list(zip(px(f), py(row_mtf(k["motion"], f)))), "bbd-axis", width=1.75)
    p.line(list(zip(px(f), py(row_mtf(k["disk"], f)))), width=2, dash="5 4")
    p.line(list(zip(px(f), py(row_mtf(k["gaussian"], f)))), width=2.25)
    legend(p, 150, 56, [("bbd-line", 2.25, None, "Gaussian", "bbd-accent"),
                        ("bbd-line", 2, "5 4", "disk", "bbd-accent"),
                        ("bbd-axis", 1.75, None, "motion", "bbd-muted")])
    for v, s in ((0, "0"), (0.1, "0.1"), (0.2, "0.2"), (0.3, "0.3"), (0.4, "0.4"), (0.5, "0.5")):
        p.text(px(v), 196, s, "bbd-muted", size=10.5)
    p.text(28, py(1) + 4, "1", "bbd-muted", anchor="end", size=10.5)
    p.text(28, py(0) + 4, "0", "bbd-muted", anchor="end", size=10.5)
    p.text(136, 216, "cycles per pixel", "bbd-muted", size=10)
    return p


BAYER = {"R": "#c9503f", "G": "#4c8a4c", "B": "#3f69b0"}


def bayer(red_only: bool) -> Panel:
    if red_only:
        p = Panel(260, H, "Red samples only",
                  "The same mosaic with only the red pixels kept. They sit on every second row and every second "
                  "column.")
    else:
        p = Panel(260, H, "Bayer mosaic",
                  "A 6 by 6 patch of the Bayer color filter mosaic. Each 2 by 2 tile has red and green on top and "
                  "green and blue below, so half the pixels are green.")
    c, x0, y0 = 26, 52, 36
    for r in range(6):
        for q in range(6):
            name = ("R", "G")[q % 2] if r % 2 == 0 else ("G", "B")[q % 2]
            x, y = x0 + q * c, y0 + r * c
            if red_only and name != "R":
                p.add("bbd-guide", "rect", x=x + 0.5, y=y + 0.5, width=c - 1, height=c - 1, rx=2, stroke_width=1)
                continue
            p.parts.append(f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{c - 1}" height="{c - 1}" rx="2" '
                           f'fill="{BAYER[name]}"/>')
            p.parts.append(f'<text x="{x + c / 2:g}" y="{y + c / 2 + 4:g}" text-anchor="middle" font-size="11" '
                           f'font-weight="600" fill="#ffffff">{name}</text>')
    note = "every 2nd row and column" if red_only else "half the pixels are green"
    p.text(130, 214, note, "bbd-muted", size=10.5)
    return p


def diagrams() -> None:
    SVG.mkdir(parents=True, exist_ok=True)
    files = {
        "sampling-alias-wave.svg": alias_wave(),
        "sampling-alias-fold.svg": alias_fold(),
        "sampling-weights-box.svg": weights_panel(
            "4 × 4 average", BOX_OFFSETS, BOX, 4,
            "Weights of the 4 by 4 average along one axis: four HR pixels around the LR pixel center, each with "
            "weight one quarter.", "4 HR pixels"),
        "sampling-weights-bicubic.svg": weights_panel(
            "Bicubic ×4", BIC_OFFSETS, BIC, 16,
            "Weights of Pillow's bicubic filter for a 4 times reduction, along one axis: 16 HR pixels, largest near "
            "the center, with small negative weights 5 to 8 pixels away.", "16 HR pixels"),
        "sampling-filter-response.svg": filter_response(),
        "sampling-psf-shapes.svg": psf_shapes(),
        "sampling-mtf.svg": mtf_panel(),
        "sampling-bayer.svg": bayer(False),
        "sampling-bayer-red.svg": bayer(True),
    }
    for name, panel in files.items():
        (SVG / name).write_text(panel.svg(), encoding="utf-8")
        print("wrote", (SVG / name).relative_to(ROOT))


def numbers() -> None:
    """Values quoted in the chapter text."""
    for f in (0.125, 0.25, 0.366):
        print(f"response at {f}: average {response(BOX, BOX_OFFSETS, f):+.3f}, "
              f"bicubic {response(BIC, BIC_OFFSETS, f):+.3f}")
    f = np.linspace(0.25, 0.5, 2501)
    print(f"largest beyond 0.25: average {np.abs(response(BOX, BOX_OFFSETS, f)).max():.3f}, "
          f"bicubic {np.abs(response(BIC, BIC_OFFSETS, f)).max():.4f}")
    for name, k in psfs().items():
        print(name, " ".join(f"{row_mtf(k, np.array([v]))[0]:.3f}" for v in (0.05, 0.1, 0.2, 0.25)))


if __name__ == "__main__":
    images()
    diagrams()
    numbers()
