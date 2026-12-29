"""L1, Chapter 6, fig:l1-06-chapter-map. The path of the chapter in seven stops. Not to scale."""

import math

from _l1_06 import CODE, GREEN, PALE, WATER, crane, frond, oval, parakeet, w  # noqa: F401
from bhb.figlib import figure, tint


def cup(c, x, y):
    c.circle((x, y), 0.62, fill="white", color="ink", width=0.9)
    c.circle((x, y), 0.54, fill=WATER, color=tint("water", 0.2), width=0.7)
    for px, py, turn in ((-0.22, 0.06, 40), (0.16, 0.12, -30), (0.05, -0.36, 100)):
        frond(c, x + px, y + py, s=0.13, turn=turn, width=0.7, veins=False)


def flock(c, x, y):
    crane(c, x - 0.6, y - 0.55, h=1.25)
    crane(c, x + 0.32, y - 0.55, h=1.0, facing=1, young=True)


def straight(c, x, y):
    c.path([(x - 0.7, y + 0.6), (x - 0.7, y - 0.5), (x + 0.75, y - 0.5)], color="ink", width=0.9)
    pts = [(x - 0.55 + 0.29 * k, y - 0.34 + 0.2 * k) for k in range(5)]
    c.segment((x - 0.64, y - 0.4), (x + 0.75, y + 0.56), color="accent", width=1.2)
    for p in pts:
        c.point(p, color="ink", r=1.7)


def bird(c, x, y):
    c.segment((x - 0.75, y - 0.08), (x + 0.75, y - 0.02), color=tint("membrane", 0.2), width=2.4)
    parakeet(c, x, y + 0.0, s=0.34, width=0.7)


def recovery(c, x, y):
    for dx, n in ((-0.78, 3), (0.13, 1), (0.85, 6)):
        for k in range(n):
            c.circle((x + dx - 0.13 + 0.26 * (k % 2), y - 0.34 + 0.26 * (k // 2)), 0.1, fill="white", color="ink",
                     width=0.8)
    c.arrow((x - 0.5, y - 0.34), (x - 0.2, y - 0.34), color="ink", width=0.8)
    c.arrow((x + 0.2, y - 0.34), (x + 0.5, y - 0.34), color="ink", width=0.8)


def earth(c, x, y):
    c.circle((x, y), 0.58, fill=WATER, color="ink", width=0.9)
    c.spline([(x - 0.42, y + 0.32), (x - 0.12, y + 0.44), (x + 0.02, y + 0.22), (x - 0.16, y + 0.02),
              (x - 0.1, y - 0.3), (x - 0.24, y - 0.4), (x - 0.34, y - 0.06), (x - 0.48, y + 0.1)], color="ink", width=0.6,
             closed=True, fill=tint("ink", 0.8))
    c.spline([(x + 0.18, y + 0.36), (x + 0.42, y + 0.28), (x + 0.5, y + 0.02), (x + 0.36, y - 0.26), (x + 0.2, y - 0.1),
              (x + 0.1, y + 0.1)], color="ink", width=0.6, closed=True, fill=tint("ink", 0.8))
    frond(c, x + 0.72, y - 0.62, s=0.17, turn=-20, width=0.7, veins=False)


def lab(c, x, y):
    for dx in (-0.62, 0.0, 0.62):
        c.polygon([(x + dx - 0.25, y + 0.3), (x + dx - 0.19, y - 0.42), (x + dx + 0.19, y - 0.42),
                   (x + dx + 0.25, y + 0.3)], fill="white", color="ink", width=0.8)
        c.polygon([(x + dx - 0.235, y + 0.12), (x + dx - 0.19, y - 0.42), (x + dx + 0.19, y - 0.42),
                   (x + dx + 0.235, y + 0.12)], fill=WATER, color=None)
        for q in (-0.13, 0.05):
            c.spline(oval(x + dx + q + 0.03, y + 0.13, 0.085, 0.03), color=tint("plastid", 0.0), width=0.6, closed=True,
                     fill=GREEN)


TOP = [(1.1, cup, ["A cup", "of duckweed"]), (3.7, flock, ["The ledger of", "a crane flock"]),
       (6.3, straight, ["Doubling and", "the straight line"]), (8.9, bird, ["Parakeets", "in a city park"])]
LOW = [(1.6, recovery, ["Fifteen cranes,", "and after"]), (5.0, earth, ["Why the Earth", "is not covered"]),
       (8.4, lab, ["Count fronds", "in a cup"])]


@figure("l1-06-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with seven stops in two rows. The top row, from left to right: a round cup of water with three green"
            " fronds, titled a cup of duckweed; a white crane and a brown young one, titled the ledger of a crane flock;"
            " dots on a rising straight line, titled doubling and the straight line; a green bird with a long tail on a"
            " branch, titled parakeets in a city park. The bottom row: three circles, then one, then six, titled fifteen"
            " cranes, and after; a globe beside one frond, titled why the Earth is not covered; three cups with floating"
            " fronds, titled count fronds in a cup.")
def chapter_map(c):
    for y, stops in ((3.25, TOP), (0, LOW)):
        c.path([(0.1, y), (10.0, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.95)
            for k, line in enumerate(title):
                c.text((x, y - 0.32 - 0.38 * k), "\\strut " + line, pos="center", size="footnotesize")
