#!/usr/bin/env python3
"""Draw the interpolation diagrams in Lesson 2 (docs/assets/diagrams/*.svg).

Every number in the drawings is computed here from the lesson's worked example: a target a quarter of the way from
column 0 to column 1 and from row 0 to row 1, on a grid of 16 and 144 above and 80 and 208 below. Bicubic uses
Pillow's curve (Keys, a = -0.5).

Lesson 2 includes each file inline with `--8<--`, so the `bbd-*` classes take their colors from
docs/stylesheets/extra.css and follow the light or dark theme. The fill and stroke attributes are fallbacks for
opening a file on its own.

Run from the repository root:  python3 tools/interpolation_diagrams.py
"""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets" / "diagrams"

GRID = [[16, 16, 144, 144], [16, 16, 144, 144], [80, 80, 208, 208], [80, 80, 208, 208]]  # rows and columns -1..2
T = 0.25                                       # the target's offset from column 0 (and from row 0)
COLUMNS = (-1, 0, 1, 2)
DIST = [c - T for c in COLUMNS]                # distance from the target to each column: -1.25, -0.25, 0.75, 1.75
CORNERS = [(60, 60), (200, 60), (60, 200), (200, 200)]  # the 2 x 2 panels: pixels 16, 144, 80, 208, 140 apart


def keys(x: float, a: float = -0.5) -> float:
    """Bicubic weight curve used by Pillow."""
    x = abs(x)
    if x <= 1:
        return (a + 2) * x**3 - (a + 3) * x**2 + 1
    if x < 2:
        return a * x**3 - 5 * a * x**2 + 8 * a * x - 4 * a
    return 0.0


def tent(x: float) -> float:
    return max(0.0, 1.0 - abs(x))


def box(x: float) -> float:
    return 1.0 if -0.5 <= x < 0.5 else 0.0


def row0(c: int) -> int:
    """Row 0 of the grid, continued with 16 to the left and 144 to the right."""
    return 16 if c <= 0 else 144


def along_row(kernel, x: float) -> float:
    return sum(row0(c) * kernel(x - c) for c in range(math.floor(x) - 3, math.floor(x) + 4))


# ----------------------------------------------------------------------------- drawing helpers
FALLBACK = {  # used only when a file is opened on its own; the site's stylesheet overrides these
    "bbd-title": 'fill="#6b6b6b"', "bbd-muted": 'fill="#6b6b6b"', "bbd-label": 'fill="#1f1f1f"',
    "bbd-axis": 'stroke="#a3a3a3" fill="none"', "bbd-guide": 'stroke="#b8b8b8" fill="none"',
    "bbd-pixel": 'stroke="#a3a3a3"', "bbd-line": 'stroke="#d97757" fill="none"', "bbd-dot": 'fill="#d97757"',
    "bbd-accent": 'fill="#a5492b"', "bbd-cool": 'fill="#41679b"', "bbd-zone": 'fill="#d97757" fill-opacity="0.13"',
    "bbd-ring": 'stroke="#d97757"', "bbd-bg": 'fill="#ffffff"',
}


def gray(v: float) -> str:
    v = max(0, min(255, round(v)))
    return f"rgb({v},{v},{v})"


