"""F1, Chapter 3, fig:geometric-mean. On a ratio scale the geometric mean sits in the true middle of a bracket, while
the ordinary average is pulled towards the high end.
"""

import math

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 15.0, 110.0


def _x(v):
    return 10.0 * (math.log10(v) - math.log10(LO)) / (math.log10(HI) - math.log10(LO))


@figure("f1-03-geometric-mean", size=(w(0.85), 2.4), aspect="auto",
        alt="A scale drawn by ratio, so equal spacings are equal factors, marked at 20, 40 and 80. A band runs from"
            " the low at 20 to the high at 80. The geometric mean, 40, sits exactly in the middle of the band, with a"
            " factor of two to each side marked by equal arrows. The ordinary average, 50, is marked to the right of"
            " 40, nearer the high end, labelled pulled towards the high.")
def geometric_mean(c):
    c.segment((_x(LO), 0), (_x(HI), 0), color="ink", width=0.9)
    for v in (20, 40, 80):
        c.tick((_x(v), 0), (0, -1), length=6, color="ink")
        c.text((_x(v), -0.15), str(v), pos="below", size="footnotesize")
    # the band
    c.region([(_x(20), 0.1), (_x(80), 0.1), (_x(80), 0.8), (_x(20), 0.8)], color="accent")
    # the equal factors of two, drawn as equal arrows
    c.arrow((_x(20), 1.1), (_x(40), 1.1), color="ink", width=0.6)
    c.arrow((_x(80), 1.1), (_x(40), 1.1), color="ink", width=0.6)
    c.text((_x(28), 1.35), "$\\times 2$", pos="center", size="footnotesize")
    c.text((_x(57), 1.35), "$\\times 2$", pos="center", size="footnotesize")
    # the geometric mean, the true middle
    c.point((_x(40), 0.45), color="accent", r=2.8)
    c.text((_x(40), 2.0), "geometric mean $40$", pos="center", size="footnotesize", color="accent")
    c.arrow((_x(40), 1.85), (_x(40), 0.9), color="accent", width=0.6)
    # the ordinary average, pulled towards the high
    c.point((_x(50), 0.45), color="ink", r=2.4, hollow=True)
    c.text((_x(50), -0.95), "average $50$: pulled towards the high", pos="center", size="footnotesize", color="muted")
    c.arrow((_x(50), -0.6), (_x(50), 0.3), color="muted", width=0.6)
