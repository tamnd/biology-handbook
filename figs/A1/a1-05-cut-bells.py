"""A1, Chapter 5, fig:a1-05-cut-bells (04-a-net-of-nerves.md). Three of the cut bells of Romanes 1885, drawn after his text and
woodcuts: the maze, the bridge and the spiral strip."""

import numpy as np

from _a1_05 import CLEARER, CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 3
S, R = 1.7, 0.78
M = S / 2


def polar(r, deg):
    return np.stack([M + R * np.asarray(r) * np.cos(np.radians(deg)), M + R * np.asarray(r) * np.sin(np.radians(deg))], axis=-1)


def way(stops, n=14):
    """A smooth way through the stops (r, angle in degrees)."""
    q = sh.spline(np.array([(r, a / 60) for r, a in stops], float), n=n)
    return polar(q[:, 0], q[:, 1] * 60)


def wave(c, stops):
    c.path(way(stops), color="accent", width=1.3, arrow="->")


def bell(c, body=90.0):
    c.view(0, S, 0, S)
    c.circle((M, M), R, color="ink", width=0.9, fill=CLEARER)


def body(c, deg=90.0):
    c.circle(polar(0.97, deg), 0.062, color="ink", width=0.6, fill="ink", n=24)


CUT = dict(color="ink", width=2.2)


@figure("a1-05-cut-bells", size=(w(1), 2.15), panels=PANELS,
        alt="Three round bells from below, each with one marginal body, a dot at the edge. Maze: cuts from the edge and from the"
            " middle overlap, and two arrows run in zigzag round them. Bridge: a round cut leaves one narrow bridge opposite the"
            " dot, and arrows lead round to it and inwards. Spiral: a strip winds inwards with an arrow along it.")
def cut_bells(a, b, d):
    bell(a)
    for k in range(10):
        ang = 90 + 18 + 36 * k
        if k % 2 == 0:
            a.segment(polar(1.0, ang), polar(0.4, ang), **CUT)
        else:
            a.segment(polar(0.06, ang), polar(0.72, ang), **CUT)
    a.circle((M, M), 0.06 * R, color="ink", width=0.8, fill="white", n=20)
    for s in (1, -1):
        stops = [(0.93, 90 + 3 * s)]
        for k in range(5):                                                       # 5 cuts on each side; the kinds change in turn
            ang = 18 + 36 * k
            edge = (k % 2 == 0) if s == 1 else (k % 2 == 1)
            stops.append((0.26 if edge else 0.86, 90 + s * ang))
        stops.append((0.62, 90 + s * 176))
        wave(a, stops)
    body(a)
    a.caption = "the maze"
    bell(b)
    gap = 9
    b.path(polar(np.full(80, 0.6), np.linspace(-90 + gap, 270 - gap, 80)), **CUT)
    for s in (1, -1):
        wave(b, [(0.8, 90 + 12 * s), (0.8, 90 + 60 * s), (0.8, 90 + 110 * s), (0.8, 90 + 160 * s)])
    b.path([polar(0.78, 270), polar(0.1, 270)], color="accent", width=1.3, arrow="->")
    b.circle((M, M), 0.05 * R, color="ink", width=0.6, fill="white", n=20)
    body(b)
    b.caption = "the bridge"
    bell(d)
    start, end = 40, 940
    def cut(q):                                                              # the cut goes in from the edge, then winds
        q = np.asarray(q, float)
        return np.where(q < 40, 1 - 0.27 * q / 40, 0.73 - 0.25 * (q - 40) / 360)
    q = np.linspace(0, end, 280)
    d.path(polar(cut(q), start + q), **CUT)
    q = np.linspace(66, end - 30, 220)
    d.path(polar((np.where(q < 360, 1.0, cut(q - 360)) + cut(q)) / 2, start + q), color="accent", width=1.3, arrow="->")
    body(d, start + 50)
    d.caption = "the spiral"
