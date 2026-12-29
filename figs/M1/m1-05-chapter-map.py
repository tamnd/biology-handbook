"""M1, Chapter 5, fig:m1-05-chapter-map (index.md). Six sections in four groups, with a small picture for each."""

import numpy as np

from _m1_05 import GREY, PALE, SHADE, ball, capsule, head, inch, say, w
from bhb.figlib import figure
from bhb.figlib.tikz import MAIN

W, H = w(1), 2.62
BH = 1.08
COLS = [(0.02 + 1.35 * k, 1.20 + 1.35 * k) for k in range(4)]


def rope(c, x, y):
    p = np.array([(-0.42, -0.16), (-0.30, 0.10), (-0.12, 0.16), (-0.10, -0.08), (0.06, -0.16), (0.14, 0.04), (-0.02, 0.10), (0.02, 0.20), (0.24, 0.16), (0.28, -0.08),
                  (0.42, -0.14)]) + (x, y)
    c.spline(p, color="ink", width=5.6, cap="round")
    c.spline(p, color=SHADE, width=4.0, cap="round")


def rods(c, x, y):
    capsule(c, (x - 0.34, y - 0.09), (x + 0.34, y - 0.09), 0.17, PALE)
    capsule(c, (x - 0.22, y - 0.04), (x + 0.24, y + 0.16), 0.17, SHADE)


def beads(c, x, y):
    c.path([(x - 0.52, y), (x + 0.52, y)], color="ink", width=1.4)
    for k in range(4):
        ball(c, x - 0.33 + 0.22 * k, y, 0.085)


def square(c, x, y):
    for a, b, f in ((-1, 1, SHADE), (1, 1, GREY), (-1, -1, GREY), (1, -1, SHADE)):
        ball(c, x + 0.125 * a, y + 0.125 * b, 0.125, fill=f)


def ring(c, x, y):
    for k in range(12):
        a = np.radians(30 * k)
        ball(c, x + 0.20 * np.cos(a), y + 0.20 * np.sin(a), 0.058)


def mouth(c, x, y):
    t = np.radians(np.linspace(35, 325, 60))
    p = [(x + 0.24 * np.cos(a), y + 0.24 * np.sin(a)) for a in t] + [(x - 0.02, y)]
    c.polygon(p, fill=SHADE, color="ink", width=0.8)
    for k in range(3):
        c.circle((x + 0.16 + 0.10 * k, y), 0.045, fill="white", color="ink", width=0.8, layer=MAIN)


@figure("m1-05-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in four groups. One chain: 1 the first fold, 2 neighbours. Beads on a chain: 3 domains. Several chains: 4 four chains, 5 "
            "many copies. Moving: 6 a lid. Each box holds a small picture: a folded rope, two touching rods, a row of balls, four balls in a square, a hollow "
            "ring, and an open mouth. Arrows lead from group to group.")
def chapter_map(c):
    inch(c, W, H)
    groups = [("One chain", [("1  the first fold", rope), ("2  neighbours", rods)]), ("Beads on a chain", [("3  domains", beads)]),
              ("Several chains", [("4  four chains", square), ("5  many copies", ring)]), ("Moving", [("6  a lid", mouth)])]
    mid = (H - 0.26) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.58 - 1.16 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.14)
            say(c, (x0 + x1) / 2, y - 0.37, words)
    for a, b in zip(COLS[:-1], COLS[1:], strict=True):
        c.arrow((a[1] + 0.01, mid), (b[0] - 0.01, mid), color="ink", width=1.6)
