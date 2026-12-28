"""A1, Chapter 13, fig:a1-13-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _a1_13 import BONE, bag, baglet, cord, fishlet, head, lancelet, larva, rod, say, slip, small_bend, w
from bhb.figlib import figure

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]


def four(c, x, y):
    larva(c, x, y, 1.40, slits=False)


def bend(c, x, y):
    small_bend(c, x, y - 0.02, 1.15, 1.2, 0.27)


def lance(c, x, y):
    lancelet(c, x, y, 1.40, feelers=False, slits=6)


def change(c, x, y):
    larva(c, x - 0.35, y, 0.72, slits=False)
    c.arrow((x + 0.08, y), (x + 0.30, y), color="ink", width=1.4)
    bag(c, x + 0.50, y - 0.22, 0.46, inside=False)


def same(c, x, y):
    for u in (-0.40, 0.40):
        rod(c, [(x + u - 0.28, y), (x + u, y), (x + u + 0.28, y)], 0.13, step=0.07)
    c.text((x, y), "?")


def nearer(c, x, y):
    n, r = (x - 0.08, y + 0.095), (x - 0.34, y - 0.02)
    for a, b in ((n, (x + 0.12, y + 0.19)), (n, (x + 0.12, y)), (r, n), (r, (x + 0.12, y - 0.19))):
        c.path([a, (a[0], b[1]), b], color="ink", width=1.2)
    c.segment((r[0] - 0.12, r[1]), r, color="ink", width=1.2)
    fishlet(c, x + 0.30, y + 0.19, 0.24)
    baglet(c, x + 0.27, y, 0.20)
    slip(c, x + 0.30, y - 0.19, 0.26)


def verts(c, x, y):
    cord(c, [(x - 0.52, y + 0.10), (x, y + 0.10), (x + 0.52, y + 0.10)], 0.07)
    for u in np.arange(-0.42, 0.5, 0.21):
        c.polygon([(x + u - 0.075, y - 0.17), (x + u + 0.075, y - 0.17), (x + u + 0.075, y + 0.04), (x + u - 0.075, y + 0.04)], fill=BONE, color="ink", width=0.8)
        c.polygon([(x + u - 0.05, y + 0.15), (x + u + 0.05, y + 0.15), (x + u + 0.09, y + 0.25), (x + u + 0.03, y + 0.25)], fill=BONE, color="ink", width=0.8)


@figure("a1-13-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The rod: 1 four shared parts, 2 a rod that bends. The sea: 3 the lancelet, 4 tadpole to "
            "bag. The relatives: 5 the same rod?, 6 who is nearer, 7 vertebrates. Arrows lead from the first group to the second and from the second to "
            "the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The rod", [("1  four shared parts", four), ("2  a rod that bends", bend)]),
              ("The sea", [("3  the lancelet", lance), ("4  tadpole to bag", change)]),
              ("The relatives", [("5  the same rod?", same), ("6  who is nearer", nearer), ("7  vertebrates", verts)])]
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
