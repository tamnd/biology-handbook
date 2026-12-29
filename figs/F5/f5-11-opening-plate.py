"""F5, Chapter 11, fig:f5-11-opening-plate (index.md). A squid, a piece of its giant nerve fibre, and one spike with its
two conductances, computed from the four equations for a push of 15 mV at 6.3 degrees."""

import math

from _f5_11 import CODE, K, NA, axes, conductances, nums, run, sheet, squid, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.05)


def fibre(c, x, y0, y1, r):
    """A piece of the axon that stands upright, cut open at the top, with a wire in it."""
    def rim(y, a0, a1, k=1.0):
        return [(x + k * r * math.cos(math.radians(a)), y + 0.28 * k * r * math.sin(math.radians(a)))
                for a in range(a0, a1 + 1, 6)]
    c.polygon([(x - r, y1), *rim(y0, 180, 360), (x + r, y1)], fill=tint("series1", 0.86), color=None)
    c.path([(x - r, y1), *rim(y0, 180, 360), (x + r, y1)], color="series1", width=1.2)
    c.polygon(rim(y1, 0, 354), fill=tint("series1", 0.94), color="series1", width=1.2)
    c.path([(x, y1 + 0.34), (x, y0 + 0.3)], color="ink", width=2.0)
    c.path([(x, y1 + 0.34), (x, y1)], color="ink", width=2.0)


@figure("f5-11-opening-plate", size=SIZE,
        alt="Left, a small squid with two thin lines along its body. Middle, a short length of its giant nerve fibre"
            " drawn large, with a wire in it. Right, two graphs from 0 to 6 milliseconds: the voltage shoots up to 105"
            " millivolts and falls below zero; the sodium conductance rises first and falls, the potassium"
            " conductance rises later.")
def plate(c):
    sheet(c, *SIZE)
    at = squid(c, 0.55, 0.42, 2.35, angle=90, width=0.8, nerves=0.8)
    eye = at([(0.62, 0.043)], -1)[0]
    c.circle(eye, 0.07, color="muted", width=0.7)
    fibre(c, 1.72, 0.72, 2.2, 0.27)
    c.path([(eye[0] + 0.03, eye[1] + 0.06), (1.42, 2.2)], color="muted", width=0.6)
    c.path([(eye[0] + 0.03, eye[1] - 0.06), (1.42, 0.72)], color="muted", width=0.6)
    words(c, 0.55, 0.2, "a squid")
    words(c, 1.72, 0.35, "its giant nerve,")
    words(c, 1.72, 0.18, "with a wire in it")
    sol = run(15, 6)[::4]
    ts = nums(0, 2, 4, 6)
    f = axes(c, (0, 6), (-15, 110), (2.95, 1.72, 4.95, 2.6), ts, nums(0, 50, 100), "", "voltage inside, mV")
    c.path([f(0, 0), f(6, 0)], color="light", width=0.6)
    c.path([f(q[0], q[1]) for q in sol], color="ink", width=1.4)
    g = axes(c, (0, 6), (0, 36), (2.95, 0.42, 4.95, 1.12), ts, nums(0, 15, 30), "milliseconds", "conductance, mS/cm²")
    c.path([g(q[0], conductances(q[1:])[0]) for q in sol], color=NA, width=1.4)
    c.path([g(q[0], conductances(q[1:])[1]) for q in sol], color=K, width=1.4, dash="dashed")
    words(c, *g(1.75, 31), "sodium", pos="right", color=NA)
    words(c, *g(3.6, 15.5), "potassium", pos="right", color=K)
