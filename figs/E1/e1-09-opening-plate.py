"""E1, Chapter 9, fig:e1-09-opening-plate (index.md). A male and a female long-tailed widowbird above the grass, with their
tails to one scale. Lengths: Andersson 1982. The rest is our own drawing."""

import random

from _e1_09 import CODE, GRASS, beside, measure, sheet, tail_line, w, widowbird, words  # noqa: F401
from bhb.figlib import figure, tint

K = 0.118


def grass(c, x, y, h, rng, color):
    lean = rng.uniform(-0.35, 0.35)
    c.spline([(x, y), (x + 0.25 * lean, y + 0.6 * h), (x + lean, y + h)], color=color, width=rng.choice([0.6, 0.8, 1.0]))


def female(c, x, y, k):
    """A streaked brown female on a stem, looking to the left. (x, y) is the root of her tail."""

    def at(pts):
        return [(x + k * p, y + k * q) for p, q in pts]

    brown = tint("membrane", 0.3)
    c.polygon(at([(-0.6, 1.0), (4.6, -4.6), (6.0, -3.4), (0.8, 1.6)]), fill=brown, color="ink", width=0.6)
    c.spline(at([(0.8, 0.4), (-1.6, 5.0), (-5.0, 8.3), (-8.0, 8.2), (-8.6, 4.8), (-6.8, 0.8), (-3.2, -1.4)]), closed=True,
             fill=tint("membrane", 0.55), color="ink", width=0.7)
    c.spline(at([(0.9, 0.2), (-1.8, 4.6), (-5.2, 6.4), (-5.0, 3.2), (-2.4, 0.6)]), closed=True, fill=brown, color="ink", width=0.5)
    c.circle((x - 7.6 * k, y + 8.8 * k), 2.5 * k, color="ink", fill=tint("membrane", 0.55), width=0.7)
    c.polygon(at([(-9.6, 10.0), (-12.4, 8.4), (-9.7, 7.4)]), fill="white", color="ink", width=0.6)
    c.circle((x - 8.3 * k, y + 9.4 * k), 0.42 * k, color=None, fill="ink")
    for a, b in (((-7.6, 5.6), (-7.0, 3.6)), ((-6.6, 5.4), (-6.0, 3.2)), ((-7.2, 3.0), (-6.4, 1.4)), ((-5.8, 2.6), (-4.8, 0.8)),
                 ((-7.9, 10.6), (-6.2, 10.2)), ((-4.0, 5.2), (-2.8, 3.8)), ((-3.6, 3.6), (-2.2, 2.2))):
        c.segment(*at([a, b]), color="ink", width=0.6)
    for d in (-4.6, -3.4):
        c.path(at([(d, -0.9), (d - 0.4, -3.2)]), color="ink", width=0.9)


@figure("e1-09-opening-plate", size=(w(1), 8.6 / 2.54), aspect="equal",
        alt="A black bird with a pale shoulder patch flies low over the grass, and its tail hangs behind it like a long dark"
            " ribbon, several times as long as its body. A bracket marks the tail as 50 centimetres. Lower down a small"
            " streaked brown bird with a short tail sits on a grass stem, and a bracket marks its tail as 7 centimetres.")
def plate(c):
    sheet(c, 13.4, 8.6)
    rng = random.Random(9)
    c.polygon([(0, 0), (13.4, 0), (13.4, 1.5), (9.5, 1.75), (5, 1.55), (0, 1.8)], fill=tint("membrane", 0.86), color=None)
    c.spline([(0, 3.1), (3.5, 3.45), (7, 3.2), (10.5, 3.6), (13.4, 3.35)], color=tint("ink", 0.7), width=0.7)
    for i in range(120):
        grass(c, 0.15 + 13.1 * i / 119, rng.uniform(0.95, 1.35), rng.uniform(0.7, 1.5), rng, rng.choice([GRASS, tint("membrane", 0.35)]))
    root = (8.35, 5.95)
    widowbird(c, *root, K, 50, start=8, end=50)
    line = tail_line(50, 8, 50)
    side, near, far = ([(root[0] + K * p, root[1] + K * q) for p, q in beside(line, lambda u, o=o: -o)] for o in (5.0, 3.9, 6.1))
    c.path(side, color="ink", width=0.7)
    for i in (0, -1):
        c.segment(near[i], far[i], color="ink", width=0.7)
    words(c, 4.3, 6.35, "male, tail 50 cm")
    c.spline([(9.9, 0.9), (10.0, 2.0), (10.35, 3.0), (10.9, 3.75)], color=tint("membrane", 0.2), width=1.6)
    female(c, 10.75, 3.05, K)
    a, b = (10.75, 3.05), (10.75 + 5.3 * K, 3.05 - 4.0 * K)
    measure(c, (a[0] + 0.3, a[1] + 0.32), (b[0] + 0.3, b[1] + 0.32), tick=0.1)
    words(c, 12.2, 4.05, "tail 7 cm")
    words(c, 12.2, 4.5, "female,")
    for i in range(60):
        grass(c, 0.1 + 13.2 * i / 59, rng.uniform(-0.1, 0.3), rng.uniform(0.6, 1.1), rng, rng.choice([GRASS, tint("membrane", 0.2)]))
