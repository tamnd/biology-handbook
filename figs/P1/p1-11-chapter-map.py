"""P1, Chapter 11, fig:p1-11-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _p1_11 import COAT, PALE, STEM, STORE, WATER, bean, blade, coconut, head, line, oval, parachute, samara, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.84, 3.44), (3.62, W - 0.02)]


def opened(c, x, y):
    bean(c, x - 0.26, y, 0.46, hilum=False, fill=STORE)
    bean(c, x + 0.26, y, 0.46, flip=True, hilum=False, fill=STORE)
    blade(c, (x - 0.44, y - 0.05), 60, 0.15, 0.08, veins=0, width=0.6)


def lunch(c, x, y):
    for k, (a, b) in enumerate(((0.10, 0.25), (0.48, 0.25), (0.30, 0.20))):
        v = y + 0.13 - 0.13 * k
        u = x - 0.55
        for f, n in ((WATER, a), (COAT, b * 1.6), (PALE, 1.1 - a - b * 1.6)):
            c.polygon([(u, v - 0.05), (u + n, v - 0.05), (u + n, v + 0.05), (u, v + 0.05)], fill=f, color="ink", width=0.6)
            u += n


def wakes(c, x, y):
    line(c, (x + 0.06, y - 0.04), (x + 0.24, y - 0.04), (x + 0.32, y - 0.18), width=4.6)
    line(c, (x + 0.06, y - 0.04), (x + 0.24, y - 0.04), (x + 0.315, y - 0.17), width=3.0, color=STEM)
    bean(c, x, y + 0.02, 0.46, hilum=False)
    for m in (0.12, -0.04):
        c.arrow((x - 0.62, y + m), (x - 0.27, y + m * 0.6), color="water", width=1.1)


def waits(c, x, y):
    c.polygon(oval(x, y, 0.36, 0.20), fill=COAT, color="ink", width=0.9)
    c.polygon(oval(x, y, 0.10, 0.035), fill="white", color="ink", width=0.7)
    c.arrow((x + 0.72, y + 0.14), (x + 0.40, y + 0.03), color="water", width=1.1)
    c.path([(x + 0.40, y - 0.12), (x + 0.40, y + 0.18)], color="ink", width=1.6)


def bottle(c, x, y):
    q = lambda v: sh.place(np.asarray(v, float), (x, y), 14, 0.86)
    c.polygon(q([(-0.60, -0.08), (-0.36, -0.08), (-0.24, -0.19), (0.50, -0.19), (0.50, 0.19), (-0.24, 0.19), (-0.36, 0.08), (-0.60, 0.08)]), fill=STORE, color="ink", width=1.0)
    for u, v in ((-0.14, 0.05), (0.0, -0.08), (0.08, 0.08), (0.2, -0.02), (0.32, 0.09), (0.36, -0.10), (-0.10, -0.09), (0.21, 0.12)):
        c.polygon(q(sh.blob(0.035, 0.025, rough=0, n=14) + [u, v]), fill=COAT, color="ink", width=0.5)


def travels(c, x, y):
    samara(c, x - 0.52, y - 0.04, 0.52, 10)
    parachute(c, x + 0.36, y + 0.02, 0.42, -8)


def sea(c, x, y):
    coconut(c, x, y + 0.03, 0.52, 8)
    c.polygon([(x - 0.66, y - 0.22), (x + 0.66, y - 0.22), (x + 0.66, y - 0.05), *[(x + 0.66 - 1.32 * k / 40, y - 0.05 + 0.02 * np.sin(k * 0.95)) for k in range(41)]], fill=WATER, color=None)
    c.spline([(x - 0.66 + 1.32 * k / 40, y - 0.05 + 0.02 * np.sin((40 - k) * 0.95)) for k in range(41)], color="water", width=1.0)


@figure("p1-11-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The seed: 1 open a bean, 2 a packed lunch, 3 water wakes it. The wait: 4 why a seed waits, 5 how long. "
            "The way: 6 fruits travel, 7 the coconut. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The seed", [("1  open a bean", opened), ("2  a packed lunch", lunch), ("3  water wakes it", wakes)]),
              ("The wait", [("4  why a seed waits", waits), ("5  how long", bottle)]),
              ("The way", [("6  fruits travel", travels), ("7  the coconut", sea)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.02, mid), (b - 0.02, mid), color="ink", width=1.6)
