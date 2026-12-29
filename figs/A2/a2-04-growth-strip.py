"""A2, Chapter 4, fig:a2-04-growth-strip (section 5). One column of a growth plate at four moments."""

import numpy as np

from _a2_04 import BLOOD, BONE, CARTILAGE, SHADE, cell, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.45
X0, X1 = -0.60, 0.60
OLD = "white"


def column(c, top, shaft, cells):
    """Bone above `top` and below `shaft`, cartilage between them, and the cells from below upward as (height, wide, coloured)."""
    c.polygon([(X0, shaft - 0.05), (X1, shaft - 0.05), (X1, top + 0.05), (X0, top + 0.05)], fill=CARTILAGE, color=None)
    wave = 0.018 * np.sin(np.linspace(0, 14, 30))
    xs = np.linspace(X0, X1, 30)
    c.polygon([*zip(xs, top + wave, strict=True), (X1, 2.62), (X0, 2.62)], fill=BONE, color="ink", width=0.7)
    c.polygon([*zip(xs, shaft + wave, strict=True), (X1, 0.0), (X0, 0.0)], fill=BONE, color="ink", width=0.7)
    y = shaft + 0.05
    for h, a, mine in cells:
        cell(c, 0, y + h / 2, a, h / 2 - 0.008, fill=SHADE if mine else OLD, nucleus=0.3)
        y += h
    return y


@figure("a2-04-growth-strip", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="A strip of four panels with the same column of cartilage cells between the end of the bone on top and the shaft below. In panel a a single round "
            "cell at the top is in colour. In panel b it has become a stack of four flat coloured cells below the top. In panel c these cells have swollen to "
            "large ones, and the end of the bone sits higher. In panel d the place of the lowest cells is filled with new bone, with a vessel and small cells "
            "that grow in from the shaft, and new flat cells stand above.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(X0, X1, 0, 2.62)
    big, mid, flat = (0.25, 0.22), (0.15, 0.21), (0.085, 0.20)
    column(a, 1.56, 0.55, [(*big, 0), (*mid, 0), (*flat, 0), (*flat, 0)])
    cell(a, 0, 1.40, 0.10, 0.09, fill=SHADE, nucleus=0.35)
    say(a, 0, 2.15, "end of the bone")
    say(a, 0, 0.25, "shaft")
    a.caption = "store"
    column(b, 1.62, 0.55, [(*big, 0), (*mid, 0), (*flat, 1), (*flat, 1), (*flat, 1), (*flat, 1)])
    cell(b, 0, 1.50, 0.09, 0.08, nucleus=0.35)
    say(b, 0, 2.15, "end of the bone")
    say(b, 0, 0.25, "shaft")
    b.caption = "divide"
    column(d, 1.95, 0.55, [(0.29, 0.24, 1), (0.29, 0.24, 1), (0.29, 0.24, 1), (0.25, 0.23, 1)])
    cell(d, 0, 1.83, 0.09, 0.08, nucleus=0.35)
    say(d, 0, 2.30, "end of the bone")
    say(d, 0, 0.25, "shaft")
    d.caption = "swell"
    column(e, 2.05, 1.13, [(0.29, 0.24, 1), (0.25, 0.23, 1), (*flat, 0), (*flat, 0)])
    cell(e, 0, 1.96, 0.09, 0.07, nucleus=0.35)
    xs = np.linspace(X0, X1, 30)
    e.polygon([*zip(xs, 1.13 + 0.018 * np.sin(np.linspace(0, 14, 30)), strict=True), (X1, 0.50), (X0, 0.50)], fill=tint("accent", 0.80), color="ink", width=0.7)
    p = sh.spline([(-0.44, 0.50), (-0.46, 0.70), (-0.36, 0.86), (-0.40, 1.03)], 10)
    e.polygon(sh.tube(p, 0.10), fill=BLOOD, color="ink", width=0.5)
    for x, y in ((-0.18, 0.98), (0.04, 1.00), (0.26, 0.98), (0.46, 0.99)):
        e.polygon(oval(x, y, 0.055, 0.05, 20), fill="white", color="ink", width=0.6)
        e.circle((x, y), 0.018, fill="ink", color=None)
    say(e, 0, 2.35, "end of the bone")
    say(e, 0.12, 0.72, "new bone")
    say(e, 0, 0.25, "shaft")
    e.caption = "turn into bone"
