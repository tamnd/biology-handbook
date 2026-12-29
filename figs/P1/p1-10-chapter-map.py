"""P1, Chapter 10, fig:p1-10-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _p1_10 import LEAF, ONE, PALE, PETAL, YOUNG, bat, cross, curve, grain, head, line, loop, oval, put, say, sperm, tip_of, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.86, 3.46), (3.70, W - 0.02)]


def flower(c, x, y):
    q = put(x, y)
    c.path(q([(0, -0.24), (0, -0.10)]), color="plastid", width=2.6)
    for m in (1, -1):
        c.polygon(q(loop([(0.0, -0.12), (0.22 * m, -0.04), (0.50 * m, 0.16), (0.40 * m, 0.24), (0.16 * m, 0.14)])), fill=PETAL, color="ink", width=0.8)
        line(c, *q([(0.05 * m, -0.06), (0.12 * m, 0.10), (0.15 * m, 0.22)]), width=0.8)
        c.polygon(oval(x + 0.155 * m, y + 0.245, 0.035, 0.055), fill="series2", color="ink", width=0.5)
    c.polygon(q(loop([(-0.07, -0.10), (-0.07, 0.02), (-0.02, 0.08), (-0.02, 0.20), (0.02, 0.20), (0.02, 0.08), (0.07, 0.02), (0.07, -0.10)])), fill=LEAF, color="ink", width=0.8)
    c.polygon(oval(x, y + 0.22, 0.05, 0.03), fill=LEAF, color="ink", width=0.7)


def wind(c, x, y):
    for u, v in ((-0.42, 0.14), (-0.30, -0.02), (-0.46, -0.16)):
        line(c, (x + u - 0.16, y + v), (x + u, y + v + 0.03), (x + u + 0.18, y + v), color="muted", width=1.1)
    for u, v in ((-0.08, 0.17), (0.06, 0.04), (-0.12, -0.12), (0.16, -0.16), (0.24, 0.13)):
        grain(c, x + u, y + v, 0.045)
    for k in range(9):
        t = k / 8
        p = np.array([x + 0.46, y - 0.24 + 0.46 * t])
        for m in (1, -1):
            c.path([p, p + (0.13 * m, 0.07)], color="plastid", width=0.8)
    c.path([(x + 0.46, y - 0.26), (x + 0.46, y + 0.26)], color="plastid", width=1.4)


def pistil(c, x, y, own):
    q = put(x, y)
    c.polygon(q([(-0.34, 0.12), (0.34, 0.12), (0.34, -0.12), (-0.34, -0.12)]), fill=YOUNG, color=None)
    for m in (1, -1):
        c.path(q([(-0.34, 0.12 * m), (0.34, 0.12 * m)]), color="ink", width=0.9)


def refused(c, x, y):
    pistil(c, x, y, True)
    c.polygon(oval(x - 0.36, y, 0.10, 0.20), fill=LEAF, color="ink", width=0.8)
    grain(c, x - 0.51, y, 0.065)
    tip_of([(x - 0.45, y), (x - 0.2, y + 0.01), (x + 0.04, y)], 0.06, ONE, c, width=0.6)
    cross(c, x + 0.13, y, 0.09, 2.0)


def tube(c, x, y):
    c.polygon(oval(x + 0.34, y, 0.24, 0.20), fill=tint("series4", 0.5), color="ink", width=0.8)
    c.polygon(oval(x + 0.34, y, 0.15, 0.12), fill=ONE, color="ink", width=0.7)
    c.polygon([(x + 0.08, y - 0.03), (x + 0.21, y - 0.03), (x + 0.21, y + 0.03), (x + 0.08, y + 0.03)], fill="white", color=None)
    grain(c, x - 0.55, y + 0.10, 0.075)
    p = tip_of([(x - 0.48, y + 0.08), (x - 0.30, y - 0.10), (x - 0.10, y + 0.05), (x + 0.05, y)], 0.08, "white", c, width=0.8)
    sperm(c, *p[90], 20, 0.62)
    sperm(c, *p[104], 0, 0.62)


def fusions(c, x, y):
    for v, big in ((0.13, 0.085), (-0.13, 0.085)):
        c.polygon(oval(x - 0.42, y + v, 0.05), fill="series3", color="ink", width=0.6)
        c.arrow((x - 0.33, y + v), (x - 0.12, y + v), color="ink", width=1.0)
    c.polygon(oval(x + 0.04, y + 0.13, 0.085), fill=ONE, color="ink", width=0.8)
    for u in (0.0, 0.17):
        c.polygon(oval(x + 0.04 + u, y - 0.13, 0.085), fill=ONE, color="ink", width=0.8)
    c.label((x + 0.46, y + 0.13), "2n", pos="center")
    c.label((x + 0.46, y - 0.13), "3n", pos="center")


@figure("p1-10-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The flower: 1 inside a flower. The way: 2 by wind, 3 by animals. After landing: 4 refused, 5 the tube, 6 two "
            "fusions. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The flower", [("1  inside a flower", flower)]),
              ("The way", [("2  by wind", wind), ("3  by animals", lambda c, x, y: bat(c, x, y - 0.02, 1.05))]),
              ("After landing", [("4  refused", refused), ("5  the tube", tube), ("6  two fusions", fusions)])]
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
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
