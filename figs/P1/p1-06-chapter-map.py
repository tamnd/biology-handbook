"""P1, Chapter 6, fig:p1-06-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import math

import numpy as np

from _p1_06 import BAST, GREY, PALE, PHLOEM, SOFT, WOOD, XYLEM, child, hatch_ring, head, oval, say, strand, tree, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]


def green(c, x, y):
    c.polygon(oval(x, y, 0.27), fill=SOFT, color=tint("plastid", 0.4), width=1.5)
    c.polygon(oval(x, y, 0.12), fill="white", color="ink", width=0.6)
    for k in range(9):
        a = 90 + 40 * k
        strand(c, x + 0.195 * math.cos(math.radians(a)), y + 0.195 * math.sin(math.radians(a)), 0.10, a, dots=False)


def water(c, x, y):
    for u, r in ((-0.42, 0.09), (0.0, 0.12), (0.42, 0.09)):
        for s in (-1, 1):
            a, b = sorted((x + u + s * r, x + u + s * (r + 0.045)))
            c.polygon([(a, y - 0.25), (b, y - 0.25), (b, y + 0.25), (a, y + 0.25)], fill=XYLEM, color="ink", width=0.5)
        c.arrow((x + u, y - 0.22), (x + u, y + 0.24), color="water", width=1.0)


def sugar(c, x, y):
    for k in range(3):
        a = y - 0.25 + 0.17 * k
        c.rounded_rect(x - 0.16, a, x + 0.16, a + 0.16, 0.03, fill=PHLOEM, color="ink", width=0.7)
    c.arrow((x + 0.34, y + 0.24), (x + 0.34, y - 0.24), color="ink", width=2.4)


def thin_ring(c, x, y):
    c.polygon(oval(x, y, 0.27), fill=BAST, color="ink", width=0.8)
    c.polygon(oval(x, y, 0.215), fill="white", color="ink", width=0.5)
    c.polygon(oval(x, y, 0.165), fill=WOOD, color="ink", width=0.5)
    hatch_ring(c, x, y, 0.165, 0.215, n=30, width=0.6)


def diary(c, x, y):
    for r in (0.27, 0.225, 0.20, 0.15, 0.115, 0.06):
        c.polygon(oval(x, y, r), fill=WOOD, color="ink", width=0.8)


def bark(c, x, y):
    c.polygon([(x - 0.56, y - 0.23), (x + 0.56, y - 0.23), (x + 0.56, y + 0.24), (x - 0.56, y + 0.24)], fill=GREY, color="ink", width=0.7)
    c.polygon(oval(x, y, 0.30, 0.19), fill=PALE, color="ink", width=0.7)
    c.polygon(oval(x, y, 0.15, 0.10), fill=WOOD, color="ink", width=0.7)
    for u in (-0.48, -0.40, 0.40, 0.48):
        for v in (-0.14, 0.02):
            c.spline([(x + u, y + v), (x + u + 0.02, y + v + 0.06), (x + u - 0.01, y + v + 0.13)], color="ink", width=0.6)


def street(c, x, y):
    c.segment((x - 0.66, y - 0.25), (x + 0.66, y - 0.25), color="ink", width=0.9)
    for u, h in ((-0.46, 0.46), (0.0, 0.50), (0.46, 0.43)):
        tree(c, x + u, y - 0.25, h, 0.07, 0.15, base=0.42, seed=int(100 * h))
    child(c, x - 0.22, y - 0.25, 0.20)


@figure("p1-06-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The streams: 1 inside a green stem, 2 water goes up, 3 sugar moves. The thick stem: 4 the thin ring, 5 a diary in wood, 6 bark and wounds. The street: 7 measure your trees. "
            "Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The streams", [("1  inside a green stem", green), ("2  water goes up", water), ("3  sugar moves", sugar)]),
              ("The thick stem", [("4  the thin ring", thin_ring), ("5  a diary in wood", diary), ("6  bark and wounds", bark)]),
              ("The street", [("7  measure your trees", street)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.11)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
