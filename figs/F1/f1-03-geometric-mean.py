"""F1, Chapter 3, fig:geometric-mean. On a ratio scale the geometric mean sits in the true middle of a bracket, while
the ordinary average is pulled towards the high end.
"""

import math

from _f1_03 import CODE, w  # noqa: F401
from math import log2

from bhb.figlib import figure


def _x(v):
    """The place of v on the scale by ratio, in inches: a factor of two is 1.35 in."""
    return 1.35 * log2(v / 20)


@figure("f1-03-geometric-mean", size=(w(0.85), 1.9), aspect="equal",
        alt="A scale drawn by ratio, so equal spacings are equal factors, marked at 20, 40 and 80. A band runs from"
            " the low at 20 to the high at 80. The geometric mean, 40, sits exactly in the middle of the band, with a"
            " factor of two to each side marked by equal arrows. The ordinary average, 50, is marked to the right of"
            " 40, nearer the high end, labelled pulled towards the high.")
def geometric_mean(c):
    c.segment((-0.6, 0), (3.3, 0), color="ink", width=0.9)
    for v in (20, 40, 80):
        c.tick((_x(v), 0), (0, -1), length=6, color="ink")
        c.text((_x(v), -0.08), str(v), pos="below", size="footnotesize")
    c.region([(0, 0), (2.7, 0), (2.7, 0.45), (0, 0.45)], color="accent")
    # the geometric mean, the true middle, and the ordinary average, pulled towards the high
    c.point((_x(40), 0.22), color="accent", r=2.8)
    c.arrow((_x(40), 0.72), (_x(40), 0.3), color="accent", width=0.7)
    c.text((_x(40) + 0.1, 0.83), "\\strut geometric mean $40$", pos="left", size="footnotesize", color="accent", gap=0)
    c.point((_x(50), 0.22), color="ink", r=2.4, hollow=True)
    c.arrow((_x(50), 0.72), (_x(50), 0.3), color="muted", width=0.7)
    c.text((_x(50) - 0.1, 1.0), "\\strut average $50$:", pos="right", size="footnotesize", gap=0)
    c.text((_x(50) - 0.1, 0.83), "\\strut pulled towards the high", pos="right", size="footnotesize", gap=0)
    # the equal factors of two, drawn as equal arrows
    for a, b in ((40, 20), (40, 80)):
        s = 1 if b > a else -1
        c.arrow((_x(a) + 0.05 * s, -0.42), (_x(b), -0.42), color="ink", width=0.7)
        c.text(((_x(a) + _x(b)) / 2, -0.54), "$\\times 2$" if s > 0 else "$\\div 2$", size="footnotesize")