class Panel:
    def __init__(self, w: int, h: int, title: str, label: str):
        self.w, self.h, self.label = w, h, label
        self.parts: list[str] = []
        self.text(12, 19, title, "bbd-title", anchor="start", size=11.5, weight=600)

    def add(self, cls: str, tag: str, **attrs) -> None:
        a = " ".join(f'{k.rstrip("_").replace("_", "-")}="{v}"' for k, v in attrs.items())
        self.parts.append(f'<{tag} class="{cls}" {FALLBACK.get(cls, "")} {a}/>'.replace("  ", " "))

    def text(self, x, y, s, cls="bbd-label", anchor="middle", size=12, weight=None) -> None:
        w = f' font-weight="{weight}"' if weight else ""
        self.parts.append(f'<text class="{cls}" {FALLBACK.get(cls, "")} x="{x:g}" y="{y:g}" '
                          f'text-anchor="{anchor}" font-size="{size}"{w}>{s}</text>')

    def pixel(self, x, y, v, r=14, ring=None) -> None:
        """A pixel drawn as a disc in its own gray, with its value inside."""
        self.add("bbd-pixel", "circle", cx=f"{x:g}", cy=f"{y:g}", r=r, fill=gray(v), stroke_width=1)
        if ring:
            self.add("bbd-ring", "circle", cx=f"{x:g}", cy=f"{y:g}", r=r + 1.6, fill="none", stroke_width=ring)
        ink = "#ffffff" if v <= 128 else "#141413"
        self.parts.append(f'<text x="{x:g}" y="{y + 4:g}" text-anchor="middle" font-size="{11 if r < 13 else 12}" '
                          f'font-weight="600" fill="{ink}">{round(v)}</text>')

    def line(self, points, cls="bbd-line", width=1.75, dash=None) -> None:
        d = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        extra = {"stroke_dasharray": dash} if dash else {}
        self.add(cls, "polyline", points=d, stroke_width=width, stroke_linecap="round", stroke_linejoin="round", **extra)

    def arrow(self, x1, y1, x2, y2) -> None:
        self.line([(x1, y1), (x2, y2)], width=1.5)
        ang = math.atan2(y2 - y1, x2 - x1)
        tip = [(x2 + 1.5 * math.cos(ang), y2 + 1.5 * math.sin(ang))]
        for s in (2.6, -2.6):
            tip.append((x2 - 6 * math.cos(ang) + s * math.sin(ang), y2 - 6 * math.sin(ang) - s * math.cos(ang)))
        self.add("bbd-dot", "polygon", points=" ".join(f"{x:.1f},{y:.1f}" for x, y in tip))

    def step(self, x, y, n) -> None:
        """A small circled step number that matches the numbered steps in the text."""
        self.add("bbd-ring", "circle", cx=x, cy=y, r=7.5, fill="none", stroke_width=1.25)
        self.text(x, y + 3.8, str(n), "bbd-accent", size=10.5, weight=700)

    def svg(self) -> str:
        body = "".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" class="bbd" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-label="{self.label}">{body}</svg>\n')


# ----------------------------------------------------------------------------- panels
H = 236  # every panel has the same size, so a figure's panels line up


def nearest_closest() -> Panel:
    p = Panel(260, H, "Copy the closest pixel",
              "The four pixels around the target: 16 and 144 above, 80 and 208 below. Dashed lines halfway between "
              "them split the area into four regions. The target lies in the region of the pixel 16, so it becomes 16.")
    p.add("bbd-zone", "rect", x=16, y=32, width=114, height=98, rx=6)
    p.line([(130, 30), (130, 228)], "bbd-guide", width=1, dash="3 3")
    p.line([(12, 130), (250, 130)], "bbd-guide", width=1, dash="3 3")
    p.text(135, 42, "halfway", "bbd-muted", anchor="start", size=10.5)
    for (x, y), v in zip(CORNERS, (16, 144, 80, 208)):
        p.pixel(x, y, v, r=15)
    p.pixel(95, 95, 16, r=12, ring=2.5)
    p.text(95, 124, "target", "bbd-accent", size=10.5, weight=600)
    return p


def bilinear_blend() -> Panel:
    p = Panel(260, H, "Blend rows, then columns",
              "Step 1: a quarter of the way from 16 to 144 gives 48, and from 80 to 208 gives 112. Step 2: a quarter "
              "of the way from 48 to 112 gives 64 at the target.")
    p.line([(75, 60), (185, 60)])
    p.line([(75, 200), (185, 200)])
    p.line([(95, 72), (95, 187)], dash="4 3")
    for (x, y), v in zip(CORNERS, (16, 144, 80, 208)):
        p.pixel(x, y, v, r=15)
    p.pixel(95, 60, 48, r=11)
    p.pixel(95, 200, 112, r=11)
    p.pixel(95, 95, 64, r=12, ring=2.5)
    p.text(113, 99, "target", "bbd-accent", anchor="start", size=10.5, weight=600)
    p.step(150, 45, 1)
    p.step(150, 185, 1)
    p.step(111, 160, 2)
    return p


