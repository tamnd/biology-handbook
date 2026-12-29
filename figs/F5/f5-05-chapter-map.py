"""F5, Chapter 5, fig:f5-05-chapter-map. The nine stops of the chapter."""

import math

from _f5_05 import CODE, RADIUS, ROW, WIDTH, path_map, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A path with nine stops in two rows, each with a small icon: a line with two arrows that meet, a tangent on a"
       " falling curve, an open circle between two arrows, a point with one arrow in a plane, two crossing lines, a"
       " spiral, two kinds of yeast cells, three circles of growing size, and a warning triangle.")


def meet(z):
    z.arrow((-0.29, 0), (-0.07, 0), width=1.1)
    z.arrow((0.29, 0), (0.07, 0), width=1.1)
    z.dot((0, 0))


def tangent(z):
    z.path([(-0.24 + 0.012 * i, 0.16 - 1.1 * (0.012 * i) ** 2 * 1.6) for i in range(38)], color="muted", width=1.0)
    z.path([(-0.16, 0.225), (0.2, -0.175)], width=1.2)
    z.dot((0.02, 0.025))


def part(z):
    z.arrow((-0.08, 0), (-0.3, 0), width=1.1)
    z.arrow((0.08, 0), (0.3, 0), width=1.1)
    z.dot((0, 0), stable=False)


def state(z):
    z.path([(-0.19, 0.2), (-0.19, -0.17), (0.2, -0.17)], width=0.8)
    z.arrow((-0.07, -0.06), (0.14, 0.12), width=1.2)
    z.dot((-0.07, -0.06))


def cross(z):
    z.path([(-0.12, -0.24), (0.14, 0.24)], width=1.2)
    z.path([(-0.25, -0.1), (0.25, 0.12)], width=1.2, dash="dashed")
    z.dot((0.01, 0.01))


def spiral(z):
    q = [(0.25 * math.exp(-0.13 * a) * math.cos(a), 0.25 * math.exp(-0.13 * a) * math.sin(a))
         for a in (0.1 * i for i in range(160))]
    z.path(q, width=1.1)
    z.dot((0, 0))


def cells(z):
    z.circle((-0.12, 0.05), 0.12, width=1.1, fill="light")
    z.circle((-0.02, 0.15), 0.06, width=1.1, fill="light")
    z.circle((0.13, -0.08), 0.12, width=1.1, fill="white")
    z.circle((0.23, 0.02), 0.06, width=1.1, fill="white")


def scales(z):
    z.circle((-0.24, 0), 0.035, width=1.0, fill="white")
    z.circle((-0.12, 0), 0.07, width=1.0, fill="white")
    z.circle((0.12, 0), 0.15, width=1.0, fill="white")


def warning(z):
    s = RADIUS / z.k
    z.path([(0, 0.72 * s), (0.7 * s, -0.46 * s), (-0.7 * s, -0.46 * s)], width=1.1, closed=True)
    z.text((0, -0.12 * s), "!", size="footnotesize")


STOPS = ((meet, ("a pond", "on a line")), (tangent, ("the slope", "tells")), (part, ("a critical", "size")),
         (state, ("two numbers,", "one arrow")), (cross, ("nullclines,", "step by step")),
         (spiral, ("stable", "in the plane")), (cells, ("makers", "and takers")), (scales, ("across", "the scales")),
         (warning, ("wrong", "ideas")))


@figure("f5-05-chapter-map", size=(w(0.9), 2.55), alt=ALT)
def chapter_map(c):
    c.view(-0.03, WIDTH + 0.03, -ROW - 0.42, 0.8)
    path_map(c, STOPS)
