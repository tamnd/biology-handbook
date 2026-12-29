"""A2, Chapter 2, fig:a2-02-loops-that-end. Two loops that push on, birth and clotting, each with its way out and its course in outline."""

import math

import numpy as np

from _a2_02 import CODE, FAINT, GREY, PALE, RED, SHADE, SOFT, closed, house_door, line, oval, put, say, sh, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two circles of arrows side by side. Left, birth: a womb in section with the head of a child on the cervix; arrows run from stretch to nerve to brain to oxytocin to contraction and back to stretch. A dashed arrow"
       " leads out of the circle to a door, birth. Right, clotting: a cut vessel with a plug; arrows run from a little thrombin to active helpers to more thrombin and back. A dashed way out leads to inhibitors and"
       " flow. Below each circle a small curve rises steeply and then falls to zero.")
O = np.array([1.30, 2.02])


def arc(c, a0, a1, rx=0.98, ry=0.88, **kw):
    """An arrow along the oval from the angle a0 to a1, in degrees."""
    kw.setdefault("color", "accent")
    kw.setdefault("width", 2.2)
    c.path([O + [rx * math.cos(math.radians(t)), ry * math.sin(math.radians(t))] for t in np.linspace(a0, a1, 40)], arrow="->", **kw)


def course(c):
    """The amount against the time, with no scale."""
    x0, x1, y0, y1 = 0.55, 2.05, 0.12, 0.62
    c.path([(x0, y0), (x1, y0)], width=0.7)
    c.path([(x0, y0), (x0, y1)], width=0.7)
    pts = []
    for i in range(161):
        t = 10 * i / 160
        v = 0.0105 * math.exp(0.65 * t) if t < 7 else math.exp(-3.5 * (t - 7)) * 0.0105 * math.exp(4.55)
        pts.append((x0 + (x1 - x0) * t / 10, y0 + 0.02 + 0.44 * v))
    c.path(pts, color="accent", width=1.4)


def womb(c, x, y, s):
    q = put(x, y, s)
    c.polygon(q(closed((-0.10, -0.62), (-0.16, -0.44), (-0.38, -0.22), (-0.46, 0.10), (-0.38, 0.42), (0.0, 0.58), (0.38, 0.42), (0.46, 0.10), (0.38, -0.22), (0.16, -0.44), (0.10, -0.62))), fill=RED, color="ink", width=1.1)
    c.polygon(q(closed((-0.045, -0.64), (-0.055, -0.50), (-0.28, -0.26), (-0.36, 0.08), (-0.30, 0.34), (0.0, 0.47), (0.30, 0.34), (0.36, 0.08), (0.28, -0.26), (0.055, -0.50), (0.045, -0.64))), fill="white", color="ink", width=0.9)
    c.polygon(q(closed((-0.08, -0.12), (-0.22, 0.02), (-0.25, 0.22), (-0.10, 0.37), (0.10, 0.36), (0.20, 0.24), (0.14, 0.10), (0.10, -0.08))), fill=PALE, color="ink", width=1.0)
    line(c, *q([(0.10, 0.31), (0.24, 0.20), (0.20, 0.03), (0.09, 0.02)]), width=5.0)
    line(c, *q([(0.10, 0.31), (0.24, 0.20), (0.20, 0.03), (0.09, 0.02)]), width=3.4, color=PALE)
    line(c, *q([(-0.02, -0.08), (0.08, 0.02), (0.05, 0.12)]), width=4.4)
    line(c, *q([(-0.02, -0.08), (0.08, 0.02), (0.05, 0.12)]), width=2.8, color=PALE)
    c.polygon(q(oval(0.0, -0.27, 0.185, 0.175)), fill=PALE, color="ink", width=1.0)
    line(c, *q([(0.09, -0.245), (0.12, -0.26), (0.145, -0.24)]), width=0.9)


def cut_vessel(c, x, y):
    q = put(x, y, 1.0)
    c.polygon(q([(-0.68, -0.20), (0.68, -0.20), (0.68, 0.20), (-0.68, 0.20)]), fill=SHADE, color=None)
    for u, v in ((-0.55, -0.10), (-0.42, 0.06), (-0.28, -0.08), (0.50, -0.09), (0.56, 0.08), (0.36, 0.0), (-0.58, 0.10), (0.24, -0.13), (-0.10, -0.14)):
        c.polygon(q(oval(u, v, 0.062, 0.040, 20)), fill="accent", color="ink", width=0.6)
    for a, b in ((-0.68, -0.13), (0.13, 0.68)):
        c.polygon(q([(a, 0.18), (b, 0.18), (b, 0.29), (a, 0.29)]), fill=PALE, color="ink", width=0.9)
    c.polygon(q([(-0.68, -0.29), (0.68, -0.29), (0.68, -0.18), (-0.68, -0.18)]), fill=PALE, color="ink", width=0.9)
    c.polygon(q(closed((-0.15, 0.20), (-0.15, 0.30), (-0.05, 0.345), (0.07, 0.34), (0.15, 0.30), (0.15, 0.20), (0.10, 0.06), (0.0, 0.01), (-0.10, 0.06))), fill=GREY, color="ink", width=1.0)
    rs = np.random.RandomState(5)
    for _ in range(9):
        u, v = rs.uniform(-0.10, 0.10), rs.uniform(0.10, 0.28)
        t = rs.uniform(-0.9, 0.9)
        d = np.array([math.cos(t), math.sin(t)]) * 0.05
        c.path([q([(u, v)])[0] - d, q([(u, v)])[0] + d], color="white", width=0.8)


@figure("a2-02-loops-that-end", size=(w(1), 3.6), panels=2, cols=2, alt=ALT)
def ends(a, b):
    a.view(0, 2.6, 0, 3.12)
    womb(a, 1.30, 2.05, 1.08)
    say(a, 1.30, 1.14, "stretch")
    say(a, 0.36, 1.78, "nerve")
    say(a, 0.66, 2.80, "brain")
    say(a, 1.92, 2.80, "oxytocin")
    say(a, 2.18, 1.78, "contraction")
    arc(a, -112, -160)
    arc(a, 184, 134)
    arc(a, 116, 78)
    arc(a, 44, -4)
    arc(a, -24, -66)
    a.spline([(1.62, 1.12), (1.86, 1.02), (2.06, 0.96)], color="ink", width=1.2, dash="dashed", arrow="->")
    house_door(a, 2.30, 0.76, 0.40)
    say(a, 2.30, 0.58, "birth")
    course(a)
    a.caption = "birth"
    b.view(0, 2.6, 0, 3.12)
    cut_vessel(b, 1.30, 1.98)
    say(b, 0.62, 1.34, "a little thrombin")
    say(b, 1.30, 2.86, "active helpers")
    say(b, 2.02, 1.34, "more thrombin")
    arc(b, -154, -248, 1.04, 0.84)
    arc(b, 62, -28, 1.04, 0.84)
    b.spline([(1.98, 1.20), (1.70, 1.06), (1.30, 1.01), (0.90, 1.06), (0.64, 1.20)], color="accent", width=2.2, arrow="->")
    b.path([(2.14, 1.22), (2.22, 0.98)], color="ink", width=1.2, dash="dashed", arrow="->")
    say(b, 2.20, 0.86, "inhibitors")
    say(b, 2.20, 0.70, "and flow")
    course(b)
    b.caption = "clotting"
