"""F2, Chapter 3, fig:chapter-map. The path of the chapter: five stops, from why a bond forms to the energy it holds."""

import math

from _f2_03 import w
from _f2_kit import chapter_map as stops
from bhb.figlib import figure


def dip(c, color):
    c.spline([(-0.9 + 0.09 * i, 0.35 - 0.9 * math.exp(-((i / 10 - 1) * 2.4) ** 2)) for i in range(21)], width=0.9)
    for x in (-0.6, 0.6):
        c.point((x, 0.5), r=2.0)
        c.arrow((x * 0.8, 0.62), (x * 0.25, 0.62), width=0.7)


def pair(c, r0=0.4, r1=0.4, x=0.6):
    c.circle((-x, 0), r0, width=0.8)
    c.circle((x, 0), r1, width=0.8)


def give(c, color):
    pair(c)
    c.point((-0.32, 0.55), r=1.6)
    c.arrow((-0.2, 0.55), (0.45, 0.55), width=0.8)


def share(c, color):
    pair(c, x=0.58)
    for y in (-0.14, 0.14):
        c.point((0, y), r=1.5)


def unequal(c, color):
    pair(c, 0.34, 0.5, x=0.6)
    for y in (-0.14, 0.14):
        c.point((0.0, y), r=1.5)


def cost(c, color):
    for x in (-0.55, 0.55):
        c.circle((x, -0.2), 0.3, width=0.8)
        c.arrow((x * 1.55, -0.2), (x * 1.95, -0.2), width=0.7)
    c.arrow((0, -0.75), (0, 0.85), color="accent", width=1.0)


@figure("f2-03-chapter-map", size=(w(1), 1.6),
        alt="A path with five stops, left to right. Why atoms join, two atoms moving together into a dip. Giving and"
            " taking, one atom handing a dot to another. Sharing, two atoms with a shared pair of dots between them."
            " Sharing that is not equal, a shared pair pulled closer to one atom. The cost of breaking, a bond being"
            " pulled apart with an upward energy arrow. The last stop is drawn a little larger.")
def chapter_map(c):
    stops(c, [(r"Why atoms\\join", dip), (r"Giving and\\taking", give), ("Sharing", share),
              (r"Sharing that\\is not equal", unequal), (r"The cost of\\breaking", cost)], r=0.4)
