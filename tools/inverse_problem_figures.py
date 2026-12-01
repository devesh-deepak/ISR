#!/usr/bin/env python3
"""Draw the figures of Chapter 4, the inverse problem (docs/01-image-formation/04-inverse-problem.md).

Images (docs/assets/img/image-formation/inverse-*.png) use the same computation as the chapter's script,
docs/assets/code/null_space.py: the grayscale cat x, its 4 x 4 block averages y, and three HR images with the same
block averages. The diagram (docs/assets/diagrams/inverse-pair.svg) draws one pair of pixels whose average is 100.

Run from the repository root:  python3 tools/inverse_problem_figures.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from interpolation_diagrams import H, Panel  # same drawing helpers and panel size as the Lesson 2 diagrams

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "docs" / "assets" / "img" / "lessons"
IMG = ROOT / "docs" / "assets" / "img" / "image-formation"
DIAGRAMS = ROOT / "docs" / "assets" / "diagrams"
S = 4  # block size and scale factor


def load(name: str) -> np.ndarray:
    return np.asarray(Image.open(LESSONS / name).convert("L"), dtype=float)


def down(x: np.ndarray) -> np.ndarray:
    """A: average each S x S block."""
    h, w = x.shape
    return x.reshape(h // S, S, w // S, S).mean(axis=(1, 3))


def up(y: np.ndarray) -> np.ndarray:
    """The pseudo-inverse of A: copy each value into its block."""
    return np.kron(y, np.ones((S, S)))


def save(a: np.ndarray, name: str) -> None:
    if a.min() < 0 or a.max() > 255:
        raise ValueError(f"{name}: values outside 0..255")
    Image.fromarray(np.round(a).astype(np.uint8)).save(IMG / name)
    print("wrote", (IMG / name).relative_to(ROOT))


def images() -> None:
    x = load("cat-original.png")
    y = down(x)
    z = load("zoneplate-hr.png")
    rings = z - up(down(z))
    room = np.minimum(y, 255 - y)
    gain = np.minimum(0.3, room / np.abs(rings).max())
    hidden = up(gain) * rings
    for name, est in (("blocks", up(y)), ("original", x), ("rings", up(y) + hidden)):
        assert np.abs(down(est) - y).max() < 1e-9  # every estimate has the block averages y
        save(est, f"inverse-{name}.png")
    # The parts y cannot see, shown around middle gray
    save(128 + x - up(y), "inverse-detail.png")
    save(128 + hidden, "inverse-detail-rings.png")


def sub(name: str, index: str) -> str:
    return f'{name}<tspan dy="3" font-size="8">{index}</tspan>'


def pair_panel() -> Panel:
    p = Panel(260, H, "Two pixels, one average",
              "Axes x1 and x2 run from 0 to 200. A line from (0, 200) to (200, 0) holds every pair of pixel values "
              "whose average is 100. Copying the average into both pixels gives (100, 100), the point of the line "
              "closest to the origin. Arrows along the line add a null-space step that raises one pixel and lowers "
              "the other by the same amount, so the average stays 100.")
    X = lambda v: 52 + 0.76 * v
    Y = lambda v: 202 - 0.76 * v
    p.line([(X(0), Y(0)), (X(236), Y(0))], "bbd-axis", width=1)
    p.line([(X(0), Y(0)), (X(0), Y(214))], "bbd-axis", width=1)
    p.text(X(236) + 4, Y(0) + 4, sub("x", "1"), "bbd-muted", anchor="start", size=11)
    p.text(X(0), Y(214) - 6, sub("x", "2"), "bbd-muted", size=11)
    p.text(X(0) - 7, Y(0) + 13, "0", "bbd-muted", size=10.5)
    for v in (100, 200):
        p.line([(X(v), Y(0)), (X(v), Y(0) + 4)], "bbd-axis", width=1)
        p.text(X(v), Y(0) + 16, str(v), "bbd-muted", size=10.5)
        p.line([(X(0) - 4, Y(v)), (X(0), Y(v))], "bbd-axis", width=1)
        p.text(X(0) - 7, Y(v) + 4, str(v), "bbd-muted", anchor="end", size=10.5)
    p.line([(X(0), Y(200)), (X(200), Y(0))], width=2)  # every pair (x1, x2) with average 100
    p.text(X(20) + 7, Y(180) - 5, "average 100", "bbd-accent", anchor="start", size=10.5, weight=600)
    # Null-space steps (t, -t) keep the average: arrows beside the line, on its upper-right side
    off = (6.4, -6.4)
    for t in (-40, 40):
        start = (X(100 + 0.2 * t) + off[0], Y(100 - 0.2 * t) + off[1])
        p.arrow(*start, X(100 + t) + off[0], Y(100 - t) + off[1])
    p.text(X(140) + 12, Y(60) - 10, "null space", "bbd-cool", anchor="start", size=10.5, weight=600)
    p.add("bbd-dot", "circle", cx=f"{X(100):.1f}", cy=f"{Y(100):.1f}", r=4.5)
    p.text(X(100) - 9, Y(100) + 15, "copy", "bbd-accent", anchor="end", size=10.5, weight=600)
    p.text(X(100) - 9, Y(100) + 27, "100, 100", "bbd-label", anchor="end", size=10.5)
    return p


def main() -> None:
    IMG.mkdir(parents=True, exist_ok=True)
    images()
    out = DIAGRAMS / "inverse-pair.svg"
    out.write_text(pair_panel().svg(), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
