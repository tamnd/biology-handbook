"""B1, Chapter 1, fig:b1-01-mesosome (section 5). Two ways to prepare the same kind of cell for a picture with electrons, after ebersold1981."""

import math

import numpy as np

from _b1_01 import FAINT, GREY, rod, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.35
L, D = 3.1, 1.15


def cell(c, pocket=False, wall=True, inner="white"):
    c.polygon(rod(0, 0, L, D), fill=GREY, color="ink", width=0.9)                    # the wall
    c.polygon(rod(0, 0, L - 0.18, D - 0.18), fill=inner, color="ink", width=1.4)     # the membrane
    if pocket:
        y = D / 2 - 0.09
        for r, wd in ((0.245, 1.4), (0.165, 0.9), (0.085, 0.9)):
            c.polygon(oval_(0.0, y - 0.34, r), fill="white", color="ink", width=wd)
        c.polygon([(-0.055, y + 0.02), (-0.055, y - 0.12), (0.055, y - 0.12), (0.055, y + 0.02)], fill="white", color=None)
        for m in (1, -1):
            c.spline([(m * 0.20, y), (m * 0.075, y - 0.03), (m * 0.055, y - 0.11)], color="ink", width=1.4)


def oval_(x, y, r):
    return sh.blob(r * 1.15, r, rough=0, n=40) + np.array([x, y])


def drops(c, y=0.98):
    for k in range(7):
        x = -1.5 + 0.5 * k
        c.polygon(sh.blob(0.055, 0.075, rough=0, n=20) + np.array([x, y + 0.05 * (-1) ** k]), fill="accent", color=None)
        c.arrow((x, y - 0.12), (x, y - 0.32), color="accent", width=0.9)


def flake(c, x, y, r=0.17):
    for g in (0, 60, 120):
        d = np.array([math.cos(math.radians(g)), math.sin(math.radians(g))]) * r
        c.path([np.array([x, y]) - d, np.array([x, y]) + d], color="accent", width=1.1)
        for m in (1, -1):
            p = np.array([x, y]) + m * 0.6 * d
            for h in (45, -45):
                e = np.array([math.cos(math.radians(g + h)), math.sin(math.radians(g + h))]) * 0.35 * r * m
                c.path([p, p + e], color="accent", width=0.8)


@figure("b1-01-mesosome", size=(W, H), aspect="equal", panels=6, cols=3,
        alt="Six panels in two rows. Upper row: a living rod-shaped cell with a wall and a smooth membrane; red drops of a chemical soak in, and a small "
            "pocket forms in the membrane; the picture shows a round pocket with rings inside the cell. Lower row: the same living cell; red ice crystals stand for freezing "
            "in a flash, and the membrane stays smooth; the picture shows a cell without a pocket.")
def mesosome(*panels):
    names = ("living cell", "chemicals soak in", "picture: a pocket", "living cell", "frozen in a flash", "picture: no pocket")
    for c, words in zip(panels, names, strict=True):
        c.view(-1.85, 1.85, -0.95, 1.25)
        c.caption = words
    a, b, p, d, f, q = panels
    for c in (a, d):
        cell(c, inner=FAINT)
    cell(b, inner=FAINT)
    y = D / 2 - 0.09
    b.polygon(sh.spline([(-0.30, y + 0.0), (-0.14, y - 0.05), (-0.12, y - 0.20), (0.0, y - 0.30), (0.12, y - 0.20), (0.14, y - 0.05), (0.30, y + 0.0)], 8), fill="white", color=None)
    b.spline([(-0.30, y), (-0.14, y - 0.05), (-0.12, y - 0.20), (0.0, y - 0.30), (0.12, y - 0.20), (0.14, y - 0.05), (0.30, y)], color="ink", width=1.4)
    drops(b)
    cell(f, inner=FAINT)
    for x in (-1.2, -0.4, 0.4, 1.2):
        flake(f, x, 0.92)
    for c, pocket in ((p, True), (q, False)):
        c.path([(-1.8, -0.80), (1.8, -0.80), (1.8, 0.85), (-1.8, 0.85)], closed=True, color="ink", width=0.9)
        cell(c, pocket, inner=FAINT)
