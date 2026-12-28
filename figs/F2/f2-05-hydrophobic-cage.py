"""F2, Chapter 5, fig:hydrophobic-cage. Oil spread into many droplets, each caged by ordered water (left), gathers
into one bead that cages far less water, freeing the rest (right). The water drives the gathering."""

import math

from _f2_05 import CODE, WATER, cage, w
from bhb.figlib import figure, tint

import numpy as np

OIL = "membrane"   # the ochre of the biology kit, for oily things


def oil_drop(c, at, r):
    c.circle(at, r, fill=tint(OIL, 0.4), color=OIL, width=1.0)


@figure("f2-05-hydrophobic-cage", size=(w(0.95), 2.2),
        alt="On the left, oil spread into many small droplets in water, each droplet wrapped in a tidy cage of"
            " ordered water molecules, with a large total cage surface. On the right, the same oil gathered into one"
            " large bead, wrapped in a much smaller cage, with the freed water molecules drawn loosely and randomly"
            " around it. An arrow from left to right is marked water freed.")
def hydrophobic_cage(c):
    # left: five droplets, each in a cage of 14 waters
    for at in ((0.25, 0.3), (0.78, 0.42), (0.3, 0.88), (0.85, 1.0), (1.36, 0.72)):
        oil_drop(c, at, 0.17)
        cage(c, at, 0.17, 14)
    c.text((0.8, -0.08), "many droplets, much caged water", pos="below")
    c.arrow((1.85, 0.68), (2.85, 0.68), color="accent", width=1.4)
    c.text((2.35, 0.72), "water freed", pos="above", color="accent")
    # right: the same oil in one bead; its cage has 25 waters, and the other 45 are free
    big, rng, free = (3.9, 0.66), np.random.default_rng(5), []
    oil_drop(c, big, 0.36)
    cage(c, big, 0.36, 25)
    while len(free) < 45:
        p = (rng.uniform(3.0, 4.8), rng.uniform(0.0, 1.32))
        if math.dist(p, big) > 0.55 and all(math.dist(p, q) > 0.1 for q in free):
            free.append(p)
            c.circle(p, 0.035, fill=tint(WATER, 0.6), color=WATER, width=0.3)
    c.text((3.9, -0.08), "one bead, little caged water", pos="below")