def bicubic_passes() -> Panel:
    w128 = [round(keys(d) * 128) for d in DIST]
    p = Panel(260, H, "Two passes over 16 pixels",
              "A 4 by 4 grid of pixels. Pass 1 blends each row with the column weights -9, 111, 29, and -3 (in "
              "128ths), giving 42, 42, 106, and 106. Pass 2 blends those four results with the same weights, giving 55.")
    xs, ys = (64, 101, 138, 175), (60, 97, 134, 171)
    p.text(12, 41, "in 128ths", "bbd-muted", anchor="start", size=10)
    for x, wt in zip(xs, w128):
        p.text(x, 37, f"{wt:+d}".replace("+", "").replace("-", "−"), "bbd-cool" if wt < 0 else "bbd-accent", size=10.5,
               weight=600)
    for y, wt in zip(ys, w128):
        p.text(38, y + 4, f"{wt:d}".replace("-", "−"), "bbd-cool" if wt < 0 else "bbd-accent", anchor="end", size=10.5,
               weight=600)
    for y, row in zip(ys, GRID):
        for x, v in zip(xs, row):
            p.pixel(x, y, v, r=12.5)
    rows = [sum(keys(d) * v for d, v in zip(DIST, r)) for r in GRID]
    for y, v in zip(ys, rows):
        p.arrow(192, y, 207, y)
        p.pixel(224, y, v, r=12.5)
    final = sum(keys(d) * r for d, r in zip(DIST, rows))
    p.arrow(224, 188, 224, 199)
    p.pixel(224, 215, final, r=12.5, ring=2.5)
    p.step(200, 37, 1)
    p.step(200, 208, 2)
    return p


def weights(kernel, title: str, labels: list[str], aria: str, extra: str = "") -> Panel:
    p = Panel(260, H, title, aria)
    px = lambda d: 30 + (d + 2) * 50
    py = lambda wt: 166 - wt * 104
    p.line([(24, py(1)), (236, py(1))], "bbd-guide", width=1, dash="3 3")
    p.line([(24, py(0)), (236, py(0))], "bbd-axis", width=1)
    p.text(16, py(1) + 4, "1", "bbd-muted", size=10.5)
    p.text(16, py(0) + 4, "0", "bbd-muted", size=10.5)
    for d in (-2, -1, 1, 2):
        p.text(px(d), 214, f"{d:d}".replace("-", "−"), "bbd-muted", size=10.5)
    p.text(px(0), 214, "target", "bbd-accent", size=10.5, weight=600)
    p.text(130, 230, "distance in pixels", "bbd-muted", size=10)
    if kernel is box:  # vertical sides at half a pixel
        pts = [(px(-2), py(0)), (px(-0.5), py(0)), (px(-0.5), py(1)), (px(0.5), py(1)), (px(0.5), py(0)),
               (px(2), py(0))]
    else:
        pts = [(px(x / 100), py(kernel(x / 100))) for x in range(-200, 201, 2)]
    p.line(pts, width=2)
    for d, lab in zip(DIST, labels):
        wt = kernel(d)
        p.line([(px(d), py(0)), (px(d), py(wt))], "bbd-axis", width=1)
        neg = wt < -1e-9
        p.add("bbd-cool" if neg else ("bbd-dot" if wt > 1e-9 else "bbd-muted"), "circle", cx=f"{px(d):.1f}",
              cy=f"{py(wt):.1f}", r=4.5)
        if not lab:
            continue
        cls = "bbd-cool" if neg else "bbd-accent"
        if neg:
            p.text(px(d), py(wt) + 16, lab, cls, size=11, weight=600)
        elif wt > 0.999:  # a full weight of 1: above the dot
            p.text(px(d), py(wt) - 9, lab, cls, size=11, weight=600)
        else:  # beside the dot, on the side away from the peak, so it stays clear of the curve
            p.text(px(d) + (-8 if d < 0 else 8), py(wt) + 4, lab, cls, anchor="end" if d < 0 else "start", size=11,
                   weight=600)
    if extra:
        p.text(248, 19, extra, "bbd-muted", anchor="end", size=10)
    return p


