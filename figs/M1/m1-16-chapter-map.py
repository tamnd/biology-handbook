"""M1, Chapter 16, fig:m1-16-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _m1_16 import GREY, PALE, SHADE, ball, gene, head, inch, say, w
from bhb.figlib import figure
from bhb.figlib.tikz import MAIN

W, H = w(1), 2.62
BH, BW = 1.08, 1.20


def letters(c, x, y):
    for k, (a, b) in enumerate(zip("WGKVG", "WGKVN", strict=True)):
        u = x - 0.40 + 0.20 * k
        if a == b:
            gene(c, u - 0.09, y, 0.18, SHADE, high=0.44, color=None)
        say(c, u, y + 0.11, a)
        say(c, u, y - 0.11, b)


def copy(c, x, y):
    c.path([(x - 0.48, y), (x - 0.12, y)], color="ink", width=1.2)
    gene(c, x - 0.40, y, 0.20, SHADE)
    c.arrow((x - 0.10, y), (x + 0.06, y), color="ink", width=1.0)
    c.path([(x + 0.08, y), (x + 0.54, y)], color="ink", width=1.2)
    for k, f in enumerate((SHADE, SHADE)):
        gene(c, x + 0.11 + 0.23 * k, y, 0.18, f)


def row(c, x, y):
    c.path([(x - 0.52, y), (x + 0.52, y)], color="ink", width=1.2)
    for u, f in ((-0.46, SHADE), (-0.16, GREY), (0.06, GREY), (0.30, SHADE)):
        gene(c, x + u, y, 0.15, f)


def small_tree(c, x, y):
    for pts in ([(-0.40, 0.0), (-0.26, 0.0)], [(-0.26, -0.12), (-0.26, 0.12)], [(-0.26, 0.12), (0.02, 0.12)], [(-0.26, -0.12), (0.10, -0.12)],
                [(0.02, 0.06), (0.02, 0.19)], [(0.10, -0.19), (0.10, -0.06)], [(0.02, 0.19), (0.36, 0.19)], [(0.02, 0.06), (0.36, 0.06)],
                [(0.10, -0.06), (0.36, -0.06)], [(0.10, -0.19), (0.36, -0.19)]):
        c.path(np.array(pts) + (x, y), color="ink", width=1.4)


def rope(c, x, y, k=1.0):
    p = np.array([(-0.42, -0.16), (-0.30, 0.10), (-0.12, 0.16), (-0.10, -0.08), (0.06, -0.16), (0.14, 0.04), (-0.02, 0.10), (0.02, 0.20), (0.24, 0.16), (0.28, -0.08),
                  (0.42, -0.14)]) * k + (x, y)
    c.spline(p, color="ink", width=5.6, cap="round")
    c.spline(p, color=SHADE, width=4.0, cap="round")


def dots(c, x, y):
    for a, b in ((-0.10, -0.06), (0.10, -0.06), (0.0, 0.09)):
        c.circle((x + a, y + b), 0.042, fill="ink", color=None, layer=MAIN)


def frames(c, x, y):
    ball(c, x - 0.29, y, 0.23, fill=PALE)
    gene(c, x + 0.07, y, 0.44, SHADE, high=0.44)
    dots(c, x - 0.29, y)
    dots(c, x + 0.29, y)


def question(c, x, y):
    rope(c, x - 0.10, y, 0.88)
    head(c, x + 0.45, y + 0.06, "?")


@figure("m1-16-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. One family: 1 side by side, 2 a copy, 3 the family, 4 a tree. What stays: 5 the fold. One origin or two: "
            "6 one triad twice, 7 what a fold tells. Each box holds a small picture: two rows of letters, one gene becoming two, a row of genes, a small tree, a "
            "folded ribbon, three dots in two different frames, and a fold with a question mark. Arrows lead from group to group.")
def chapter_map(c):
    inch(c, W, H)
    mid = (H - 0.26) / 2
    x = [0.02, 0.02 + BW + 0.07, 2.72, W - 0.02 - BW]
    boxes = [(0, 1, "1  side by side", letters), (1, 1, "2  a copy", copy), (0, -1, "3  the family", row), (1, -1, "4  a tree", small_tree), (2, 0, "5  the fold", rope),
             (3, 1, "6  one triad twice", frames), (3, -1, "7  what a fold tells", question)]
    for col, way, words, icon in boxes:
        x0, y = x[col], mid + 0.58 * way
        c.rounded_rect(x0, y - BH / 2, x0 + BW, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
        icon(c, x0 + BW / 2, y + 0.14)
        say(c, x0 + BW / 2, y - 0.37, words)
    for a, b, name in ((x[0], x[1] + BW, "One family"), (x[2], x[2] + BW, "What stays"), (x[3], x[3] + BW, "One origin or two")):
        head(c, (a + b) / 2, H - 0.12, name)
    for a, b in ((x[1] + BW, x[2]), (x[2] + BW, x[3])):
        c.arrow((a + 0.01, mid), (b - 0.01, mid), color="ink", width=1.6)
