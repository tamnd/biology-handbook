"""F5, Chapter 14, fig:f5-14-chapter-map (index.md). The path of the chapter with its nine stops."""

import math

from _f5_14 import CODE, FIT, path_map, w  # noqa: F401
from bhb.figlib import figure


def tube(z):
    arc = [(0.09 * math.cos(a), -0.14 + 0.09 * math.sin(a)) for a in (math.pi + math.pi * k / 16 for k in range(17))]
    z.path([(-0.09, 0.24)] + arc + [(0.09, 0.24)], width=0.9)
    z.path([(-0.12, 0.24), (0.12, 0.24)], width=1.2)
    z.path([(-0.09, 0.1), (0.09, 0.1)], color="muted", width=0.6)
    for p in ((-0.03, -0.14), (0.04, -0.04), (-0.035, 0.03)):
        z.dot(p, r=1.2)


def hollow(z):
    z.path([(-0.23 + 0.46 * k / 24, -0.15 + 6.2 * (-0.2 + 0.4 * k / 24) ** 2) for k in range(25)], width=0.9)
    z.dot((0, -0.15), r=1.8)


def slanted(z):
    z.path([(-0.22, 0.22), (-0.22, -0.2), (0.24, -0.2)], color="muted", width=0.6)
    z.path([(-0.22, -0.13), (0.22, 0.2)], width=0.9)
    for p in ((-0.15, -0.09), (-0.09, -0.02), (-0.02, 0.01), (0.17, 0.1)):
        z.dot(p, r=1.3)


def square(z):
    z.path([(-0.19, -0.19), (0.19, -0.19), (0.19, 0.19), (-0.19, 0.19)], closed=True, width=0.9)
    for p in ((-0.1, 0.09), (0.08, 0.11), (0.0, -0.01), (-0.09, -0.11), (0.11, -0.08)):
        z.dot(p, r=1.5)


def bar(z):
    z.path([(-0.22, 0), (0.22, 0)], width=0.9)
    for x in (-0.22, 0.22):
        z.path([(x, -0.07), (x, 0.07)], width=0.9)
    z.dot((-0.03, 0), r=1.9)


def oval(z):
    turn = 0.75
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        x, y = 0.27 * math.cos(a), 0.06 * math.sin(a)
        pts.append((x * math.cos(turn) - y * math.sin(turn), x * math.sin(turn) + y * math.cos(turn)))
    z.path(pts, closed=True, width=0.9)
    z.dot((0, 0), r=1.5)


def flows(z):
    z.path([(-0.09, -0.09), (0.09, -0.09), (0.09, 0.09), (-0.09, 0.09)], closed=True, width=0.9)
    z.path([(-0.28, 0), (-0.09, 0)], width=0.8, arrow="->")
    z.path([(0.09, 0), (0.28, 0)], width=0.8, arrow="->")


def scales(z):
    for x, r in ((-0.23, 0.035), (-0.1, 0.07), (0.12, 0.13)):
        z.circle((x, 0), r, width=0.9)


def warning(z):
    s = FIT
    z.path([(0, 0.72 * s), (0.7 * s, -0.46 * s), (-0.7 * s, -0.46 * s)], width=1.1, closed=True)
    z.text((0, -0.12 * s), "!")


STOPS = [
    (tube, ["Seven", "tubes"]),
    (hollow, ["The smallest", "misfit"]),
    (slanted, ["The straight", "line"]),
    (square, ["The", "likelihood"]),
    (bar, ["How", "sure?"]),
    (oval, ["The valley", "of fits"]),
    (flows, ["Births", "and deaths"]),
    (scales, ["Across", "scales"]),
    (warning, ["Wrong", "ideas"]),
]


@figure("f5-14-chapter-map", size=(w(0.9), 2.3),
        alt="A path with nine stops in two rows, each with a small icon: a tube, a curve with a lowest point, a slanted"
            " line, a square with dots, a bar with two ends, a long narrow oval, a box with an arrow in and an arrow"
            " out, three circles, and a warning triangle.")
def chapter_map(c):
    path_map(c, STOPS)
