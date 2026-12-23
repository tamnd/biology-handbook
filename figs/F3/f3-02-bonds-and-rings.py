"""F3, Chapter 2, fig:bonds-and-rings. Four skeletal drawings that add a double bond, a ring, and the ring of
benzene. A second line between two carbons is a double bond; a closed figure is a ring; the circle inside a
six-membered ring is the shared electrons of benzene. Drawn by hand in units of one bond.
"""

import math

from _f3_02 import double, w  # noqa: F401
from bhb.figlib import figure


def hexagon(cx, cy, r):
    return [(cx + r * math.sin(math.radians(a)), cy + r * math.cos(math.radians(a))) for a in range(0, 360, 60)]


@figure("f3-02-bonds-and-rings", size=(w(1), 2.5),
        alt="Four skeletal drawings in a row. First, ethene: two carbons joined by a double line, a double bond,"
            " labelled C2H4. Second, cyclohexane: a six-sided ring of single lines, labelled C6H12. Third, benzene: a"
            " six-sided ring with a circle drawn inside it for the shared electrons, labelled C6H6. Fourth, acetone:"
            " a short chain with a double line from the middle carbon up to an oxygen, a carbon-oxygen double bond,"
            " labelled C3H6O.")
def bonds_and_rings(c):
    xs = [0.0, 2.4, 4.9, 7.4]
    # ethene: a double bond
    a, b = (xs[0] - 0.6, 0.0), (xs[0] + 0.6, 0.0)
    double(c, a, b)
    c.point(a, r=1.6)
    c.point(b, r=1.6)
    c.label((xs[0], -1.2), r"\mathrm{C_2H_4}", pos="below", size="footnotesize")
    c.text((xs[0], 0.6), "double bond", pos="above", size="footnotesize")
    # cyclohexane: a ring
    ring = hexagon(xs[1], 0.0, 0.9)
    c.polygon(ring, color="ink", width=1.4)
    c.label((xs[1], -1.2), r"\mathrm{C_6H_{12}}", pos="below", size="footnotesize")
    c.text((xs[1], 1.05), "a ring", pos="above", size="footnotesize")
    # benzene: a ring with the circle of shared electrons
    ring = hexagon(xs[2], 0.0, 0.9)
    c.polygon(ring, color="ink", width=1.4)
    c.circle((xs[2], 0.0), 0.5, color="ink", width=1.1)
    c.label((xs[2], -1.2), r"\mathrm{C_6H_6}", pos="below", size="footnotesize")
    c.text((xs[2], 1.05), "benzene", pos="above", size="footnotesize")
    # acetone: a carbonyl
    c1 = (xs[3] - 0.75, -0.4)
    c2 = (xs[3], 0.0)
    c3 = (xs[3] + 0.75, -0.4)
    o = (xs[3], 0.95)
    c.segment(c1, c2, color="ink", width=1.4)
    c.segment(c2, c3, color="ink", width=1.4)
    double(c, c2, o)
    c.label(o, r"\mathrm{O}", pos="above")
    c.label((xs[3], -1.2), r"\mathrm{C_3H_6O}", pos="below", size="footnotesize")
    c.text((xs[3] + 0.2, 0.55), "C=O", pos="right", size="footnotesize", math=True)
