"""L1, Chapter 14, fig:l1-14-opening-plate. The rope bridge for gibbons over a landslide on Hainan Island. The units are metres; the ape is drawn larger than its scale."""

import math

from _l1_14 import CODE, GREEN, LEAF, SOIL, bend, oval, slab, tall, turned, w, words  # noqa: F401
from bhb.figlib import figure, tint


def ape(c, x, y, s):
    """A male gibbon that hangs from (x, y) by its right arm. s is the length of an arm."""
    dark = tint("ink", 0.15)

    def at(pts):
        return turned(pts, x, y, s)
    c.path(at([(0.0, 0.0), (0.06, -0.5), (0.0, -1.0)]), color=dark, width=3.0)
    c.path(at([(0.06, -1.02), (0.42, -0.72), (0.86, -0.42)]), color=dark, width=3.0)
    c.path(at([(-0.04, -1.55), (0.3, -1.62), (0.22, -1.98)]), color=dark, width=3.0)
    c.path(at([(-0.1, -1.58), (-0.22, -1.9), (-0.5, -2.02)]), color=dark, width=3.0)
    c.spline(at(oval(-0.04, -1.28, 0.21, 0.4, -6)), color=dark, width=0.8, closed=True, fill=dark)
    c.circle(at([(0.16, -0.82)])[0], 0.17 * s, color=dark, fill=dark)
    c.spline(at([(0.17, -0.78), (0.24, -0.72), (0.31, -0.78), (0.3, -0.9), (0.2, -0.92)]), color=None, closed=True,
             fill=tint("membrane", 0.6))


def sag(x):
    return 15.0 - 0.9 * (1 - (x / 7.6) ** 2)


@figure("l1-14-opening-plate", size=(w(1), 3.5), aspect="equal",
        alt="A slope covered with forest, seen from the side. A bare gully cuts the forest in two. On each side "
            "of the gully stand tall trees. Two ropes, one above the other, run from the trees on the left to the"
            " trees on the right across the gap. A small ape hangs by its long arms from the upper rope, halfway "
            "across. Small young plants grow on the bare ground below. A bar marks 15.8 metres, the length of the"
            " bridge.")
def opening_plate(c):
    left = [(-16.0, 9.0), (-12.0, 8.2), (-8.6, 7.4), (-7.5, 6.7)]
    gully = [(-6.8, 4.6), (-4.8, 2.6), (-1.0, 1.6), (2.6, 1.9), (5.4, 3.0), (7.0, 4.7)]
    right = [(7.5, 6.3), (9.0, 6.7), (12.5, 6.2), (16.0, 5.6)]
    c.view(-16.0, 16.0, 0.0, 21.0)
    for x, y, h in ((-14.6, 8.6, 9.5), (-11.8, 8.0, 11.2), (11.6, 6.2, 12.2), (14.6, 5.7, 11.0)):
        tall(c, x, y, h, 0.19, fill=tint("plastid", 0.6))
    tall(c, -8.2, 6.8, 12.0, 0.15)
    tall(c, 8.2, 6.3, 12.5, 0.15)
    c.polygon(left + gully + right + [(16.0, 0.0), (-16.0, 0.0)], fill=SOIL, color=None)
    c.path(left, color="ink", width=1.0)
    c.path(gully, color="ink", width=1.0)
    c.path(right, color="ink", width=1.0)
    c.path([left[-1], gully[0]], color="ink", width=1.0)
    c.path([gully[-1], right[0]], color="ink", width=1.0)
    for x, y, r in ((-5.2, 2.3, 0.4), (-3.4, 1.5, 0.55), (0.4, 0.9, 0.5), (3.6, 1.5, 0.45), (5.4, 2.2, 0.4), (-1.4, 0.7, 0.35)):
        c.spline(oval(x, y, r, 0.65 * r, 15), color="ink", width=0.5, closed=True, fill=tint("ink", 0.75))
    for x, y in ((-4.4, 2.5), (-2.4, 1.95), (1.4, 1.8), (4.4, 2.6), (-0.4, 1.65), (2.9, 2.05)):
        for lean in (-0.5, 0.0, 0.5):
            c.spline(bend((x, y), (x + 0.3 * lean, y + 0.8), (x + lean, y + 1.2 - 0.3 * abs(lean)), 5), color=LEAF, width=1.0)
    for drop in (0.0, 1.5):
        c.path([(x, sag(x) - drop) for x in (-8.2 + 16.4 * k / 40 for k in range(41))], color="ink", width=1.1)
    ape(c, 0.0, sag(0.0) - 0.05, 2.1)
    y = 7.9
    c.path([(-7.88, y), (7.88, y)], color="ink", width=0.9, arrow="<->")
    words(c, 3.6, y, "15.8 m", pos="above")
