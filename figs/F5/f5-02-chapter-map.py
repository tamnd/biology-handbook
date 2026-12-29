"""F5, Chapter 2, fig:f5-02-chapter-map (index.md). The path of the chapter with its nine stops."""

import math

from _f5_02 import CODE, FIT, crane, path_map, w  # noqa: F401
from bhb.figlib import figure


def bird(z):
    crane(z.c, *z.at((-0.03, -0.27)), 0.55 * z.k, width=0.45)


def climb(z):
    for i in range(5):
        z.dot((-0.22 + 0.11 * i, -0.2 + 0.05 * 1.55 ** i), r=1.5)


def crowd(z):
    z.path([(-0.2, -0.2), (0.2, -0.2), (0.2, 0.2), (-0.2, 0.2)], closed=True, width=0.9)
    for i in range(3):
        for j in range(3):
            z.dot((-0.12 + 0.12 * i, -0.12 + 0.12 * j), r=1.5)


def stairs(z):
    z.path([(-0.22, -0.22), (0.22, 0.22)], color="muted", width=0.6, dash="dashed")
    z.path([(-0.22, -0.12), (-0.12, -0.12), (-0.12, 0.0), (0.0, 0.0), (0.0, 0.1), (0.1, 0.1)], width=0.9)
    z.path([(-0.22 + 0.44 * k / 12, -0.12 + 0.34 * (1 - (1 - k / 12) ** 1.6) * 0.95) for k in range(13)], width=0.9,
           color="muted")


def slope(z):
    z.path([(-0.24 + 0.48 * k / 16, 0.12 - 0.3 * (2 * k / 16 - 1) ** 2) for k in range(17)], width=0.9)
    z.path([(-0.26, -0.13), (0.06, 0.27)], width=0.9, color="muted")
    z.dot((-0.12, 0.045), r=1.6)


def jagged(z):
    ys = (0.02, 0.16, -0.12, 0.19, -0.18, 0.06, -0.05, 0.2, -0.15)
    z.path([(-0.24 + 0.06 * k, y) for k, y in enumerate(ys)], width=0.9)


def jar(z):
    z.path([(-0.15, 0.2), (-0.15, -0.2), (0.15, -0.2), (0.15, 0.2)], width=0.9)
    z.path([(-0.18, 0.2), (0.18, 0.2)], width=1.3)
    z.path([(-0.15, -0.05), (0.15, -0.05)], color="muted", width=0.7)
    for x, y in ((-0.07, -0.12), (0.06, -0.14), (0.02, -0.0)):
        z.dot((x, y), r=1.7)


def scales(z):
    for x, r in ((-0.23, 0.035), (-0.1, 0.07), (0.12, 0.13)):
        z.circle((x, 0), r, width=0.9)


def warning(z):
    s = FIT
    z.path([(0, 0.72 * s), (0.7 * s, -0.46 * s), (-0.7 * s, -0.46 * s)], width=1.1, closed=True)
    z.text((0, -0.12 * s), "!")


STOPS = [
    (bird, ["Cranes", "in winter"]),
    (climb, ["The same", "factor"]),
    (crowd, ["A year with", "a crowd"]),
    (stairs, ["Walking on", "a cobweb"]),
    (slope, ["The slope", "decides"]),
    (jagged, ["Cycles", "and chaos"]),
    (jar, ["Beetles", "in a jar"]),
    (scales, ["Across", "scales"]),
    (warning, ["Wrong", "ideas"]),
]


@figure("f5-02-chapter-map", size=(w(0.9), 2.3),
        alt="A path with nine stops in two rows, each with a small icon: a crane, dots that climb, a crowded box, a"
            " staircase, a line on a curve, a jagged line, a jar with beetles, three circles, and a warning triangle.")
def chapter_map(c):
    assert math.isclose(FIT, 0.33)
    path_map(c, STOPS)
