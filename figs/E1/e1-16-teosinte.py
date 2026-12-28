"""E1, Chapter 16, fig:e1-16-teosinte (04-crops-and-their-wild-relatives.md). Teosinte and maize, each with one ear drawn
larger. Our own drawing, not to scale."""

import numpy as np

from _e1_16 import CODE, EARTH, lines, maize_ear, teosinte_ear, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
GREEN = tint("ink", 0.68)


def blade(c, x, y, long, side, rise=0.5, wide=0.07):
    """A leaf that starts at (x, y), rises and bends down."""
    t = np.linspace(0, 1, 18)
    px = x + side * long * t
    py = y + long * (rise * 1.9 * t - 1.35 * rise * 1.35 * t ** 2.2)
    half = wide * np.sin(np.pi * (0.12 + 0.88 * t)) ** 0.7
    c.polygon([*zip(px, py + half, strict=True), *zip(px[::-1], (py - half)[::-1], strict=True)], fill=GREEN, color="ink", width=0.5)


def tassel(c, x, y, s):
    for a in (-0.42, -0.22, 0.0, 0.22, 0.42):
        c.spline([(x, y), (x + 0.45 * a * s, y + 0.55 * s), (x + 1.1 * a * s, y + (1 - 0.6 * abs(a)) * s)], color=tint(EARTH, 0.1), width=1.0)


def stem(c, foot, top, h_leaves, leaf, wide, thick):
    (x0, y0), (x1, y1) = foot, top
    bend = [(x0, y0), (x0 + 0.62 * (x1 - x0), y0 + 0.4 * (y1 - y0)), (x1, y1)]
    c.spline(bend, color="ink", width=thick + 1.0)
    c.spline(bend, color=GREEN, width=thick)
    for k, u in enumerate(h_leaves):
        if u < 0.4:
            q = u / 0.4
            p = (x0 + 0.62 * q * (x1 - x0), y0 + u * (y1 - y0))
        else:
            q = (u - 0.4) / 0.6
            p = (x0 + (0.62 + 0.38 * q) * (x1 - x0), y0 + u * (y1 - y0))
        blade(c, *p, leaf, 1 if k % 2 else -1, wide=wide)
    tassel(c, x1, y1, 0.3)


@figure("e1-16-teosinte", size=(W, H), aspect="equal",
        alt="Left teosinte, a grass with several branched stems, and beside it a thin ear with eight triangular seeds in a"
            " row. Right maize, one thick stem with broad leaves and one large ear, and beside it a thick ear with many"
            " rows of grains.")
def teosinte(c):
    c.view(0, W, 0, H)
    c.segment((0.05, 0.5), (1.62, 0.5), color="ink", width=0.8)
    c.segment((2.78, 0.5), (4.1, 0.5), color="ink", width=0.8)
    for k, (dx, h) in enumerate(((-0.55, 1.7), (0.58, 1.78), (-0.27, 2.02), (0.3, 2.08), (0.02, 2.2))):
        stem(c, (0.92 + 0.12 * dx, 0.5), (0.92 + dx, 0.5 + h), (0.25 + 0.03 * k, 0.45, 0.62, 0.78), 0.36, 0.022, 1.6)
        for u, m in ((0.55, -1), (0.7, 1)):
            x = 0.92 + 0.12 * dx + (0.62 + 0.38 * (u - 0.4) / 0.6) * 0.88 * dx
            teosinte_ear(c, x + 0.05 * m, 0.5 + u * h, 0.16, seeds=5)
    teosinte_ear(c, 2.15, 0.95, 1.05, seeds=8)
    maize_x = 3.45
    stem(c, (maize_x, 0.5), (maize_x, 2.65), (0.12, 0.24, 0.52, 0.64, 0.76, 0.88), 0.68, 0.05, 4.5)
    maize_ear(c, maize_x + 0.16, 1.24, 0.44, rows=5, ranks=9)
    maize_ear(c, 4.68, 0.76, 1.5, wide=0.29, rows=8, ranks=22)
    c.text((0.92, 3.28), "teosinte", size="small")
    c.text((maize_x, 3.28), "maize", size="small")
    c.text((0.92, 0.32), "\\strut many stems")
    c.text((maize_x, 0.32), "\\strut one stem")
    lines(c, 2.15, 0.32 + 0.33, ["5 to 12 seeds", "in hard cases"])
    lines(c, 4.68, 0.42, ["hundreds of", "naked grains"])