def along(kernel, title: str, aria: str, note=None) -> Panel:
    p = Panel(260, H, title, aria)
    px = lambda x: 34 + (x + 1.5) * 50
    py = lambda v: 194 - v * 0.84
    for v in (16, 144):
        p.line([(28, py(v)), (240, py(v))], "bbd-guide", width=1, dash="3 3")
        p.text(24, py(v) + 4, str(v), "bbd-muted", anchor="end", size=10.5)
    p.line([(28, py(0)), (240, py(0))], "bbd-axis", width=1)
    for c in COLUMNS:
        p.text(px(c), 214, f"{c:d}".replace("-", "−"), "bbd-muted", size=10.5)
    p.text(134, 230, "column", "bbd-muted", size=10)
    if kernel is box:
        pts = [(px(-1.5), py(16)), (px(0.5), py(16)), (px(0.5), py(144)), (px(2.5), py(144))]
    else:
        pts = [(px(x / 100), py(along_row(kernel, x / 100))) for x in range(-150, 251, 2)]
    p.line(pts, width=2)
    for c in COLUMNS:
        p.pixel(px(c), py(row0(c)), row0(c), r=6.5)
        p.parts[-1] = ""  # no value inside such a small disc; the dashed guides give 16 and 144
    v = along_row(kernel, T)
    p.line([(px(T), py(0)), (px(T), py(v) + 6)], "bbd-line", width=1.25, dash="3 3")
    p.add("bbd-dot", "circle", cx=f"{px(T):.1f}", cy=f"{py(v):.1f}", r=4.5)
    if kernel is box:  # above the dot, clear of the jump
        p.text(px(T), py(v) - 11, f"{round(v)}", "bbd-accent", size=12, weight=700)
    else:
        p.text(px(T) + 9, py(v) + 4, f"{round(v)}", "bbd-accent", anchor="start", size=12, weight=700)
    if note:
        note(p, px, py)
    return p


def nearest_note(p, px, py):
    p.text(px(0.5) + 6, py(80) + 4, "jumps halfway", "bbd-muted", anchor="start", size=10.5)


def bicubic_note(p, px, py):
    p.text(px(-0.5), py(16) - 9, "dips to 8", "bbd-cool", size=10.5, weight=600)
    p.text(px(1.5), py(152) - 8, "rises to 152", "bbd-cool", size=10.5, weight=600)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    w128 = [f"{round(keys(d) * 128):d}".replace("-", "−") for d in DIST]
    files = {
        "nearest-closest.svg": nearest_closest(),
        "nearest-weights.svg": weights(box, "Weight by distance", ["", "1", "", ""],
                                       "Weight against distance for nearest neighbor: 1 within half a pixel of the "
                                       "target and 0 beyond. Of the four pixels in a row, only the closest gets weight."),
        "nearest-row.svg": along(box, "Along row 0",
                                 "Row 0 values 16, 16, 144, 144. Nearest neighbor draws flat steps that jump from 16 "
                                 "to 144 halfway between columns 0 and 1. At the target it gives 16.", nearest_note),
        "bilinear-blend.svg": bilinear_blend(),
        "bilinear-weights.svg": weights(tent, "Weight by distance", ["", "¾", "¼", ""],
                                        "Weight against distance for bilinear: a tent that falls in a straight line from "
                                        "1 at the target to 0 one pixel away. The two nearest pixels get 3/4 and 1/4."),
        "bilinear-row.svg": along(tent, "Along row 0",
                                  "Row 0 values 16, 16, 144, 144. Bilinear draws a straight ramp from 16 to 144 "
                                  "between columns 0 and 1. At the target it gives 48."),
        "bicubic-passes.svg": bicubic_passes(),
        "bicubic-weights.svg": weights(keys, "Weight by distance", w128,
                                       "Weight against distance for bicubic: a smooth curve, 1 at the target, dipping "
                                       "slightly below zero between one and two pixels away. The four pixels in a row "
                                       "get -9, 111, 29, and -3 in 128ths.", extra="in 128ths"),
        "bicubic-row.svg": along(keys, "Along row 0",
                                 "Row 0 values 16, 16, 144, 144, continued with 16 to the left and 144 to the right. "
                                 "Bicubic draws an S-shaped curve that gives 42 at the target, dips to 8 just before "
                                 "the edge, and rises to 152 just after it.", bicubic_note),
    }
    for name, panel in files.items():
        (OUT / name).write_text(panel.svg(), encoding="utf-8")
        print("wrote", (OUT / name).relative_to(OUT.parent.parent.parent))


if __name__ == "__main__":
    main()
