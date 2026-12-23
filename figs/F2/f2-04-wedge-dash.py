"""F2, Chapter 4, fig:wedge-dash. A flat drawing stands for a shape in space. A plain line is a bond in the plane of
the paper, a solid wedge is a bond that comes toward you, and a hashed wedge is a bond that goes away. Methane drawn
this way shows its tetrahedron on a flat page."""

from _f2_04 import w  # noqa: F401
from bhb.figlib import figure


def hashed(c, p, q, n=5):
    import numpy as np
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    nrm = np.array([-d[1], d[0]])
    nrm = nrm / np.linalg.norm(nrm)
    for i in range(1, n + 1):
        t = i / (n + 1)
        half = 0.03 + 0.12 * t
        mid = p + t * d
        c.segment(tuple(mid - half * nrm), tuple(mid + half * nrm), color="ink", width=1.0)


def wedge(c, p, q, wide=0.16):
    import numpy as np
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    nrm = np.array([-d[1], d[0]])
    nrm = nrm / np.linalg.norm(nrm)
    c.polygon([tuple(p), tuple(q + wide * nrm), tuple(q - wide * nrm)], fill="ink", color="ink", width=0.5)


@figure("f2-04-wedge-dash", size=(w(0.95), 2.4),
        alt="Left, a key: a plain line labelled in the plane, a solid black triangle labelled toward you, and a line"
            " of growing hash marks labelled away from you. Right, methane drawn with these marks: a central carbon,"
            " C, with two plain bonds to hydrogens left and right, one solid wedge to a hydrogen below coming toward"
            " the reader, and one hashed wedge to a hydrogen above going back. The flat drawing stands for a"
            " tetrahedron.")
def wedge_dash(c):
    # the key
    c.segment((-4.0, 1.4), (-3.0, 1.4), color="ink", width=1.4)
    c.text((-3.0, 1.4), "in the plane", pos="right")
    wedge(c, (-4.0, 0.4), (-3.0, 0.4))
    c.text((-3.0, 0.4), "toward you", pos="right")
    hashed(c, (-4.0, -0.6), (-3.0, -0.6))
    c.text((-3.0, -0.6), "away from you", pos="right")

    # methane with wedges
    cc = (2.4, 0.2)
    c.text(cc, r"\mathrm{C}", pos="center")
    left = (cc[0] - 1.2, cc[1] + 0.2)
    right = (cc[0] + 1.2, cc[1] + 0.2)
    down = (cc[0] - 0.2, cc[1] - 1.05)
    up = (cc[0] + 0.3, cc[1] + 1.2)
    c.segment((cc[0] - 0.22, cc[1]), left, color="ink", width=1.4)
    c.segment((cc[0] + 0.22, cc[1]), right, color="ink", width=1.4)
    wedge(c, (cc[0] - 0.05, cc[1] - 0.2), down)
    hashed(c, (cc[0] + 0.05, cc[1] + 0.2), up)
    c.text(left, r"\mathrm{H}", pos="left")
    c.text(right, r"\mathrm{H}", pos="right")
    c.text(down, r"\mathrm{H}", pos="below")
    c.text(up, r"\mathrm{H}", pos="above")
    c.text((2.4, -1.8), "methane on a flat page", pos="below")
