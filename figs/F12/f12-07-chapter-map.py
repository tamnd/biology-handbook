"""F12, Chapter 7, fig:f12-07-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _f12_07 import RED, bee, flower, glass, head, hoverfly, larva, line, moth, pail, put, say, w, wasp
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.86, 3.43), (3.67, W - 0.02)]


def guests(c, x, y):
    hoverfly(c, put(x - 0.34, y + 0.02, 0.46), 0.7, mark=False)
    moth(c, put(x + 0.34, y, 0.46), 0.7, mark=False)


def at_glass(c, x, y):
    glass(c, x + 0.34, y - 0.22, 0.28, 0.40)
    wasp(c, put(x - 0.24, y - 0.01, 0.60), 0.8, mark=False)


def at_flower(c, x, y):
    line(c, (x + 0.40, y + 0.06), (x + 0.38, y - 0.10), (x + 0.42, y - 0.24), width=1.2)
    flower(c, x + 0.40, y + 0.08, 0.16)
    bee(c, put(x - 0.20, y, 0.60), 0.8, mark=True)


def in_bucket(c, x, y):
    s = pail(c, x, y - 0.23, 0.62, 0.50, water=0.82, cut=True, k=0.8)
    for dx in (-0.21, -0.06, 0.09):
        larva(c, x + dx, s, 0.38, 1, k=0.7)


def tipped(c, x, y):
    """A bucket upside down and a brush."""
    c.polygon([(x - 0.48, y - 0.22), (x - 0.40, y + 0.20), (x - 0.04, y + 0.20), (x + 0.04, y - 0.22)], fill="white", color="ink", width=1.0)
    c.path([(x - 0.50, y - 0.22), (x + 0.06, y - 0.22)], color="ink", width=2.0)
    q = put(x + 0.40, y + 0.02, 1.0, 40)
    for u in np.linspace(-0.27, -0.03, 9):
        c.path(q([(u, -0.03), (u, -0.14)]), color="ink", width=0.8)
    c.polygon(q([(-0.29, -0.04), (-0.01, -0.04), (-0.01, 0.02), (0.27, 0.02), (0.27, 0.07), (-0.29, 0.07)]), fill=RED, color="ink", width=1.0)


def scales(c, x, y):
    """A balance with a wasp on each side."""
    c.path([(x, y - 0.20), (x, y + 0.20)], color="ink", width=1.6)
    c.path([(x - 0.16, y - 0.21), (x + 0.16, y - 0.21)], color="ink", width=2.0)
    c.path([(x - 0.44, y + 0.17), (x + 0.44, y + 0.17)], color="ink", width=1.6)
    for m in (-1, 1):
        q = x + m * 0.44
        for d in (-0.18, 0.18):
            c.path([(q, y + 0.17), (q + d, y - 0.13)], color="muted", width=0.6)
        c.path([(q - 0.22, y - 0.13), (q + 0.22, y - 0.13)], color="ink", width=1.6)
        wasp(c, put(q + 0.02, y - 0.01, 0.32, 0, m > 0), 0.55, mark=False)


@figure("f12-07-chapter-map", size=(W, H), aspect="equal",
        alt="Six numbered boxes in three groups joined by arrows. Look: 1 one day at a window. Follow them home: 2 the wasp, 3 the bee, 4 the mosquito. "
            "Act and judge: 5 fewer mosquitoes, 6 friend or enemy.")
def chapter_map(c):
    c.view(0, W, 0, H)
    mid = 1.41
    groups = [("Look", [("1 one day", guests)]), ("Follow them home", [("2 the wasp", at_glass), ("3 the bee", at_flower), ("4 the mosquito", in_bucket)]),
              ("Act and judge", [("5 fewer mosquitoes", tipped), ("6 friend or enemy", scales)])]
    for (x0, x1), (name, boxes) in zip(COLS, groups):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.30, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
