"""B1, Chapter 7, fig:b1-07-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import math

import numpy as np

from _b1_07 import GREY, PALE, SHADE, WATER, cell, dish, head, say, tube, w
from bhb.figlib import figure

W, H = w(1), 2.62
BH = 1.06
COLS = [(0.02, 1.64), (1.84, 3.46), (3.66, W - 0.02)]


def grid(c, x, y):
    for k in range(5):
        u = -0.32 + 0.16 * k
        c.segment((x + u, y - 0.32), (x + u, y + 0.32), color="muted", width=0.7)
        c.segment((x - 0.32, y + u), (x + 0.32, y + u), color="muted", width=0.7)
    for px, py, a in ((-0.22, 0.2, 20), (0.08, 0.12, 80), (0.22, -0.1, -30), (-0.1, -0.2, 0), (-0.24, -0.04, 60)):
        cell(c, x + px, y + py, 0.15, 0.06, a, fill="accent", width=0.5)


def tenth(c, x, y):
    for k, f in enumerate((GREY, PALE, "white")):
        tube(c, x - 0.45 + 0.45 * k, y, 0.18, 0.62, fill=f)
    for k in range(2):
        c.arrow((x - 0.33 + 0.45 * k, y + 0.12), (x - 0.12 + 0.45 * k, y + 0.12), color="ink", width=1.1)


def luck(c, x, y):
    for px, n in ((-0.38, 5), (0.38, 9)):
        dish(c, x + px, y, 0.32)
        rng = np.random.default_rng(n)
        for k in range(n):
            a = 2.4 * k + rng.random()
            r = 0.06 + 0.17 * math.sqrt(k / n)
            c.circle((x + px + r * math.cos(a), y + r * math.sin(a)), 0.03, fill="accent", color=None)


def cloud(c, x, y):
    tube(c, x, y, 0.24, 0.66, fill=WATER)
    c.segment((x - 0.62, y - 0.04), (x - 0.13, y - 0.04), color="accent", width=2.6)
    c.arrow((x + 0.13, y - 0.04), (x + 0.62, y - 0.04), color="accent", width=1.0)
    for e in ((0.5, 0.26), (0.5, -0.30)):
        c.arrow((x + 0.13, y - 0.04), (x + e[0], y + e[1]), color="accent", width=0.8)


def missing(c, x, y):
    for px in (-0.45, 0.0, 0.45):
        for py in (-0.17, 0.17):
            on = (px, py) == (0.0, 0.17)
            cell(c, x + px, y + py, 0.32, 0.14, 0, fill="accent" if on else "white", color="ink" if on else "muted", width=1.0 if on else 0.8)


def sequence(c, x, y):
    for k, n in enumerate((4, 1)):
        yy = y + 0.16 - 0.34 * k
        cell(c, x, yy, 1.0, 0.24, 0, fill=SHADE)
        for m in range(n):
            u = x + (m - (n - 1) / 2) * 0.19
            c.segment((u, yy - 0.07), (u, yy + 0.07), color="ink", width=2.2)


@figure("b1-07-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three columns. One by one: 1 cells on a grid, 2 one tenth again. Chance and light: 3 the luck of a plate, "
            "4 cloudy tubes. The missing cells: 5 no colony, 6 by sequence. Arrows lead from the first column to the second and from the second to the "
            "third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("One by one", [("1  cells on a grid", grid), ("2  one tenth again", tenth)]),
              ("Chance and light", [("3  the luck of a plate", luck), ("4  cloudy tubes", cloud)]),
              ("The missing cells", [("5  no colony", missing), ("6  by sequence", sequence)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.58 - 1.16 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.40, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.02, mid), (b - 0.02, mid), color="ink", width=1.6)


