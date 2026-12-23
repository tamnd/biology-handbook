"""F3, Chapter 5, fig:opening-plate. The two mirror forms of carvone, with spearmint and caraway beside them.

Both molecules have the same atoms joined in the same order. They differ only at one carbon, the stereocentre, where
the group on the wedge points toward the reader in one form and the drawing of the other is its mirror image. One form
smells of spearmint, the other of caraway (Friedman and Miller 1971).
"""

import math

from _f3_05 import hashed, w, wedge  # noqa: F401
from bhb.figlib import figure

R = 0.62                                 # the circumradius of the ring, in bond lengths


def ring_vertices(ox, flip):
    """The six corners of the carvone ring, centred at (ox, 0.2), mirrored left to right when flip is -1."""
    pts = []
    for a in (90, 30, -30, -90, -150, 150):
        x = ox + flip * R * math.cos(math.radians(a))
        y = 0.25 + R * math.sin(math.radians(a))
        pts.append((x, y))
    return pts                           # C1 top, then C2, C3, C4, C5 (lower left), C6


def carvone(c, ox, flip):
    v = ring_vertices(ox, flip)
    c1, c2, c3, c4, c5, c6 = v
    # the ring, with the C2=C3 double bond
    order = [(c1, c2), (c3, c4), (c4, c5), (c5, c6), (c6, c1)]
    for a, b in order:
        c.segment(a, b, color="ink", width=1.3)
    # double bond C2=C3, a short inner line
    for s in (0.0, 0.12):
        c.segment((c2[0] - flip * s, c2[1] - s), (c3[0] - flip * s, c3[1] + s), color="ink", width=1.1)
    # the ketone C1=O, up
    o = (c1[0], c1[1] + 0.62)
    for s in (-0.06, 0.06):
        c.segment((c1[0] + s, c1[1]), (o[0] + s, o[1]), color="ink", width=1.1)
    c.text(o, r"\mathrm{O}", pos="above", math=True)
    # the methyl on C2, outward
    m = (c2[0] + flip * 0.6, c2[1] + 0.18)
    c.segment(c2, m, color="ink", width=1.3)
    # the isopropenyl group on the stereocentre C5, on a wedge (toward the reader)
    iso = (c5[0] - flip * 0.1, c5[1] - 0.66)
    wedge(c, c5, iso)
    c.circle(c5, 0.07, fill="accent", color="accent", width=0.8)
    a = (iso[0] - flip * 0.52, iso[1] - 0.2)      # =CH2
    b = (iso[0] + flip * 0.0, iso[1] - 0.6)       # CH3
    for s in (0.0, 0.1):
        c.segment((iso[0] + flip * s, iso[1]), (a[0] + flip * s, a[1]), color="ink", width=1.1)
    c.segment(iso, b, color="ink", width=1.3)


@figure("f3-05-opening-plate", size=(w(1), 3.1),
        alt="Two skeletal drawings of carvone, one on each side of a vertical dashed line marked mirror. Each is a"
            " six-membered ring with a double bond, a carbon-oxygen double bond at the top, a methyl group, and a"
            " branched group hanging below on a solid wedge. The right drawing is the left drawing flipped left to"
            " right, so the wedge group points the other way. A red dot marks the one carbon where the two differ,"
            " the stereocentre. Under the left drawing the word spearmint, under the right the word caraway.")
def opening_plate(c):
    carvone(c, -1.75, +1)
    carvone(c, +1.75, -1)
    # the mirror
    c.segment((0, -1.15), (0, 1.3), color="muted", width=1.0, dash="dashed")
    c.text((0, 1.5), "mirror", pos="above")
    c.text((-1.75, -1.5), "spearmint", pos="below")
    c.text((1.75, -1.5), "caraway", pos="below")
    c.text((0, -1.95), "same atoms, same order, opposite hands", pos="below")
