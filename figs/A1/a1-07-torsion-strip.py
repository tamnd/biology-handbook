"""A1, Chapter 7, fig:a1-07-torsion-strip (02). The turn of the body in a snail larva, seen from above, in three steps."""

import math

import numpy as np

from _a1_07 import CODE, GREY, PALE, oval, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.35
PANELS = 3


def turned(pts, deg):
    return sh.place(np.asarray(pts, float), (0, 0), deg, 1.0)


def larva(c, deg):
    """The head and the foot stay; everything in the round part turns by deg against the clock."""
    c.view(-0.86, 0.86, -0.92, 0.98)
    c.polygon(sh.spline(np.array([(-0.26, 0.40), (-0.30, 0.0), (-0.24, -0.55), (0, -0.84), (0.24, -0.55), (0.30, 0.0), (0.26, 0.40)]), 10, True), fill=GREY, color="ink", width=0.7)
    for s in (-1, 1):
        c.spline([(0.12 * s, 0.80), (0.20 * s, 0.90), (0.24 * s, 0.965)], color="ink", width=2.0, cap="round")
    c.polygon(oval(0, 0.66, 0.24, 0.19), fill=GREY, color="ink", width=0.7)
    c.polygon(oval(0, 0, 0.52), fill=PALE, color="ink", width=1.0)
    a = np.radians(np.linspace(228, 312, 30))
    edge = np.stack([0.52 * np.cos(a), 0.52 * np.sin(a)], axis=1)
    b = np.radians(np.linspace(312, 228, 30))
    back = np.stack([0.48 * np.cos(b), -0.52 + 0.14 + 0.25 * (np.sin(b) + 0.75)], axis=1)
    back[:, 1] = -0.30 + 0.10 * np.cos(np.linspace(-1.5, 1.5, 30))
    back[:, 0] = np.linspace(edge[-1, 0], edge[0, 0], 30)
    c.polygon(turned(np.vstack([edge, back]), deg), fill="white", color="ink", width=0.8)
    for s, f in ((-1, "ink"), (1, "white")):
        c.polygon(turned(oval(0.19 * s, -0.335, 0.045, 0.095, angle=18 * s), deg), fill=f, color="ink", width=0.8)
    n = 40
    t = np.linspace(0, 1, n)
    base = np.stack([0.0 * t, 0.62 - 0.92 * t], axis=1)
    inside = np.clip((0.30 - base[:, 1]) / 0.60, 0, 1)
    way = np.array([sh.place(np.array([p]), (0, 0), deg * (3 * f * f - 2 * f ** 3), 1.0)[0] for p, f in zip(base, inside, strict=True)])
    if deg > 100:
        way = np.vstack([base[base[:, 1] > 0.30], sh.spline(np.array([(0, 0.28), (-0.10, 0.02), (-0.03, -0.20), (0.13, -0.16), (0.15, 0.08), (0.03, 0.30)]), 10)])
    c.path(way, color="ink", width=3.4)
    c.path(way, color="accent", width=2.2)
    c.circle(way[-1], 0.045, fill="accent", color="ink", width=0.7)


@figure("a1-07-torsion-strip", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three drawings of a young snail larva from above, with the head at the top. In the first the open end of the gut lies at the rear, between a black gill on the "
            "left and a white gill on the right. In the second the round part of the body has made a quarter turn against the clock, and the gills and the end of the gut "
            "are on the right side. In the third the turn is half a circle: the end of the gut lies behind the head, the black gill is now on the right and the white gill "
            "on the left. Head and foot did not turn.")
def torsion(a, b, d):
    larva(a, 0)
    larva(b, 90)
    larva(d, 180)
    ang = np.radians(np.linspace(-150, -105, 20))
    for c in (b, d):
        c.path(np.stack([0.66 * np.cos(ang), 0.66 * np.sin(ang)], axis=1), color="accent", width=1.8, arrow="->")
    a.caption = "before the turn"
    b.caption = "a quarter turn"
    d.caption = "half a turn"
    say(a, -0.42, 0.66, "head", pos="left")
    say(a, -0.34, -0.72, "foot", pos="left")
