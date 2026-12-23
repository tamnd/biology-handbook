"""F3, Chapter 1, fig:opening-plate. The two mirror forms of carvone, the molecule of spearmint and of caraway.

The same atoms are joined in the same order; the right form is the mirror image of the left. Drawn by hand as a
skeletal ring, since carvone is not in the small-molecule library.
"""

import math

import numpy as np

from _f3_01 import CODE, chain, double_bond, w  # noqa: F401
from bhb.figlib import figure, tint


def carvone(c, cx, cy, sign):
    """A carvone-like skeleton centred at (cx, cy); sign=-1 draws the mirror image."""
    R = 0.72
    angs = [90, 150, 210, 270, 330, 30]
    rel = [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in angs]
    V = [(cx + sign * rx, cy + ry) for rx, ry in rel]
    chain(c, V + [V[0]])                                   # the six-membered ring

    cen = np.array([cx, cy])                               # ring double bond, inner line toward the centre
    p, q = np.array(V[1]), np.array(V[2])
    pp, qq = p + 0.16 * (cen - p), q + 0.16 * (cen - q)
    pp, qq = pp + 0.18 * (qq - pp), qq - 0.18 * (qq - pp)
    c.segment(tuple(pp), tuple(qq), width=1.2)

    ox = (V[0][0], V[0][1] + 0.55)                         # the ketone oxygen, double bonded up from the top
    double_bond(c, V[0], ox, gap=0.09, shrink=0.12)
    c.text((ox[0], ox[1] + 0.12), "O", pos="above", math=False)

    b0 = V[3]                                              # the branch with its own double bond, from the bottom
    b1 = (b0[0], b0[1] - 0.5)
    c.segment(b0, b1, width=1.2)
    b2 = (b1[0] - sign * 0.5, b1[1] - 0.32)
    double_bond(c, b1, b2, gap=0.1, shrink=0.14)


@figure("f3-01-opening-plate", size=(w(1), 3.2),
        alt="Two drawings of the same molecule, carvone, set on the left and the right of a tall mirror line down"
            " the middle. Each drawing is a six-membered carbon ring with a double bond, one oxygen drawn as a"
            " double bond to the ring, and a small branch with its own double bond. The right drawing is the exact"
            " mirror image of the left: same ring, same atoms, same bonds, but turned over. Below the left molecule"
            " is a sprig of spearmint and the word spearmint. Below the right molecule is a cluster of caraway seeds"
            " and the word caraway. A small nose icon sits on the mirror line between them.")
def opening_plate(c):
    c.segment((0, -2.3), (0, 2.3), color="muted", width=0.8, dash="dashed")
    carvone(c, -2.2, 0.4, +1)
    carvone(c, 2.2, 0.4, -1)

    # a small nose on the mirror line
    c.arc((0, 0.2), 0.22, -60, 120, color="ink", width=1.0)
    c.text((0, -0.35), "nose", pos="center", size="footnotesize")

    # spearmint sprig (a leaf) on the left
    c.spline([(-2.7, -1.5), (-2.2, -1.1), (-1.7, -1.5), (-2.2, -1.9), (-2.7, -1.5)],
             closed=True, fill=tint("plastid", 0.5), color="ink", width=0.8)
    c.segment((-2.2, -1.9), (-2.2, -2.2), color="ink", width=0.8)
    c.text((-2.2, -2.5), "spearmint", pos="center", size="footnotesize")

    # caraway seeds (a cluster) on the right
    for dx, dy in [(-0.28, -1.5), (0.0, -1.35), (0.28, -1.5), (-0.14, -1.75), (0.14, -1.75)]:
        c.circle((2.2 + dx, dy), 0.12, fill=tint("energy", 0.4), color="ink", width=0.7)
    c.text((2.2, -2.2), "caraway", pos="center", size="footnotesize")
