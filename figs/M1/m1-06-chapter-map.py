"""M1, Chapter 6, fig:m1-06-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import math

import numpy as np

from _m1_06 import OILY, PALE, POLAR, beads, head, hexagon, inch, say, w, wander
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.68), (1.90, 3.44), (3.66, W - 0.02)]


def oval(x, y, a, b, n=50):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return [(x + a * math.cos(q), y + b * math.sin(q)) for q in t]


def egg(c, x, y):
    for u, f in ((-0.32, tint("water", 0.86)), (0.32, "white")):
        c.polygon(oval(x + u, y, 0.25, 0.18), fill=f, color="ink", width=1.0)
        c.circle((x + u, y), 0.085, fill=tint("rna", 0.35), color="rna", width=0.8)
    c.arrow((x - 0.05, y), (x + 0.05, y), width=1.0)


def again(c, x, y):
    beads(c, wander((x - 0.36, y + 0.01), 0.065, 5, bend=0.9, box=(7.5, 4.4)), 0.022, width=0.9)
    beads(c, hexagon((x + 0.46, y + 0.01), 0.075), 0.026, width=0.9)
    c.arrow((x - 0.02, y), (x + 0.20, y), width=1.1)


def oily(c, x, y):
    for k in range(12):
        a = math.radians(30 * k)
        c.circle((x + 0.21 * math.cos(a), y + 0.01 + 0.17 * math.sin(a)), 0.045, fill=POLAR, color="series2", width=0.7)
    for a, b in ((0, 0), (0.10, 0), (-0.10, 0), (0.05, 0.075), (-0.05, 0.075), (0.05, -0.075), (-0.05, -0.075)):
        c.circle((x + a, y + 0.01 + b), 0.047, fill=OILY, color="series1", width=0.7)


def scale(c, x, y):
    c.path([(x, y - 0.18), (x, y + 0.14)], color="ink", width=1.4)
    c.path([(x - 0.16, y - 0.18), (x + 0.16, y - 0.18)], color="ink", width=1.4)
    c.path([(x - 0.42, y + 0.17), (x + 0.42, y + 0.11)], color="ink", width=1.4)
    for u, v, col in ((-0.42, 0.17, "series2"), (0.42, 0.11, "series1")):
        c.path([(x + u - 0.12, y + v - 0.18), (x + u, y + v), (x + u + 0.12, y + v - 0.18)], color="ink", width=0.7)
        c.path([(x + u - 0.15, y + v - 0.18), (x + u + 0.15, y + v - 0.18)], color=col, width=3.0)


def melt(c, x, y):
    t = np.linspace(-1, 1, 50)
    c.path([(x - 0.56, y - 0.18), (x + 0.56, y - 0.18)], color="ink", width=0.8)
    c.path([(x - 0.56, y - 0.18), (x - 0.56, y + 0.20)], color="ink", width=0.8)
    c.path([(x + 0.54 * a, y - 0.16 + 0.32 / (1 + math.exp(-9 * a))) for a in t], color="series1", width=1.8)


def slope(c, x, y):
    u = np.linspace(-1, 1, 160)
    c.path([(x + 0.52 * a, y - 0.18 + 0.36 * abs(a) ** 1.1 + 0.018 * math.sin(28 * abs(a)) * min(1, 4 * abs(a))) for a in u], color="ink", width=1.4)
    c.circle((x - 0.26, y + 0.045), 0.045, fill="ink", color="white", width=0.5)


def glasses(c, x, y):
    for u, f in ((-0.38, tint("water", 0.86)), (0.0, PALE), (0.38, tint("rna", 0.8))):
        c.polygon([(x + u - 0.12, y - 0.18), (x + u + 0.12, y - 0.18), (x + u + 0.14, y + 0.06), (x + u - 0.14, y + 0.06)], fill=f, color=None)
        c.path([(x + u - 0.15, y + 0.19), (x + u - 0.12, y - 0.18), (x + u + 0.12, y - 0.18), (x + u + 0.15, y + 0.19)], color="ink", width=1.1)


@figure("m1-06-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The question: 1 an egg, 2 folds again. What holds it: 3 oily inside, 4 a small balance, 5 melts at once. "
            "Two more looks: 6 no time to search, 7 egg white at home. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    inch(c)
    c.view(0, W, 0, H)
    groups = [("The question", [("1  an egg", egg), ("2  folds again", again)]),
              ("What holds it", [("3  oily inside", oily), ("4  small balance", scale), ("5  melts at once", melt)]),
              ("Two more looks", [("6  no time to search", slope), ("7  egg white at home", glasses)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.14)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
