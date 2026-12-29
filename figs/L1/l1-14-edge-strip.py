"""L1, Chapter 14, fig:l1-14-edge-strip. A new edge of a forest in four steps. Not to scale."""

import math

from _l1_14 import CODE, LEAF, SOIL, bare, bend, slab, sun, tall, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of the mechanism
XS = (1.5, 3.9, 6.3, 8.7, 11.1, 13.5, 15.9, 18.3)
HS = (8.2, 7.8, 8.4, 8.0, 8.3, 7.9, 8.2, 8.0)


def ground(c, name):
    c.view(0, 20, -0.9, 9.4)
    slab(c, 0, 20, -0.9, 0, SOIL, edge=None)
    c.segment((0, 0), (20, 0), color="ink", width=0.9)
    c.caption = name


def fallen(c, x, y):
    c.polygon([(x, y + 0.18), (x + 5.2, y + 0.3), (x + 5.2, y + 0.55), (x, y + 0.68)], fill=tint("membrane", 0.4), color="ink",
              width=0.6)
    for q, u in ((-0.35, 0.9), (-0.5, 0.45), (-0.3, 0.1)):
        c.path([(x, y + 0.42), (x + q, y + u)], color="ink", width=0.8)
    for q, u in ((1.3, 1.1), (1.5, 0.1), (0.9, 1.3)):
        c.path([(x + 5.1, y + 0.42), (x + 5.1 + q, y + u)], color="ink", width=0.8)


def climber(c, x, h):
    c.spline([(x + 0.32 * math.sin(2.3 * k), h * k / 9) for k in range(10)], color=LEAF, width=1.3)
    for k in range(1, 9):
        c.circle((x + 0.32 * math.sin(2.3 * k) + 0.18 * (-1) ** k, h * k / 9 + 0.1), 0.17, fill=LEAF, color=None)


@figure("l1-14-edge-strip", size=(w(1), 3.5), panels=4, cols=2, aspect="equal",
        alt="Four panels, each a cut through the forest from the side. Panel a, before the cut: a closed row of "
            "tall trees of like height. Panel b, the cut: the trees on the right are gone, and two arrows, one "
            "for sun and one for wind, enter from the right. Panel c, deaths: near the edge one tree lies on the "
            "ground and one stands without leaves, while the trees on the left are whole. Panel d, years later: "
            "small slender trees and climbing plants fill the part near the edge, and tall trees remain on the "
            "left.")
def edge_strip(a, b, c, d):
    ground(a, "before the cut")
    for x, h in zip(XS, HS):
        tall(a, x, 0, h, 0.16)
    ground(b, "the cut")
    for x, h in zip(XS[:5], HS):
        tall(b, x, 0, h, 0.16)
    b.arrow((16.6, 7.6), (12.7, 5.0), color="accent", width=1.4)
    b.arrow((18.4, 2.6), (12.7, 2.6), color="accent", width=1.4)
    words(b, 16.8, 8.0, "sun", pos="right", gap=1)
    words(b, 15.6, 2.6, "wind", pos="above", gap=2)
    ground(c, "deaths near the edge")
    for x, h in zip(XS[:3], HS):
        tall(c, x, 0, h, 0.16)
    bare(c, 8.6, 0, 7.6)
    fallen(c, 11.2, 0)
    ground(d, "years later")
    for x, h in zip(XS[:3], HS):
        tall(d, x, 0, h, 0.16)
    for x, h in ((8.0, 4.6), (8.9, 5.4), (9.8, 4.2), (10.6, 5.1), (11.5, 4.4), (12.3, 3.8)):
        tall(d, x, 0, h, 0.1, fill=tint("plastid", 0.65))
    climber(d, 7.0, 5.2)
    climber(d, 13.2, 3.6)
