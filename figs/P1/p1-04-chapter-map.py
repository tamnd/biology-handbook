"""P1, Chapter 4, fig:p1-04-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _p1_04 import GREY, LEAF, SOFT, STEM, WOOD, blade, dome, florets, glass, head, leafy, line, oval, rod, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.90, 3.44), (3.68, W - 0.02)]


def marks(c, x, y):
    rod(c, [(x - 0.60, y), (x + 0.58, y)], 0.17, fill="white")
    for k, u in enumerate((-0.50, -0.42, -0.34, -0.25, -0.10, 0.18, 0.42, 0.54)):
        c.segment((x + u, y - 0.085), (x + u, y + 0.085), color="ink", width=1.5)
        _ = k


def tip(c, x, y):
    dome(c, x, y - 0.04, 0.27)


def cut(c, x, y):
    rod(c, [(x, y - 0.24), (x, y + 0.14)], 0.09, fill=STEM)
    c.polygon(oval(x, y + 0.17, 0.045, 0.018), fill=WOOD, color="ink", width=0.7)
    for m in (1, -1):
        blade(c, (x + m * 0.04, y - 0.12), 90 - m * 78, 0.46, 0.17, veins=0)
        leafy(c, x + m * 0.05, y - 0.08, 0.34, 90 - m * 34, pairs=1)


def open_end(c, x, y):
    u = x - 0.62
    for d in (0.30, 0.28, 0.24, 0.17, 0.10):
        c.rounded_rect(u, y - 0.055, u + d, y + 0.055, 0.02, fill=STEM, color="ink", width=0.8)
        u += d
    c.arrow((u + 0.03, y), (u + 0.24, y), color="ink", width=1.4)


def pot(c, x, y):
    glass(c, x - 0.24, x + 0.24, y - 0.22, y + 0.12, y + 0.03)
    rod(c, [(x - 0.10, y - 0.15), (x + 0.10, y + 0.22)], 0.055, fill=STEM, width=0.7)
    for a in (-0.16, -0.05, 0.05):
        line(c, (x - 0.05, y - 0.06), (x + a, y - 0.12), (x + a * 1.2 - 0.02, y - 0.18), width=0.8)


def turns(c, x, y):
    for k in range(6):
        blade(c, (x, y), 90 + 144 * k, 0.27 - 0.024 * k, 0.12, veins=0, fill=LEAF if k % 5 else tint("plastid", 0.25))


def flower(c, x, y):
    for q in florets(150, 137.508, 0.0215) + np.array([x, y]):
        c.circle(q, 0.0135, fill=GREY, color=None, n=12)


@figure("p1-04-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The tip: 1 ink marks on a root, 2 a dome in the bud. The pieces: 3 a cut hedge, 4 an open end, 5 a stem in "
            "a glass. The order: 6 leaves take turns, 7 a sunflower. Arrows lead from the first group to the second and from the second to the third. Each box "
            "holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The tip", [("1  ink marks", marks), ("2  a dome in the bud", tip)]),
              ("The pieces", [("3  a cut hedge", cut), ("4  an open end", open_end), ("5  a stem in a glass", pot)]),
              ("The order", [("6  leaves take turns", turns), ("7  a sunflower", flower)])]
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
    _ = SOFT
