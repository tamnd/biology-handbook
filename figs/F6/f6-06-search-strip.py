"""F6, Chapter 6, fig:f6-06-search-strip (04-when-a-test-fails.md). The smallest case on its way through the program."""

import numpy as np

from _f6_06 import GLASS, cell, cross, glass, head, rim, say, tick, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
X = (0.86, 2.62, 4.42)
Y = 1.72


def chamber(c, x, y):
    s = 0.78
    c.polygon([(x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2)], fill=tint("water", 0.88), color="ink", width=1.1)
    for i in (1, 2, 3):
        v = -s / 2 + i * s / 4
        c.segment((x + v, y - s / 2), (x + v, y + s / 2), color="water", width=0.6)
        c.segment((x - s / 2, y + v), (x + s / 2, y + v), color="water", width=0.6)
    cell(c, x + 0.085, y + 0.09, 0.066, bud=True)


def tube(c, x, y):
    """A tube with a pointed end, a cap, and the pale mixture in it."""
    side = [(-0.17, 0.40), (-0.17, -0.10), (-0.05, -0.44), (0.05, -0.44), (0.17, -0.10), (0.17, 0.40)]
    out = np.array(side) + (x, y)
    c.polygon(out, fill="white", color="ink", width=1.1)
    fluid = np.array([(-0.155, 0.20), (-0.155, -0.10), (-0.04, -0.425), (0.04, -0.425), (0.155, -0.10), (0.155, 0.20)]) + (x, y)
    c.polygon(fluid, fill=tint("water", 0.80), color=None)
    c.segment(fluid[0], fluid[-1], color="water", width=0.8)
    c.rounded_rect(x - 0.21, y + 0.39, x + 0.21, y + 0.49, 0.02, fill=tint("ink", 0.72), color="ink", width=0.9)
    for u, v in ((-0.07, 0.09), (0.08, -0.06), (-0.03, -0.20)):
        cell(c, x + u, y + v, 0.030, k=0.7)


def flask(c, x, y):
    out = sh.spline([(-0.10, 0.44), (-0.10, 0.14), (-0.36, -0.32), (-0.31, -0.42), (0.31, -0.42), (0.36, -0.32), (0.10, 0.14), (0.10, 0.44)], 1)
    c.polygon(out + (x, y), fill="white", color="ink", width=1.1)
    fluid = np.array([(-0.215, -0.09), (-0.34, -0.32), (-0.30, -0.405), (0.30, -0.405), (0.34, -0.32), (0.215, -0.09)])
    c.polygon(fluid + (x, y), fill=tint("wall", 0.72), color=None)
    c.segment((x - 0.225, y - 0.09), (x + 0.225, y - 0.09), color="wall", width=0.8)
    c.rounded_rect(x - 0.13, y + 0.42, x + 0.13, y + 0.47, 0.02, fill="white", color="ink", width=1.0)


def bracket(c, a, b, y, color="ink"):
    c.path([(a, y + 0.09), (a, y), (b, y), (b, y + 0.09)], color=color, width=1.2)


@figure("f6-06-search-strip", size=(W, H), aspect="equal",
        alt="Three steps of a search from left to right, joined by arrows. One, the chamber: a grid with one yeast cell, and 1 cell on a square, with a tick. Two, the mixture: a tube with few cells and 10,000 cells in 1 mL, with a "
            "tick, and a magnifying glass that looks at this place first. Three, the culture: a flask, with 0 cells in 1 mL, where 10,000 are wanted, with a cross. A bracket under the first two says cleared, and one under the third says the fault is here.")
def search_strip(c):
    c.view(0, W, 0, H)
    for x, name in zip(X, ("the chamber", "the mixture", "the culture"), strict=True):
        say(c, x, H - 0.14, name)
    chamber(c, X[0], Y)
    glass(c, X[1], Y, 0.60, -42, fill=GLASS)
    tube(c, X[1], Y)
    rim(c, X[1], Y, 0.60)
    flask(c, X[2], Y)
    c.arrow((X[0] + 0.50, Y), (X[1] - 0.70, Y), width=1.4)
    c.arrow((X[1] + 0.70, Y), (X[2] - 0.48, Y), width=1.4)
    y = 0.80
    say(c, X[0] - 0.06, y, "1 cell")
    tick(c, X[0] + 0.35, y)
    say(c, X[1] - 0.10, y, "10,000 cells")
    tick(c, X[1] + 0.42, y)
    say(c, X[2] - 0.08, y, "0 cells", color="accent")
    cross(c, X[2] + 0.31, y)
    bracket(c, 0.30, 3.12, 0.44)
    bracket(c, 3.72, 5.10, 0.44, "accent")
    head(c, 1.71, 0.22, "cleared")
    head(c, X[2], 0.22, "the fault is here", color="accent")
