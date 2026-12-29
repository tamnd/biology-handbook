"""B1, Chapter 7, fig:b1-07-opening-plate (index.md). One jar of pond water, and the two numbers of Razumov for one millilitre of it."""

import math

import numpy as np

from _b1_07 import FAINT, GREY, PALE, SHADE, WATER, chain, cell, dish, head, oval, say, scatter, w
from bhb.figlib import figure

W, H = w(1), 3.3


def pond(c):
    """The far bank, the water and the reeds behind the table."""
    x = np.linspace(0.02, 2.25, 40)
    hill = 2.42 + 0.16 * np.sin(1.7 * x + 0.4) + 0.07 * np.sin(4.1 * x)
    c.polygon([(0.02, 2.02), *zip(x, hill, strict=True), (2.25, 2.02)], fill=FAINT, color=None)
    c.polygon([(0.02, 1.02), (2.25, 1.02), (2.25, 2.02), (0.02, 2.02)], fill=WATER, color=None)
    c.segment((0.02, 2.02), (2.25, 2.02), color="muted", width=0.8)
    for px, py, d in ((0.35, 1.86, 0.3), (1.65, 1.90, 0.36), (1.95, 1.66, 0.24), (0.22, 1.58, 0.26), (1.75, 1.40, 0.34)):
        c.segment((px - d / 2, py), (px + d / 2, py), color="muted", width=0.7)
    for k, (px, top, lean) in enumerate(((0.12, 2.75, 0.05), (0.21, 2.95, 0.02), (0.31, 2.66, -0.03), (0.42, 2.86, 0.06), (1.86, 2.80, -0.05), (1.97, 3.02, 0.02), (2.08, 2.72, 0.05))):
        foot = 1.72 + 0.03 * (k % 3)
        c.spline([(px, foot), (px + lean * 0.4, (foot + top) / 2), (px + lean, top)], color=GREY, width=1.2)
        if k % 2:
            c.polygon(oval(px + lean, top - 0.02, 0.034, 0.12), fill=GREY, color="ink", width=0.6)


def jar(c, x, y):
    """A glass jar with water, its foot at (x, y)."""
    a, h = 0.42, 1.12
    glass = [(x - a, y + 0.08), (x - a + 0.08, y), (x + a - 0.08, y), (x + a, y + 0.08), (x + a, y + h - 0.24), (x + a - 0.12, y + h - 0.12), (x + a - 0.12, y + h),
             (x - a + 0.12, y + h), (x - a + 0.12, y + h - 0.12), (x - a, y + h - 0.24)]
    c.polygon(glass, fill="white", color="ink", width=1.2)
    c.polygon([(x - a + 0.05, y + 0.10), (x - a + 0.11, y + 0.05), (x + a - 0.11, y + 0.05), (x + a - 0.05, y + 0.10), (x + a - 0.05, y + 0.72), (x - a + 0.05, y + 0.72)], fill=SHADE, color=None)
    c.segment((x - a + 0.05, y + 0.72), (x + a - 0.05, y + 0.72), color="accent", width=1.0)
    c.rounded_rect(x - a + 0.07, y + h - 0.02, x + a - 0.07, y + h + 0.09, 0.02, color="ink", width=1.0, fill=PALE)


@figure("b1-07-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing in three parts. On the left a glass jar with pond water stands on a table, and a pond with reeds lies behind it. From the jar one "
            "arrow goes up to a round field of view with many small rods, some in pairs and chains, with the words under the microscope 1,018,000. A "
            "second arrow goes down to a round plate of jelly with a few round spots, with the words as colonies on a plate 3,100.")
def opening_plate(c):
    c.view(0, W, 0, H)
    pond(c)
    c.polygon([(0.02, 0.10), (2.25, 0.10), (2.25, 1.02), (0.02, 1.02)], fill="white", color=None)
    c.polygon([(0.02, 0.86), (2.25, 0.86), (2.25, 1.02), (0.02, 1.02)], fill=PALE, color="ink", width=0.8)
    for px in (0.26, 1.93):
        c.polygon([(px, 0.12), (px + 0.14, 0.12), (px + 0.14, 0.86), (px, 0.86)], fill=PALE, color="ink", width=0.8)
    jar(c, 1.14, 0.93)
    cx, up, down, r = 3.32, 2.46, 0.80, 0.74
    c.arrow((1.72, 1.80), (cx - r - 0.10, up - 0.05), color="ink", width=1.6)
    c.arrow((1.72, 1.50), (cx - r - 0.10, down + 0.12), color="ink", width=1.6)
    c.circle((cx, up), r, fill="white", color="ink", width=1.6)
    rng = np.random.default_rng(12)
    for k, (px, py) in enumerate(scatter(rng, 34, r - 0.13, 0.17)):
        a = 180 * rng.random()
        n = 3 if k % 11 == 5 else 2 if k % 6 == 1 else 1
        if n == 1:
            cell(c, cx + px, up + py, 0.10, 0.042, a, fill="accent", width=0.4)
        else:
            chain(c, cx + px * 0.88, up + py * 0.88, n, 0.075, 0.042, a, fill="accent", width=0.4)
    dish(c, cx, down, r)
    for px, py, s in ((-0.30, 0.22, 0.045), (0.18, 0.36, 0.055), (0.36, -0.05, 0.04), (-0.08, -0.10, 0.05), (-0.40, -0.22, 0.05), (0.12, -0.42, 0.045)):
        c.circle((cx + px, down + py), s, fill="accent", color="ink", width=0.5)
    for y, words, number in ((up, ("under the", "microscope"), "1,018,000"), (down, ("as colonies", "on a plate"), "3,100")):
        say(c, 4.68, y + 0.30, words[0])
        say(c, 4.68, y + 0.12, words[1])
        head(c, 4.68, y - 0.14, r"\large " + number)


assert math.isclose(1018000 / 3100, 328, rel_tol=0.01)
