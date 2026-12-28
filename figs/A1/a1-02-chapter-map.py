"""A1, Chapter 2, fig:a1-02-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _a1_02 import GREY, SHADE, beetle, earthworm, head, line, oval, roundworm, say, scaleworm_above, snail, starfish, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.88, 3.50), (3.76, W - 0.02)]


def mirrors(c, x, y):
    scaleworm_above(c, x - 0.02, y, 0.86, width=0.4)
    c.path([(x - 0.56, y), (x + 0.56, y)], color="accent", width=1.3, dash="dashed")


def front(c, x, y):
    c.polygon(sh.blob(0.42, 0.15, 0, n=40, power=2.3) + np.array([x - 0.05, y]), fill=SHADE, color="ink", width=0.9)
    c.circle((x + 0.24, y), 0.075, fill="accent", color=None)
    line(c, (x + 0.17, y), (x - 0.10, y + 0.02), (x - 0.40, y), color="accent", width=1.2)
    c.arrow((x + 0.40, y), (x + 0.62, y), width=1.2)


def sheets(c, x, y):
    for k, f in enumerate((GREY, SHADE, "white")):
        c.polygon(oval(x, y, 0.27 - 0.075 * k), fill=f, color="ink", width=0.7)


def room(c, x, y):
    c.polygon(oval(x, y, 0.27), fill=GREY, color="ink", width=0.7)
    c.polygon(oval(x, y, 0.21), fill="white", color="ink", width=0.7)
    c.polygon(oval(x, y, 0.09), fill="accent", color="ink", width=0.7)


def rings(c, x, y):
    earthworm(c, x, y, 0.95)


def forked(c, x, y):
    for p in ([(-0.50, 0.0), (-0.22, 0.17), (0.16, 0.17)], [(-0.50, 0.0), (-0.22, -0.17), (0.16, -0.17)], [(-0.09, 0.17), (-0.02, 0.0), (0.16, 0.0)]):
        c.path([(x + u, y + v) for u, v in p], color="ink", width=1.1)
    for v in (0.17, -0.17):
        c.circle((x + 0.05, y + v), 0.045, fill="accent", color=None)
    beetle(c, x + 0.38, y + 0.17, 0.24)
    roundworm(c, x + 0.36, y, 0.26)
    earthworm(c, x + 0.36, y - 0.17, 0.32)


def key(c, x, y):
    c.path([(x - 0.35, y), (x - 0.10, y + 0.14), (x + 0.16, y + 0.14)], color="ink", width=1.1)
    c.path([(x - 0.35, y), (x - 0.10, y - 0.14), (x + 0.16, y - 0.14)], color="ink", width=1.1, dash="dashed")
    c.circle((x - 0.38, y), 0.10, fill="white", color="accent", width=1.4)
    c.text((x - 0.38, y), "?", color="accent")
    snail(c, x + 0.36, y + 0.15, 0.32)
    starfish(c, x + 0.35, y - 0.13, 0.30)


@figure("a1-02-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Look: 1 mirrors, 2 a front end. Cut: 3 layers, 4 rooms inside, 5 rings and openings. "
            "Sort: 6 not a tree, 7 a key. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Look", [("1  mirrors", mirrors), ("2  a front end", front)]),
              ("Cut", [("3  layers", sheets), ("4  rooms inside", room), ("5  rings, openings", rings)]),
              ("Sort", [("6  not a tree", forked), ("7  a key", key)])]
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
