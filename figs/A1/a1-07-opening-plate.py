"""A1, Chapter 7, fig:a1-07-opening-plate (index.md). A garden snail, a clam and a squid from outside, with the shell of each in red."""

import math

import numpy as np

from _a1_07 import CODE, GREY, PALE, SHADE, line, oval, put, say, smooth, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75


def snail(c, x, y, s):
    q = put(x, y, s)
    c.polygon(q(smooth([(-0.98, -0.40), (-0.98, -0.18), (-0.90, 0.02), (-0.72, 0.08), (-0.58, -0.02), (-0.46, -0.14), (0.1, -0.16), (0.60, -0.26), (1.05, -0.43), (0.0, -0.46)])), fill=GREY, color="ink", width=1.0)
    for a, b in (((-0.88, 0.02), (-1.04, 0.34)), ((-0.76, 0.06), (-0.80, 0.40)), ((-0.97, -0.18), (-1.10, -0.14))):
        line(c, *q([a, (np.array(a) + b) / 2, b]), color="ink", width=2.4)
        c.circle(q([b])[0], 0.03 * s, fill="ink", color=None)
    cx, cy = 0.14, 0.25
    t = np.linspace(0, 2.8 * 2 * math.pi, 180)
    rr = 0.66 * np.exp(-0.118 * t)
    a0 = math.radians(212)
    coil = np.stack([cx + 1.04 * rr * np.cos(a0 - t), cy + rr * np.sin(a0 - t)], axis=1)
    c.polygon(q(np.vstack([coil[:63], [(-0.18, -0.15), (-0.36, -0.20)]])), fill=SHADE, color=None)
    for k in range(2, 60, 3):
        r1 = rr[k]
        r0 = 0.66 * math.exp(-0.118 * (t[k] + 2 * math.pi))
        d = np.array([1.04 * math.cos(a0 - t[k]), math.sin(a0 - t[k])])
        c.segment(*q([np.array([cx, cy]) + d * r0 * 1.03, np.array([cx, cy]) + d * r1 * 0.97]), color="accent", width=0.5)
    c.spline(q(coil[::3]), color="accent", width=2.0)
    c.spline(q([coil[0], (-0.36, -0.20), (-0.18, -0.15), coil[62]]), color="accent", width=2.0)


def clam(c, x, y, s):
    q = put(x, y, s)
    for a, b, r in (((0.74, 0.12), (1.20, 0.24), 0.17), ((0.76, -0.08), (1.24, -0.06), 0.17)):
        c.polygon(q(sh.tube(np.array([a, b]), r)), fill=GREY, color="ink", width=0.9)
        c.polygon(oval(*q([b])[0], 0.035 * s, r / 2 * s), fill="white", color="ink", width=0.8)
    c.polygon(q(smooth([(-0.34, -0.30), (-0.66, -0.52), (-1.04, -0.74), (-0.70, -0.82), (-0.20, -0.68), (0.10, -0.48)])), fill=GREY, color="ink", width=1.0)
    out = smooth([(-0.92, 0.0), (-0.70, 0.40), (-0.20, 0.68), (0.06, 0.62), (0.42, 0.52), (0.82, 0.28), (0.95, -0.05), (0.72, -0.42), (0.15, -0.60), (-0.45, -0.52), (-0.82, -0.28)])
    c.polygon(q(out + np.array([0.03, -0.07])), fill=PALE, color="accent", width=1.6)
    c.polygon(q(out), fill=SHADE, color="accent", width=2.0)
    tip = np.array([-0.16, 0.62])
    for f in (0.30, 0.46, 0.61, 0.75, 0.88):
        c.polygon(q(tip + (out - tip) * f), fill=None, color="accent", width=0.6)


def squid(c, x, y, s):
    q = put(x, y, s)
    for k in range(5):
        v = 0.10 - 0.05 * k
        z = sh.spline(np.array([(-0.60, v), (-0.92, v * 1.9 + 0.02), (-1.14 - 0.06 * (k % 2), v * 1.6 - 0.02)]), 10)
        c.polygon(q(sh.tube(z, np.linspace(0.085, 0.015, len(z)))), fill=GREY, color="ink", width=0.7)
    z = sh.spline(np.array([(-0.60, 0.0), (-1.0, 0.0), (-1.38, 0.06), (-1.62, 0.02)]), 10)
    c.polygon(q(sh.tube(z, np.interp(np.linspace(0, 1, len(z)), [0, 0.75, 0.88, 1], [0.05, 0.035, 0.085, 0.01]))), fill=GREY, color="ink", width=0.7)
    for m in (1, -1):
        c.polygon(q(smooth([(0.42, 0.14 * m), (0.72, 0.38 * m), (1.02, 0.20 * m), (1.18, 0.0), (0.7, 0.02 * m)])), fill=GREY, color="ink", width=0.9)
    c.polygon(q(smooth([(-0.36, 0.20), (0.1, 0.235), (0.65, 0.17), (1.20, 0.0), (0.65, -0.17), (0.1, -0.235), (-0.36, -0.20)])), fill=GREY, color="ink", width=1.0)
    c.polygon(q(smooth([(-0.36, 0.14), (-0.52, 0.15), (-0.68, 0.06), (-0.68, -0.06), (-0.52, -0.15), (-0.36, -0.14)])), fill=GREY, color="ink", width=1.0)
    c.circle(q([(-0.52, 0.03)])[0], 0.06 * s, fill="white", color="ink", width=1.0)
    c.circle(q([(-0.52, 0.03)])[0], 0.032 * s, fill="ink", color=None)
    rs = sh.rng("a1-07", "spots")
    for _ in range(46):
        u, v = -0.28 + 1.2 * rs.rand(), -0.15 + 0.30 * rs.rand()
        if abs(v) < 0.18 - 0.12 * max(0, u) and abs(v) > 0.055:
            c.circle(q([(u, v)])[0], (0.008 + 0.010 * rs.rand()) * s, fill="ink", color=None)
    c.polygon(q([(-0.32, 0.03), (0.75, 0.035), (1.06, 0.0), (0.75, -0.035), (-0.32, -0.03)]), fill=SHADE, color="accent", width=1.4, dash="dashed")


@figure("a1-07-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of three animals. Left, a garden snail with feelers on its head and a coiled shell. In the middle, a clam with two valves, a foot that comes out below on the left and two "
            "short tubes on the right. Right, a squid with arms, an eye, two fins and spots on its skin. The shell of each is red: outside in the snail and the clam, and "
            "a thin pen drawn with a broken line inside the squid.")
def plate(c):
    c.view(0, W, 0, H)
    snail(c, 1.02, 1.66, 0.80)
    clam(c, 3.02, 1.60, 0.62)
    squid(c, 4.02, 0.62, 0.86)
    say(c, 1.02, 1.00, "garden snail")
    say(c, 3.02, 2.32, "clam")
    say(c, 3.90, 0.14, "squid")
