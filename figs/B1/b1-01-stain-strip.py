"""B1, Chapter 1, fig:b1-01-stain-strip (section 4). How a dye with a positive charge makes a cell dark. A drawing: the charges and the dye are far too large and too few."""

import math

import numpy as np

from _b1_01 import GREY, bar, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.1
L, D, G = 3.0, 1.3, 0.0


def dye(c, x, y, s=0.105):
    c.circle((x, y), s, fill="accent", color=None)
    for d in ((1, 0), (0, 1)):
        c.path([(x - 0.6 * s * d[0], y - 0.6 * s * d[1]), (x + 0.6 * s * d[0], y + 0.6 * s * d[1])], color="white", width=0.8)


def minus(c, x, y):
    c.path([(x - 0.07, y), (x + 0.07, y)], color="ink", width=1.1)


def around(n, off, start=0.0):
    """n places at equal steps on a line at the distance off from the outline."""
    p = sh.resample(rod(0, 0, L + 2 * off, D + 2 * off), n=n * 20, closed=True)
    k = (np.arange(n) * 20 + int(start * 20)) % (n * 20)
    return p[k]


FREE = [(-2.25, 1.05), (-1.35, 1.22), (-0.3, 1.12), (0.75, 1.25), (1.75, 1.10), (2.35, 0.55), (-2.35, 0.1), (2.3, -0.45), (-2.2, -0.85), (-1.2, -1.18), (-0.1, -1.10), (0.95, -1.22), (1.9, -1.1)]
INSIDE = [(-1.15, 0.15), (-0.8, -0.25), (-0.5, 0.25), (-0.15, -0.1), (0.15, 0.28), (0.45, -0.28), (0.75, 0.12), (1.1, -0.1), (-0.35, -0.38), (1.0, 0.32), (-0.9, 0.38), (0.15, -0.42)]


PANELS = 4           # one panel for each step of mech:b1-01-simple-stain


@figure("b1-01-stain-strip", size=(W, H), aspect="equal", panels=4, cols=2,
        alt="Four panels with the same rod-shaped cell. Panel a: a clear cell with minus signs on its outside and inside. Panel b: red discs with a plus sign, the dye, "
            "float in the water round the cell. Panel c: the discs sit on the outside of the cell and between the minus signs inside. Panel d: the water is free of "
            "dye again, and the whole cell is dark red on a white ground.")
def strip(*panels):
    names = ("a clear cell, dried on glass", "dye with a positive charge", "dye sticks to the cell", "the rest is washed away")
    for k, (c, words) in enumerate(zip(panels, names, strict=True)):
        c.view(-2.6, 2.6, -1.42, 1.42)
        fill = "white" if k < 3 else "accent"
        c.polygon(rod(0, 0, L, D), fill=fill, color="ink" if k < 3 else "accent", width=1.1)
        if k < 2:
            for p in [*around(22, 0.12), *INSIDE]:
                minus(c, *p)
        if k == 1:
            for p in FREE:
                dye(c, *p)
        if k == 2:
            for p in around(22, 0.12):
                dye(c, *p)
            for p in INSIDE:
                dye(c, *p)
        c.caption = words
    bar(panels[0], 1.45, -1.30, 1.0, "1~µm", gap=0.03)
