#!/usr/bin/env python3
"""Draw the figures in Chapter 3 · The degradation model (docs/01-image-formation/03-degradation-model.md).

Images: the chapter's reader script, docs/assets/code/degrade.py, runs on the HR cat in a temporary folder, and its
outputs are copied to docs/assets/img/image-formation/degradation-*.png. The figures therefore show exactly what a
reader's run produces (BD, DN, and the noise-order and JPEG examples).

Diagrams: the matrix example x = [16, 48, 144, 208], s = 2, pair averaging, drawn with the Panel helpers from
tools/interpolation_diagrams.py into docs/assets/diagrams/degradation-matrix-*.svg. Every number is computed here.

Run from the repository root:  python3 tools/degradation_figures.py
"""
from __future__ import annotations

import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from interpolation_diagrams import H, Panel

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
IMG = DOCS / "assets" / "img" / "image-formation"
DIAGRAMS = DOCS / "assets" / "diagrams"

X = [16, 48, 144, 208]                       # four HR pixels
A = [[0.5, 0.5, 0, 0], [0, 0, 0.5, 0.5]]     # average each pair (s = 2)


def mat_vec(m, v):
    return [sum(a * b for a, b in zip(row, v)) for row in m]


def transpose(m):
    return [list(col) for col in zip(*m)]


# ----------------------------------------------------------------------------- images
def images() -> None:
    IMG.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(DOCS / "assets" / "img" / "lessons" / "cat-original.png", tmp)
        shutil.copy(DOCS / "assets" / "code" / "degrade.py", tmp)
        run = subprocess.run([sys.executable, "degrade.py"], cwd=tmp, check=True, capture_output=True, text=True)
        print(run.stdout, end="")
        for name in ("bd", "dn", "after", "before", "jpeg"):
            target = IMG / f"degradation-{name}.png"
            shutil.copy(Path(tmp) / f"cat-{name}.png", target)
            print("wrote", target.relative_to(ROOT))


# ----------------------------------------------------------------------------- diagrams
HR_X = [72, 122, 172, 222]   # centers of the four HR pixels
LR_X = [97, 197]             # centers of the two LR pixels
TOP, BOTTOM = 80, 182        # rows


def symbol(name: str) -> str:
    """Row labels such as x, y, A^T y, and A A^T y, with a raised T that every font can draw."""
    t = '<tspan dy="-5" font-size="8">T</tspan><tspan dy="5">'
    return {"x": "x", "y": "y", "ATy": f"A{t}y</tspan>", "AATy": f"AA{t}y</tspan>"}[name]


def link(p: Panel, x1, y1, r1, x2, y2, r2, hr_x, lr_x) -> None:
    """An arrow from one pixel to another, with the weight 1/2 on the outer side of its pair."""
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    p.arrow(x1 + ux * (r1 + 2), y1 + uy * (r1 + 2), x2 - ux * (r2 + 4), y2 - uy * (r2 + 4))
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    outer = -1 if hr_x < lr_x else 1         # left arrow of a pair: label on its left; right arrow: on its right
    p.text(mx + 11 * outer, my + 4, "½", "bbd-accent", anchor="end" if outer < 0 else "start", size=11.5,
           weight=600)


def matrix_panel(title: str, aria: str, top: list[float], bottom: list[float], top_name: str, bottom_name: str,
                 spread: bool) -> Panel:
    """Two rows of pixels joined by weight-1/2 arrows. spread=False: four pixels average into two (A).
    spread=True: two pixels spread into four (A^T)."""
    p = Panel(260, H, title, aria)
    top_x, bottom_x = (LR_X, HR_X) if spread else (HR_X, LR_X)
    r_top, r_bottom = (17, 15) if spread else (15, 17)
    p.text(12, TOP + 4, symbol(top_name), "bbd-muted", anchor="start", size=12, weight=600)
    p.text(12, BOTTOM + 4, symbol(bottom_name), "bbd-muted", anchor="start", size=12, weight=600)
    for j, bx in enumerate(bottom_x):
        for i, tx in enumerate(top_x):
            joined = (i == j // 2) if spread else (j == i // 2)
            if joined:
                hr_x, lr_x = (bx, tx) if spread else (tx, bx)
                link(p, tx, TOP, r_top, bx, BOTTOM, r_bottom, hr_x, lr_x)
    for tx, v in zip(top_x, top):
        p.pixel(tx, TOP, v, r=r_top)
    for bx, v in zip(bottom_x, bottom):
        p.pixel(bx, BOTTOM, v, r=r_bottom)
    return p


def diagrams() -> None:
    y = mat_vec(A, X)                      # [32, 176]
    aty = mat_vec(transpose(A), y)         # [16, 16, 88, 88]
    aaty = mat_vec(A, aty)                 # [16, 88]
    assert y == [32, 176] and aty == [16, 16, 88, 88] and aaty == [16, 88]
    fmt = lambda v: ", ".join(f"{a:g}" for a in v)
    files = {
        "degradation-matrix-a.svg": matrix_panel(
            "A averages each pair",
            f"The HR pixels {fmt(X)}. Each LR pixel averages one pair with weights one half: "
            f"16 and 48 give 32, 144 and 208 give 176, so y = {fmt(y)}.",
            X, y, "x", "y", spread=False),
        "degradation-matrix-at.svg": matrix_panel(
            'A<tspan dy="-4" font-size="8">T</tspan><tspan dy="4"> spreads each value back</tspan>',
            f"The LR pixels {fmt(y)}. The adjoint sends each value back to both pixels of its pair with weight one "
            f"half, giving {fmt(aty)}.",
            y, aty, "y", "ATy", spread=True),
        "degradation-matrix-aat.svg": matrix_panel(
            "A again gives half of y",
            f"Averaging the pairs of {fmt(aty)} gives {fmt(aaty)}, half of y = {fmt(y)}. "
            f"So A after its adjoint does not return y.",
            aty, aaty, "ATy", "AATy", spread=False),
    }
    for name, panel in files.items():
        (DIAGRAMS / name).write_text(panel.svg(), encoding="utf-8")
        print("wrote", (DIAGRAMS / name).relative_to(ROOT))


if __name__ == "__main__":
    images()
    diagrams()
