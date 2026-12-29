"""P1, Chapter 2, fig:p1-02-opening-plate (index.md). Two leaves of one lettuce after an hour in water and in salt water. Our own drawing."""

import numpy as np

from _p1_02 import GREY, PALE, glass, lettuce, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45
Y = 0.52


@figure("p1-02-opening-plate", size=(W, H), aspect="equal",
        alt="A kitchen table with two glasses, each with some water. In the left glass a lettuce leaf stands upright, with a broad pale midrib and a wavy edge. In "
            "the right glass a leaf of the same size has fallen over the rim and hangs down beside the glass. A small dish with coarse salt stands beside the right "
            "glass.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0), (W, 0), (W, 0.98), (0, 0.98)], fill=tint("membrane", 0.86), color=None)
    c.segment((0, 0.98), (W, 0.98), color=GREY, width=0.8)
    for y in (0.18, 0.72):
        c.segment((0, y), (W, y), color=tint("membrane", 0.66), width=0.6)
    for x in (1.35, 3.35):
        c.polygon([(x - 0.42, Y - 0.05), (x + 0.42, Y - 0.05), (x + 0.36, Y + 0.05), (x - 0.36, Y + 0.05)], fill=tint("membrane", 0.62), color=None)
    glass(c, 1.35, Y, 0.86, 1.05, 0.55, lambda: lettuce(c, [(1.40, Y + 0.10), (1.36, 1.35), (1.33, 2.2), (1.42, 3.32)], 1.42))
    glass(c, 3.35, Y, 0.86, 1.05, 0.55,
          lambda: lettuce(c, [(3.22, Y + 0.10), (3.40, 0.95), (3.64, 1.50), (3.98, 1.72), (4.26, 1.42), (4.36, 0.95), (4.36, 0.36)], 1.02, limp=True, tuck=0.6, fill=tint("plastid", 0.52)))
    x, y = 2.36, 0.51
    c.spline([(x - 0.30, y + 0.14), (x - 0.20, y), (x, y - 0.05), (x + 0.20, y), (x + 0.30, y + 0.14)], fill="white", color=GREY, width=1.2)
    r = np.random.default_rng(5)
    for _ in range(150):
        u, v = r.normal(0, 0.10), r.uniform(0, 0.17)
        if abs(u) < 0.25 and v < 0.17 * (1 - abs(u) / 0.26):
            g = 0.016
            t = r.uniform(0, 1.5)
            c.polygon([(x + u + g * np.cos(t + k), y + 0.155 + v + g * np.sin(t + k)) for k in (0, 1.57, 3.14, 4.71)], fill="white", color=GREY, width=0.45)
    c.polygon([(x - 0.32, y + 0.13), (x + 0.32, y + 0.13), (x + 0.32, y + 0.155), (x - 0.32, y + 0.155)], fill=PALE, color=GREY, width=0.6)
    say(c, 1.35, 0.27, "in water")
    say(c, 3.35, 0.27, "in salt water")
    say(c, 2.36, 0.27, "salt")
