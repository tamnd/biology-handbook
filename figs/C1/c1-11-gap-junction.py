"""C1, Chapter 11, fig:gap-junction. A connexon seen from above, and two connexons facing across the gap to make one
tunnel between the insides of two cells. One drawn unit is one nanometre, so the pore is to scale. A drawing of our
own.

Numbers [maeda2009]: the pore mouth is about 4 nm and narrows to about 1.4 nm. The size limit is about 1 kDa
[alberts2023]."""

import numpy as np

from _c1_11 import MEMBRANE, PORE, SMALL, small_molecule

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

CODE = "C1"

MOUTH, NARROW = 4.0, 1.4      # the pore mouth and its narrowest point, in nanometres [maeda2009]
assert MOUTH == 4.0 and NARROW == 1.4


def _halfwidth(y):
    """Half the tunnel width at height y: the mouth at the ends, narrowing to the middle."""
    return NARROW / 2 + (MOUTH / 2 - NARROW / 2) * (abs(y) / 12.0)


@figure("c1-11-gap-junction", size=(4.45, 2.75), panels=2, ratios=(1.0, 1.1),
        alt="Left, six connexin proteins seen from above, arranged in a ring around a central pore: a connexon. "
            "Right, two connexons seen from the side, facing across a small gap, their pores lined up into one tunnel "
            "that runs from the inside of the upper cell to the inside of the lower cell. A small molecule passes "
            "through; a large folded protein is too wide and stays. A double arrow marks the narrowest point as 1.4 "
            "nanometres and the mouth as 4 nanometres.")
def gap_junction(top, side):
    _from_above(top)
    _from_side(side)


def _from_above(c):
    inner, outer = MOUTH / 2, 6.0
    for k in range(6):
        a0, a1 = np.radians(60 * k + 4), np.radians(60 * (k + 1) - 4)
        pts = [(inner * np.cos(a0), inner * np.sin(a0)), (outer * np.cos(a0), outer * np.sin(a0)),
               (outer * np.cos(a1), outer * np.sin(a1)), (inner * np.cos(a1), inner * np.sin(a1))]
        c.polygon(pts, fill=tint(PORE, 0.5), color=PORE, width=1.0)
    c.text((0, -9.0), r"\text{six connexins}", pos="below", color="ink")
    ph.dimension(c, (-inner, 0), (inner, 0), r"4\ \mathrm{nm}", offset=0.0, color="accent")


def _from_side(c):
    ys = np.linspace(-12, 12, 40)
    left = [(-_halfwidth(y), y) for y in ys]
    right = [(_halfwidth(y), y) for y in ys]
    c.polygon([(-7, -12)] + left + [(-7, 12)], fill=tint(PORE, 0.5), color=PORE, width=1.0)   # left connexon wall
    c.polygon([(7, -12)] + right + [(7, 12)], fill=tint(PORE, 0.5), color=PORE, width=1.0)    # right connexon wall
    # the two cell membranes, around the connexons, with a small gap between them
    for y0, y1 in ((2, 7), (-7, -2)):
        for xa, xb in ((-18, -7), (7, 18)):
            c.polygon([(xa, y0), (xb, y0), (xb, y1), (xa, y1)], fill=tint(MEMBRANE, 0.6), color=MEMBRANE, width=0.8)
    c.text((-18, 10), r"\text{inside}", pos="right", color="mutedtext")
    c.text((-18, -10), r"\text{inside}", pos="right", color="mutedtext")
    # a small molecule passes the narrow point; a large folded protein is too wide and stays above
    small_molecule(c, (0, 0), r=NARROW / 2 - 0.1, color=SMALL)
    c.arrow((0, 10.5), (0, -10.5), color=SMALL, width=1.0)
    c.spline([(-3, 13), (-1, 16), (2, 15), (3, 12), (0.5, 11), (-3, 13)], color="protein",
             width=1.0, closed=True, fill=tint("protein", 0.4))
    c.text((4.5, 14), r"\text{too wide}", pos="right", color="protein")
    ph.dimension(c, (-NARROW / 2, 0), (NARROW / 2, 0), r"1.4\ \mathrm{nm}", offset=4.5, color="accent")
