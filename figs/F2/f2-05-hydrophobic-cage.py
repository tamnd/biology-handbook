"""F2, Chapter 5, fig:hydrophobic-cage. Oil spread into many droplets, each caged by ordered water (left), gathers
into one bead that cages far less water, freeing the rest (right). The water drives the gathering."""

import math

import numpy as np

from _f2_05 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint

OIL = "membrane"   # the ochre of the biology kit, for oily things


def oil_drop(c, at, r):
    c.circle(at, r, fill=tint(OIL, 0.4), color=OIL, width=1.0)


def cage(c, at, r, n):
    for k in range(n):
        a = 2 * math.pi * k / n
        p = (at[0] + (r + 0.18) * math.cos(a), at[1] + (r + 0.18) * math.sin(a))
        c.circle(p, 0.07, fill=tint(WATER, 0.45), color=WATER, width=0.3)


def loose_water(c, box, rng, n):
    x0, x1, y0, y1 = box
    for _ in range(n):
        c.circle((rng.uniform(x0, x1), rng.uniform(y0, y1)), 0.07,
                 fill=tint(WATER, 0.6), color=WATER, width=0.3)


@figure("f2-05-hydrophobic-cage", size=(w(0.95), 2.6), aspect="auto",
        alt="On the left, oil spread into many small droplets in water, each wrapped in a tidy cage of ordered water"
            " molecules, giving a large total cage surface. On the right, the same oil gathered into one large bead"
            " wrapped in a much smaller cage, with the freed water drawn loose and random around it. An arrow from"
            " left to right is marked water freed.")
def hydrophobic_cage(c):
    rng = np.random.default_rng(5)
    # left: many small droplets, each caged
    centres = [(0.9, 2.6), (2.1, 3.0), (1.3, 1.3), (2.5, 1.6), (0.8, 0.4)]
    for cen in centres:
        oil_drop(c, cen, 0.28)
        cage(c, cen, 0.28, 10)
    c.text((1.6, -0.3), "many droplets, much caged water", pos="below", size="footnotesize", color="mutedtext")

    # arrow
    c.arrow((3.4, 1.7), (5.1, 1.7), color="accent", width=1.4)
    c.text((4.25, 2.0), "water freed", pos="above", size="footnotesize", color="accent")

    # right: one bead, small cage, loose water around
    big = (7.4, 1.7)
    loose_water(c, (5.7, 9.1, 0.2, 3.3), rng, 70)
    oil_drop(c, big, 0.72)
    cage(c, big, 0.72, 18)
    c.text((7.4, -0.3), "one bead, little caged water", pos="below", size="footnotesize", color="mutedtext")
