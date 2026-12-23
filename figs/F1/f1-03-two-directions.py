"""F1, Chapter 3, fig:two-directions. Two independent estimates of the leaves on a tree, by the branches and by the
leaf area, meeting in the same band on a ratio scale.
"""

import math

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e4, 1e6


def _x(v):
    return 10.0 * (math.log10(v) - math.log10(LO)) / (math.log10(HI) - math.log10(LO))


@figure("f1-03-two-directions", size=(w(0.85), 2.4), aspect="auto",
        alt="A central vertical band on a logarithmic scale of leaves, around 100000. From the left, an arrow"
            " labelled by the branches, 1 times ten to the fifth, points into the band. From the right, an arrow"
            " labelled by the leaf area, 6 times ten to the fourth, points into the same band. The two arrows meet"
            " inside the band, showing two independent estimates agreeing to within a factor of two.")
def two_directions(c):
    c.segment((_x(LO), 0), (_x(HI), 0), color="ink", width=0.9)
    for n in (4, 5, 6):
        v = 10.0 ** n
        c.tick((_x(v), 0), (0, -1), length=6, color="ink")
        c.text((_x(v), -0.15), "$10^{%d}$" % n, pos="below", size="footnotesize")
    # the band where the two routes agree
    c.region([(_x(5e4), -0.4), (_x(1.3e5), -0.4), (_x(1.3e5), 1.5), (_x(5e4), 1.5)], color="accent")
    c.text((_x(8e4), 1.75), "they agree here", pos="center", size="footnotesize", color="accent")
    # route one, from the left
    c.arrow((_x(1.2e4), 1.0), (_x(1e5), 1.0), color="ink", width=0.7)
    c.text((_x(1.2e4), 1.25), "by the branches  $1\\times10^{5}$", pos="right", size="footnotesize")
    # route two, from the right
    c.arrow((_x(8e5), 0.4), (_x(6e4), 0.4), color="ink", width=0.7)
    c.text((_x(8e5), 0.65), "by the leaf area  $6\\times10^{4}$", pos="left", size="footnotesize")
