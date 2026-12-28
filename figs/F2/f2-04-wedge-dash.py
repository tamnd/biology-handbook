"""F2, Chapter 4, fig:wedge-dash. A flat drawing stands for a shape in space. A plain line is a bond in the plane of
the paper, a solid wedge is a bond that comes toward you, and a hashed wedge is a bond that goes away. Methane drawn
this way shows its tetrahedron on a flat page."""

import numpy as np

from _f2_04 import w
from bhb.figlib import figure


def frame(p, q):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    return p, d, np.array([-d[1], d[0]]) / np.linalg.norm(d)


def hashed(c, p, q, n=7, wide=0.075):
    p, d, nrm = frame(p, q)
    for i in range(1, n + 1):
        t = i / n
        c.segment(p + t * d - wide * t * nrm, p + t * d + wide * t * nrm, color="ink", width=1.0)


def wedge(c, p, q, wide=0.075):
    p, d, nrm = frame(p, q)
    c.polygon([p, p + d + wide * nrm, p + d - wide * nrm], fill="ink", color="ink", width=0.5)


@figure("f2-04-wedge-dash", size=(w(0.95), 2.0),
        alt="On the left, a legend: a plain line labelled in the plane, a solid black triangle labelled toward you,"
            " and a row of growing hash marks labelled away from you. On the right, methane drawn with these marks: a"
            " central carbon C with two plain bonds to hydrogens left and right, one solid wedge to a hydrogen below"
            " coming toward the reader, and one hashed wedge to a hydrogen above going back. A label reads methane on"
            " a flat page.")
def wedge_dash(c):
    # the key
    c.segment((0.0, 0.5), (0.6, 0.5), color="ink", width=1.4)
    wedge(c, (0.0, 0.1), (0.6, 0.1))
    hashed(c, (0.0, -0.3), (0.6, -0.3))
    for y, words in ((0.5, "in the plane"), (0.1, "toward you"), (-0.3, "away from you")):
        c.text((0.7, y), words, pos="right")
    # methane with wedges
    x, y = 3.4, 0.1
    c.text((x, y), r"\mathrm{C}", math=True)
    left, right, down, up = (x - 0.62, y + 0.12), (x + 0.62, y + 0.12), (x - 0.14, y - 0.6), (x + 0.14, y + 0.62)
    c.segment((x - 0.1, y + 0.02), left, color="ink", width=1.4)
    c.segment((x + 0.1, y + 0.02), right, color="ink", width=1.4)
    wedge(c, (x - 0.03, y - 0.1), down)
    hashed(c, (x + 0.03, y + 0.1), up)
    for p, pos in ((left, "left"), (right, "right"), (down, "below"), (up, "above")):
        c.text(p, r"\mathrm{H}", pos=pos, math=True)
    c.text((x, -0.85), "methane on a flat page", pos="below")
