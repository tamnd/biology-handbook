"""P1, Chapter 9, fig:p1-09-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _p1_09 import GREEN, GREY, SICK, WATER, barrel, bean, halves, head, jar, oval, roots, sack, say, two_basins, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
BH = 0.97
STEP = 1.05
COLS = [(0.02, 1.68), (1.90, 3.44), (3.66, W - 0.02)]


def ash(c, x, y):
    c.polygon(sh.spline([(x - 0.42, y - 0.02), (x - 0.28, y - 0.20), (x + 0.28, y - 0.20), (x + 0.42, y - 0.02)], 6), fill="white", color="ink", width=0.9)
    c.polygon(sh.spline([(x - 0.33, y - 0.02), (x - 0.12, y + 0.06), (x + 0.05, y + 0.03), (x + 0.20, y + 0.05), (x + 0.33, y - 0.02)], 6), fill=GREY, color=GREY, width=0.4)
    c.path([(x - 0.42, y - 0.02), (x + 0.42, y - 0.02)], color="ink", width=0.9)
    for d in (-0.16, 0.04, 0.22):
        c.spline([(x + d, y + 0.11), (x + d + 0.05, y + 0.18), (x + d - 0.02, y + 0.25), (x + d + 0.04, y + 0.33)], color="muted", width=0.9)


def feet(c, x, y):
    jar(c, x, y - 0.27, 0.30, 0.34, wool=False)
    roots(c, x, y + 0.05, 0.25, 0.22, n=4, width=0.7)
    bean(c, x, y + 0.05, 0.17, [], first=(GREEN, 0.16), first_at=0.5)


def squares(c, x, y):
    for k, t in enumerate(("N", "P", "K", "Fe")):
        u = x - 0.60 + 0.30 * k
        c.rounded_rect(u, y - 0.10, u + 0.27, y + 0.17, 0.03, fill=tint("plastid", 0.80), color="plastid", width=0.8)
        say(c, u + 0.135, y + 0.03, t)


def lake(c, x, y):
    p = two_basins(x, y + 0.03, 0.58)
    a, b = halves(p, x)
    c.polygon(a, fill=WATER, color=None)
    c.polygon(b, fill=GREEN, color=None)
    c.polygon(p, color="ink", width=0.8)
    c.path([(x, y - 0.12), (x, y + 0.18)], color="ink", width=1.6, dash="dashed")


def two(c, x, y):
    for d, s, f in ((-0.24, 0.10, SICK), (0.24, 0.19, GREEN)):
        jar(c, x + d, y - 0.27, 0.28, 0.30, wool=False)
        bean(c, x + d, y + 0.02, s, [], first=(f, 0.13 + 0.12 * s), first_at=0.55)


@figure("p1-09-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. What it needs: 1 left in the ash, 2 feet in water, 3 the list. The field: 4 three numbers, 5 the short one. "
            "The water: 6 a green lake, 7 your two jars. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("What it needs", [("1  left in the ash", ash), ("2  feet in water", feet), ("3  the list", squares)]),
              ("The field", [("4  three numbers", lambda c, x, y: sack(c, x, y - 0.24, 0.42, 0.56, words=None)),
                             ("5  the short one", lambda c, x, y: barrel(c, x, y - 0.22, 0.56, [1.0, 0.9, 0.5, 0.95], 0.52))]),
              ("The water", [("6  a green lake", lake), ("7  your two jars", two)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * STEP / 2 - STEP * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.10)
            say(c, (x0 + x1) / 2, y - 0.35, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
