"""P1, Chapter 7, fig:p1-07-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

from _p1_07 import GREEN, LEAF, SKIN, SOFT, WALL, gate_face, head, leaflet, oval, say, turned, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.42
BH = 0.98
COLS = [(0.02, 1.70), (1.80, 3.49), (3.59, W - 0.02)]


def light(c, x, y):
    leaflet(c, x - 0.50, y - 0.10, 0.85, 0.12, wide=0.26)
    for k in range(3):
        c.arrow((x - 0.24 + 0.28 * k, y + 0.36), (x - 0.38 + 0.28 * k, y + 0.17), color="accent", width=1.1)


def skin(c, x, y):
    c.rounded_rect(x - 0.60, y - 0.28, x + 0.60, y + 0.30, 0.03, fill=SKIN, color="ink", width=0.8)
    for dx, dy, a in ((-0.42, 0.14, 0.4), (-0.12, -0.10, 1.8), (0.20, 0.13, 2.6), (0.44, -0.08, 0.9), (-0.42, -0.14, 2.2)):
        gate_face(c, x + dx, y + dy, 0.22, 0.9, angle=a, spots=False, width=0.8)


def gate(c, x, y):
    gate_face(c, x - 0.34, y, 0.58, 0.0, spots=False)
    c.arrow((x - 0.12, y), (x + 0.10, y), color="ink", width=1.2)
    gate_face(c, x + 0.36, y, 0.58, 1.0, spots=False)


def price(c, x, y):
    c.segment((x - 0.64, y), (x - 0.16, y), color=WALL, width=5)
    c.segment((x + 0.16, y), (x + 0.64, y), color=WALL, width=5)
    c.arrow((x, y - 0.28), (x, y + 0.30), color="ink", width=1.3, dash="dashed")
    for v in (-0.10, -0.05, 0.05, 0.10):
        c.arrow((x + v, y + 0.26), (x + v * 1.8, y - 0.28), color="water", width=0.8)


def sun(c, x, y):
    for x0, n, h in ((x - 0.58, 1, 0.26), (x + 0.12, 2, 0.26)):
        for k in range(n):
            for i in range(4):
                a = x0 + i * 0.115
                p = turned(sh.blob(0.052, h / 2 - 0.008, 0, n=30, power=5), (a + 0.055, y + 0.14 - k * h), 0)
                c.polygon(p, fill=SOFT, color=GREEN, width=1.0)


def trap(c, x, y):
    c.spline([(x - 0.60, y + 0.12), (x - 0.42, y + 0.20), (x - 0.12, y + 0.14), (x - 0.42, y + 0.05), (x - 0.60, y + 0.12)], fill=LEAF, color="ink", width=0.8)
    c.spline([(x - 0.14, y + 0.14), (x + 0.02, y + 0.0), (x + 0.06, y - 0.24), (x + 0.20, y - 0.28)], color=GREEN, width=1.4)
    c.polygon(sh.spline([(x + 0.20, y - 0.28), (x + 0.36, y - 0.26), (x + 0.42, y - 0.10), (x + 0.42, y + 0.14), (x + 0.18, y + 0.12), (x + 0.18, y - 0.08), (x + 0.14, y - 0.20)], 8, closed=True), fill=SOFT, color="ink", width=0.9)
    c.polygon(oval(x + 0.30, y + 0.13, 0.12, 0.03), fill="ink", color=GREEN, width=1.4)
    c.polygon(oval(x + 0.32, y + 0.27, 0.15, 0.035, angle=0.12), fill=LEAF, color="ink", width=0.8)


@figure("p1-07-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The leaf: 1 held to the light, 2 pores in the skin. The trade: 3 two cells, one gate, 4 the price in water. "
            "Other leaves: 5 shade and sun, 6 spines and traps. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The leaf", [("1  held to the light", light), ("2  pores in the skin", skin)]),
              ("The trade", [("3  one gate", gate), ("4  paid in water", price)]),
              ("Other leaves", [("5  shade and sun", sun), ("6  spines and traps", trap)])]
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = 1.60 - 1.08 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.11)
            say(c, (x0 + x1) / 2, y - 0.36, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a - 0.06, 1.06), (b + 0.06, 1.06), color="ink", width=1.8)
