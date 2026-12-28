"""E1, Chapter 11, fig:e1-11-chapter-map (index.md). The seven stops of the chapter. Not to scale."""

import math

from _e1_11 import CODE, GREY, PALE, WARM, bee, box, fish, place, sheet, w, words  # noqa: F401
from bhb.figlib import figure

R = 0.98


def caller(c, x, y):
    at = place(x - 0.12, y - 0.7, 1.0)
    c.spline(at([(-0.2, 0.05), (-0.5, 0.0), (-0.52, 0.3), (-0.4, 0.45), (-0.36, 0.2)]), closed=True, fill=PALE,
             width=0.8)
    c.spline(at([(-0.22, 0.05), (-0.28, 0.35), (-0.16, 0.8), (-0.12, 1.02), (0.02, 1.16), (0.2, 1.08), (0.3, 0.97),
                 (0.14, 0.9), (0.14, 0.7), (0.2, 0.35), (0.22, 0.05), (0.0, 0.0)]), closed=True, fill=WARM, width=0.9)
    c.path(at([(0.08, 0.68), (0.25, 0.6), (0.22, 0.5)]), width=0.8)
    c.point(at([(0.1, 1.05)])[0], r=0.9)
    for a in (25, 0, -25):
        t = math.radians(a)
        c.segment((x + 0.24 + 0.1 * math.cos(t), y + 0.25 + 0.1 * math.sin(t)),
                  (x + 0.24 + 0.42 * math.cos(t), y + 0.25 + 0.42 * math.sin(t)), color="accent", width=1.0)


def tree(c, x, y):
    c.segment((x - 0.4, y + 0.45), (x + 0.4, y + 0.45), width=0.8)
    c.path([(x, y + 0.45), (x, y)], width=0.8)
    c.path([(x - 0.4, y - 0.4), (x - 0.4, y), (x + 0.4, y), (x + 0.4, y - 0.4)], width=0.8)
    for a, b, on in ((-0.4, 0.45, 0), (0.4, 0.45, 0), (-0.4, -0.45, 1), (0.4, -0.45, 1)):
        c.circle((x + a, y + b), 0.16, fill="accent" if on else "white", width=0.8)


def rule(c, x, y):
    box(c, x - 0.65, y + 0.08, x + 0.62, y + 0.42, fill="accent")
    box(c, x - 0.65, y - 0.42, x - 0.05, y - 0.08, fill=GREY)


def nest(c, x, y):
    bee(c, x + 0.08, y + 0.28, 0.68, fill=WARM, width=0.7)
    bee(c, x - 0.3, y - 0.38, 0.36, width=0.6)
    bee(c, x + 0.45, y - 0.38, 0.36, width=0.6)


def partners(c, x, y):
    fish(c, x + 0.02, y + 0.18, 0.66, fill=PALE)
    fish(c, x + 0.28, y - 0.42, 0.3, fill="white", flip=-1, stripe=True, width=0.7)


def ring(c, x, y):
    for k in range(9):
        t = 2 * math.pi * k / 9 + 0.35
        c.circle((x + 0.55 * math.cos(t), y + 0.55 * math.sin(t)), 0.185, fill="accent" if k == 1 else "white",
                 width=0.8)


def joined(c, x, y):
    for a, b in ((-0.68, 0.22), (-0.42, -0.35), (-0.3, 0.45), (-0.62, -0.12)):
        c.circle((x + a, y + b), 0.11, fill="white", width=0.8)
    c.arrow((x - 0.33, y + 0.02), (x + 0.02, y + 0.02), width=0.9)
    for a, b in ((0, 0), (0.2, 0.11), (0.2, -0.11), (0.0, 0.23), (0.0, -0.23), (-0.2, 0.11), (-0.2, -0.11)):
        c.circle((x + 0.42 + a, y + 0.02 + b), 0.115, fill=WARM, width=0.8)


STOPS = [
    (1.6, 5.5, caller, "1", "a helper who pays"),
    (5.0, 5.5, tree, "2", "shared copies"),
    (8.4, 5.5, rule, "3", "the rule"),
    (11.8, 5.5, nest, "4", "workers and queens"),
    (11.8, 1.95, partners, "5", "partners"),
    (7.0, 1.95, ring, "6", "conflict inside"),
    (2.2, 1.95, joined, "7", "groups and new units"),
]


@figure("e1-11-chapter-map", size=(w(1), 7.0 / 2.54), aspect="equal",
        alt="A path with seven stops, four in the upper row from left to right and three in the lower row from right to"
            " left, each with a small picture in a circle. 1, a helper who pays: a small animal upright, with lines for"
            " a call. 2, shared copies: a small family tree. 3, the rule: two bars, a longer one and a shorter one. 4,"
            " workers and queens: a large bee and two small ones. 5, partners: a large fish and a small one. 6,"
            " conflict inside: a ring of cells with one dark one. 7, groups and new units: loose cells and a joined"
            " cluster.")
def chapter_map(c):
    sheet(c, 13.4, 7.0)
    for (xa, ya, *_), (xb, yb, *_) in zip(STOPS, STOPS[1:]):
        if ya == yb:
            s = 1 if xb > xa else -1
            c.arrow((xa + s * (R + 0.08), ya), (xb - s * (R + 0.08), yb), color="muted", width=1.2)
        else:
            c.arrow((xa, ya - R - 0.72), (xb, yb + R + 0.08), color="muted", width=1.2)
    for x, y, icon, n, name in STOPS:
        c.circle((x, y), R, fill="white", width=1.0)
        icon(c, x, y)
        words(c, x - R + 0.05, y + R - 0.05, n)
        words(c, x, y - R - 0.36, name)
