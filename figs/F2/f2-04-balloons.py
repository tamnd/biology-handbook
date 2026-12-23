"""F2, Chapter 4, fig:balloons. Electron pairs around an atom keep as far apart as they can, like balloons tied at a
knot. Two pairs point straight apart, three make a flat triangle, four make a tetrahedron."""

import math

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure


def balloon(c, centre, angle_deg, length=1.0, r=0.34):
    a = math.radians(angle_deg)
    tip = (centre[0] + length * math.cos(a), centre[1] + length * math.sin(a))
    end = (centre[0] + (length + r) * math.cos(a), centre[1] + (length + r) * math.sin(a))
    c.segment(centre, tip, color="ink", width=0.8)
    c.circle(end, r, fill="accent", color="accent", width=1.0)
    return end


@figure("f2-04-balloons", size=(w(1), 2.4),
        alt="Three groups of balloons tied at a central knot. Left, two balloons point in opposite directions, in a"
            " straight line, marked 180 degrees and labelled linear. Middle, three balloons spread in a flat"
            " triangle, 120 degrees apart, labelled trigonal planar. Right, four balloons point to the corners of a"
            " tetrahedron, 109.5 degrees apart, labelled tetrahedral.")
def balloons(c):
    groups = [
        (0.0, [90, 270], "2 pairs", "linear", "180°"),
        (4.0, [90, 210, 330], "3 pairs", "trigonal planar", "120°"),
        (8.0, [55, 125, 235, 305], "4 pairs", "tetrahedral", "109.5°"),
    ]
    for cx, angles, pairs, shape, ang in groups:
        centre = (cx, 0.0)
        c.circle(centre, 0.08, fill="ink", color="ink", width=0.8)
        for a in angles:
            balloon(c, centre, a)
        c.text((cx, -1.75), pairs, pos="center")
        c.text((cx, -2.2), shape, pos="center")
        c.text((cx, 1.95), ang, pos="center")
