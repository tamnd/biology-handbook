"""L1, Chapter 4, fig:l1-04-opening-plate. A California thrasher that digs in the litter under chaparral, after the
description of Grinnell (refs/grinnell1917.yaml): open ground, bare stems that cross, a closed evergreen roof."""

import math
import random

from _l1_04 import CODE, bend, oval, shrub_leaves, w, whole, words  # noqa: F401
from bhb.figlib import figure, tint

BROWN = tint("ink", 0.55)


def ground(x):
    return 0.95 + 0.055 * x


def stem(c, p, q, r, thick):
    c.spline(bend(p, q, r, 8), color="ink", width=thick + 1.2, cap="round")
    c.spline(bend(p, q, r, 8), color=tint("ink", 0.72), width=thick, cap="round")


def thrasher(c, x, y, s):
    """The bird, its feet at (x, y), with its head down and its beak in the litter."""
    tail = [(-0.75, 1.0), (-1.3, 1.28), (-2.25, 1.75), (-2.38, 1.62), (-2.2, 1.46), (-1.4, 0.98), (-0.75, 0.75)]
    body = [(-0.98, 0.95), (-0.6, 1.22), (-0.05, 1.3), (0.5, 1.14), (0.86, 0.86), (0.82, 0.6), (0.4, 0.44), (-0.2, 0.42),
            (-0.78, 0.6)]
    head = [(0.55, 1.1), (0.92, 1.16), (1.24, 0.98), (1.32, 0.74), (1.16, 0.58), (0.86, 0.56), (0.58, 0.72)]
    for a, lean in ((-0.02, 0.12), (0.3, 0.1)):
        c.path([(x + s * a, y + s * 0.5), (x + s * (a - 0.1), y + s * 0.24), (x + s * (a + lean - 0.06), y)], color="ink",
               width=1.8)
        c.segment((x + s * (a + lean - 0.2), y), (x + s * (a + lean + 0.16), y - 0.01), color="ink", width=1.6)
    beak = bend((1.3, 0.8), (1.86, 0.62), (1.84, -0.12), 8) + bend((1.84, -0.12), (1.68, 0.44), (1.24, 0.6), 8)
    c.polygon([(x + s * a, y + s * b) for a, b in beak], fill="ink", color="ink", width=0.6)
    whole(c, x, y, s, [tail, body, head], BROWN, width=0.8)
    c.spline([(x + s * a, y + s * b) for a, b in ((-0.95, 0.84), (-0.45, 0.72), (0.15, 0.78), (0.4, 0.92), (0.1, 1.08),
                                                  (-0.5, 1.06))], color="ink", width=0.7, closed=True, fill=tint("ink", 0.42))
    c.spline([(x + s * a, y + s * b) for a, b in ((0.92, 0.6), (1.14, 0.62), (1.12, 0.72), (0.94, 0.72))], color=None,
             closed=True, fill=tint("ink", 0.85))
    c.circle((x + s * 1.1, y + s * 0.9), 0.05 * s, fill="white", color="ink", width=0.5)
    c.circle((x + s * 1.1, y + s * 0.9), 0.026 * s, fill="ink", color=None)


@figure("l1-04-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="A drawing of a brown bird under dense evergreen shrubs on a slope. The bird has a long beak that curves down,"
            " a long tail and strong legs. It stands on open ground between bare crossing stems and digs in the dry"
            " leaves. The leaves of the shrubs form a closed roof above it. Words name the roof of leaves, the open"
            " ground, the pit in the litter and the beak.")
def plate(c):
    rnd = random.Random(1917)
    c.view(0, 10, 0, 6.0)
    x1 = 7.75
    pit = 5.62
    soil = [(0, 0.05), (x1, 0.05), (x1, ground(x1))]
    soil += [(6.5, ground(6.5)), (6.28, ground(6.2) + 0.28), (6.02, ground(6) + 0.2), (5.86, ground(5.9)),
             (pit + 0.02, ground(pit) - 0.36), (pit - 0.28, ground(pit) - 0.34), (pit - 0.42, ground(pit) - 0.02)]
    soil += [(0, ground(0))]
    c.polygon(soil, fill=tint("ink", 0.84), color="ink", width=0.9)
    for p, q, r, t in (((1.0, 1.0), (1.5, 2.8), (0.5, 4.5), 3.2), ((1.35, 1.0), (1.2, 2.6), (2.7, 4.5), 3.0),
                       ((3.0, 1.1), (3.6, 2.9), (2.1, 4.6), 2.4), ((6.85, 1.3), (6.3, 2.9), (7.3, 4.6), 3.2),
                       ((7.15, 1.3), (7.3, 2.6), (5.4, 4.6), 3.0), ((4.0, 1.1), (3.4, 3.2), (4.9, 4.6), 2.2)):
        stem(c, p, q, r, t)
    shrub_leaves(c, 0.1, x1 - 0.05, 3.7, 5.95, rnd)
    for _ in range(130):
        u = rnd.uniform(0.1, x1 - 0.15)
        if pit - 0.5 < u < 6.05:
            continue
        bump = 0.2 if 6.0 < u < 6.45 else 0.0
        c.spline(oval(u, ground(u) + bump + rnd.uniform(0.0, 0.1), 0.13, 0.045, rnd.uniform(-35, 35), 8), color="ink",
                 width=0.4, closed=True, fill=tint("ink", rnd.choice((0.6, 0.75, 0.9))))
    thrasher(c, 4.05, ground(4.0) + 0.09, 0.98)
    for y, end, lines in ((5.1, (7.45, 5.0), ["roof of leaves"]), (2.95, (5.45, 1.98), ["beak"]),
                          (1.95, (7.45, ground(7.4) + 0.16), ["open ground"]), (0.72, (5.62, 0.98), ["pit in", "the litter"])):
        c.segment((7.95, y), end, color="ink", width=0.6)
        words(c, 8.02, y, *lines, step=0.38, pos="right")
