"""B1, Chapter 11, fig:b1-11-two-uses (05-makers-of-spores-and-sour-milk.md). The first steps of an endospore and of the two daughters of Epulopiscium."""

import numpy as np

from _b1_11 import GREY, PALE, SHADE, curl, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.46
X = [0.66 + 1.32 * k for k in range(4)]


def cell(c, x, y, long, wide, fill=GREY, width=1.0):
    c.polygon(sh.capsule(long, wide, 60) + np.array([x, y]), fill=fill, color="ink", width=width)


def cigar(x, y, long, wide):
    s = np.linspace(-0.5, 0.5, 40)
    return np.vstack([np.stack([x + long * s, y + wide / 2 * (1 - (2 * abs(s)) ** 3) ** 0.6], axis=1),
                      np.stack([x + long * s[::-1], y - wide / 2 * (1 - (2 * abs(s[::-1])) ** 3) ** 0.6], axis=1)])


@figure("b1-11-two-uses", size=(W, H), aspect="equal",
        alt="Two rows of four stages. Upper row, Bacillus: a rod with a wall near one end, the small part swallowed by the large one, the small part round with several coats, a free spore beside an empty broken cell. "
            "Lower row, Epulopiscium: a long cigar-shaped cell with a wall near each end, two small cells inside, two large cells that fill the mother cell, two free cells beside the torn mother cell. The first two stages of both rows stand in one frame marked same beginning.")
def two_uses(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.02, 0.06, 2.60, 2.20, 0.08, fill=tint("accent", 0.90), color="accent", width=0.9)
    say(c, 1.31, 2.33, "same beginning", color="accent")
    yu, yl = 1.58, 0.47
    say(c, 0.12, 2.03, r"\textit{Bacillus}", pos="right")
    say(c, 0.12, 1.07, r"\textit{Epulopiscium}", pos="right")
    say(c, (X[2] + X[3]) / 2, 2.03, "a spore that waits")
    say(c, (X[2] + X[3]) / 2, 1.07, "two daughters that grow")
    L, D = 0.98, 0.42
    # upper row
    x = X[0]
    cell(c, x, yu, L, D)
    c.segment((x + 0.24, yu - 0.21), (x + 0.24, yu + 0.21), color="ink", width=1.4)
    curl(c, x - 0.12, yu, 0.24, 0.13, 1, width=0.7)
    curl(c, x + 0.35, yu, 0.075, 0.10, 2, 5, width=0.7)
    x = X[1]
    cell(c, x, yu, L, D)
    curl(c, x - 0.18, yu, 0.21, 0.13, 1, width=0.7)
    c.polygon(oval(x + 0.27, yu, 0.15, 0.13), fill="white", color="ink", width=1.4)
    curl(c, x + 0.27, yu, 0.09, 0.075, 2, 5, width=0.7)
    x = X[2]
    cell(c, x, yu, L, D)
    curl(c, x - 0.20, yu, 0.18, 0.12, 1, width=0.7)
    for r, f, wd in ((0.175, SHADE, 1.2), (0.135, "white", 1.2), (0.10, "white", 0.8)):
        c.polygon(oval(x + 0.24, yu, r * 1.1, r), fill=f, color="ink", width=wd)
    curl(c, x + 0.24, yu, 0.065, 0.055, 2, 5, width=0.7)
    x = X[3]
    a = np.array([(-0.42, 0.10), (-0.44, -0.06), (-0.36, -0.20), (-0.10, -0.22), (0.05, -0.18), (-0.02, -0.12), (0.06, -0.06), (-0.02, 0.0), (0.05, 0.07), (-0.03, 0.12), (0.03, 0.20), (-0.14, 0.21), (-0.34, 0.20)]) + (x, yu)
    c.polygon(a, fill="white", color="ink", width=0.9, )
    for r, f, wd in ((0.175, SHADE, 1.2), (0.135, "white", 1.2), (0.10, "white", 0.8)):
        c.polygon(oval(x + 0.32, yu, r * 1.1, r), fill=f, color="ink", width=wd)
    curl(c, x + 0.32, yu, 0.065, 0.055, 2, 5, width=0.7)
    # lower row
    L, D = 1.14, 0.50
    x = X[0]
    c.polygon(cigar(x, yl, L, D), fill=GREY, color="ink", width=1.0)
    for s in (-1, 1):
        c.segment((x + s * 0.40, yl - 0.175), (x + s * 0.40, yl + 0.175), color="ink", width=1.4)
        curl(c, x + s * 0.465, yl, 0.045, 0.07, 3, 5, width=0.7)
    curl(c, x, yl, 0.32, 0.17, 4, 9, width=0.7)
    x = X[1]
    c.polygon(cigar(x, yl, L, D), fill=GREY, color="ink", width=1.0)
    curl(c, x, yl, 0.18, 0.17, 4, 9, width=0.7)
    for s in (-1, 1):
        c.polygon(oval(x + s * 0.345, yl, 0.13, 0.095), fill="white", color="ink", width=1.4)
        curl(c, x + s * 0.345, yl, 0.08, 0.055, 2, 5, width=0.7)
    x = X[2]
    c.polygon(cigar(x, yl, L, D + 0.05), fill=GREY, color="ink", width=1.0)
    for y in (yl + 0.105, yl - 0.105):
        c.polygon(cigar(x, y, 0.86, 0.185), fill="white", color="ink", width=1.2)
        curl(c, x, y, 0.30, 0.055, 6, 9, width=0.7)
    x = X[3]
    c.polygon(cigar(x + 0.10, yl + 0.30, 0.90, 0.19), fill="white", color="ink", width=1.2)
    curl(c, x + 0.10, yl + 0.30, 0.31, 0.055, 6, 9, width=0.7)
    c.polygon(cigar(x + 0.14, yl - 0.24, 0.90, 0.19), fill="white", color="ink", width=1.2)
    curl(c, x + 0.14, yl - 0.24, 0.31, 0.055, 6, 9, width=0.7)
    a = np.array([(-0.54, 0.02), (-0.42, 0.12), (-0.20, 0.14), (0.0, 0.10), (0.10, 0.13), (0.16, 0.06), (0.06, 0.03), (0.14, -0.02), (0.04, -0.06), (0.12, -0.09), (-0.10, -0.10), (-0.36, -0.10)]) + (x + 0.02, yl + 0.03)
    c.polygon(a, fill=PALE, color="ink", width=0.9)
