"""A2, Chapter 5, fig:a2-05-chapter-map (index.md). Six sections in three columns, with a small picture for each."""

import math

from _a2_05 import PALE, REST, SHADE, SKIN, WORK, Arm, cell, head, hexes, mug, sarcomere, say, w
from bhb.figlib import figure

W, H = w(1), 3.0
BH = 1.24
COLS = [(0.02, 1.54), (1.80, 3.32), (3.58, W - 0.02)]
ALT = ("A map with six numbered boxes in three columns of two. The arm: 1 a pair, 2 a lever. The muscle: 3 five zooms, 4 sliding. The order and the work: 5 a nerve, "
       "6 fuel and training. Arrows lead from the first column to the second and from the second to the third. Each box holds a small picture.")


def pair(c, x, y):
    a = Arm(c, (x - 0.18, y - 0.27), 0.0021, up=92, fore=35)
    a.skin([a.fist()], upper=275, wide=(118, 116, 120, 104, 80), width=0.8)
    a.triceps(36, REST, width=0.5, bow=6)
    a.biceps(56, WORK, ends=0.19, bow=16, width=0.5)
    a.cut(258, more=80)


def lever(c, x, y):
    c.polygon([(x - 0.55, y - 0.10), (x + 0.55, y - 0.10), (x + 0.55, y - 0.04), (x - 0.55, y - 0.04)], fill=SKIN, color="ink", width=0.8)
    c.polygon([(x - 0.50, y - 0.10), (x - 0.58, y - 0.26), (x - 0.42, y - 0.26)], fill=PALE, color="ink", width=0.8)
    c.arrow((x - 0.34, y - 0.04), (x - 0.34, y + 0.36), color="accent", width=2.4)
    mug(c, x + 0.40, y + 0.08, 0.20, 0.22, handle=1)
    c.arrow((x + 0.40, y - 0.11), (x + 0.40, y - 0.28), color="ink", width=1.4)


def zoom(c, x, y):
    c.circle((x - 0.34, y + 0.03), 0.24, fill=SHADE, color="ink", width=0.8)
    for p in hexes(2, 0.10):
        if math.hypot(*p) < 0.19:
            c.circle((x - 0.34 + p[0], y + 0.03 + p[1]), 0.043, fill="white", color="ink", width=0.5)
    c.arrow((x - 0.06, y + 0.03), (x + 0.10, y + 0.03), color="muted", width=1.2)
    c.rounded_rect(x + 0.15, y - 0.06, x + 0.60, y + 0.12, 0.03, fill=SHADE, color="ink", width=0.8)
    for k in range(6):
        c.segment((x + 0.21 + 0.066 * k, y - 0.06), (x + 0.21 + 0.066 * k, y + 0.12), color="accent", width=1.4)


def slide(c, x, y):
    sarcomere(c, x, y + 0.20, 0.40, 2.7, 0.22, rows=2, end=1.6)
    sarcomere(c, x, y - 0.14, 0.40, 2.05, 0.22, rows=2, end=1.6)


def nerve(c, x, y):
    c.spline([(x - 0.36, y + 0.04), (x - 0.10, y + 0.08), (x + 0.12, y + 0.02)], color="ink", width=1.4)
    for k, v in enumerate((0.24, 0.03, -0.18)):
        c.spline([(x + 0.12, y + 0.02), (x + 0.22, y + 0.02 + 0.6 * (v - 0.02)), (x + 0.36, y + v)], color="ink", width=0.8)
        c.rounded_rect(x + 0.34, y + v - 0.055, x + 0.64, y + v + 0.055, 0.03, fill=SHADE, color="ink", width=0.7)
    cell(c, x - 0.42, y + 0.04, 0.085, WORK)


def fuel(c, x, y):
    c.path([(x - 0.55, y + 0.34), (x - 0.55, y - 0.24), (x + 0.10, y - 0.24)], color="ink", width=0.9)
    c.spline([(x - 0.53, y - 0.20), (x - 0.35, y - 0.12), (x - 0.18, y + 0.10), (x + 0.08, y + 0.28)], color="accent", width=1.8)
    for k, v in enumerate((0.10, 0.17, 0.28)):
        c.polygon([(x + 0.22 + 0.13 * k, y - 0.24), (x + 0.32 + 0.13 * k, y - 0.24), (x + 0.32 + 0.13 * k, y - 0.24 + 1.9 * v), (x + 0.22 + 0.13 * k, y - 0.24 + 1.9 * v)], fill=SHADE, color="ink", width=0.8)


@figure("a2-05-chapter-map", size=(W, H), aspect="equal", alt=ALT)
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The arm", [("1  a pair", pair), ("2  a lever", lever)]), ("The muscle", [("3  five zooms", zoom), ("4  sliding", slide)]),
              ("The order and the work", [("5  a nerve", nerve), ("6  fuel and training", fuel)])]
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        m = (x0 + x1) / 2
        head(c, m, H - 0.14, name)
        for k, (words, icon) in enumerate(boxes):
            y = 2.04 - 1.36 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, m, y + 0.13)
            say(c, m, y - 0.47, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, 1.36), (b - 0.03, 1.36), color="ink", width=1.6)
