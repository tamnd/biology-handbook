"""F2, Chapter 4, fig:balloons. Electron pairs around an atom keep as far apart as they can, like balloons tied at a
knot. Two pairs point straight apart, three make a flat triangle, four make a tetrahedron."""

import math

from _f2_04 import w
from bhb.figlib import figure, tint


def balloon(c, centre, deg, long=0.32, wide=0.2, reach=0.68, k=0.7):
    """A balloon on a string: its middle at `reach` from the knot, in the direction deg."""
    ux, uy = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    x, y = centre[0] + reach * ux, centre[1] + reach * uy
    ring = [(long * math.cos(t), wide * math.sin(t) * (1 + 0.18 * math.cos(t)))
            for t in (2 * math.pi * i / 40 for i in range(40))]
    c.segment(centre, (x - long * ux, y - long * uy), color="ink", width=0.9)
    c.spline([(x + a * ux - b * uy, y + a * uy + b * ux) for a, b in ring], closed=True, color="ink", width=0.9,
             fill=tint("accent", k))


@figure("f2-04-balloons", size=(w(0.95), 2.2),
        alt="Three groups of balloons tied at a central knot. Left, two balloons point in opposite directions, in a"
            " straight line, marked 180 degrees and labelled linear. Middle, three balloons spread in a flat"
            " triangle, 120 degrees apart, labelled trigonal planar. Right, four balloons point to the corners of a"
            " tetrahedron, 109.5 degrees apart, labelled tetrahedral.")
def balloons(c):
    groups = [
        (0.5, [90, 270], "2 pairs", "linear", "180°"),
        (2.3, [90, 210, 330], "3 pairs", "trigonal planar", "120°"),
        (4.2, [90, 200, 340], "4 pairs", "tetrahedral", "109.5°"),
    ]
    for cx, angles, pairs, shape, ang in groups:
        centre = (cx, 0.0)
        for a in angles:
            balloon(c, centre, a)
        if len(angles) < len(pairs) and pairs[0] == "4":      # the fourth one comes towards the reader
            balloon(c, centre, 262, long=0.3, wide=0.27, reach=0.42, k=0.5)
        c.circle(centre, 0.05, fill="ink", color="ink", width=0.8)
        c.text((cx, -1.15), pairs)
        c.text((cx, -1.33), shape)
        c.text((cx, -1.51), ang)
