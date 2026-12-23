"""F1, Chapter 3, fig:low-and-high. The leaves on one twig bracketed by a low and a high on a ratio scale, with no
single point yet claimed.
"""

import math

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 10.0, 200.0


def _x(v):
    return 10.0 * (math.log10(v) - math.log10(LO)) / (math.log10(HI) - math.log10(LO))


@figure("f1-03-low-and-high", size=(w(0.8), 2.3), aspect="auto",
        alt="A logarithmic scale of the leaves on one twig, marked at 10, 20, 50, 100 and 200, the tick spacings"
            " shrinking to the right as on a ratio scale. A shaded band runs from a low of 20 to a high of 80. Below"
            " the band the words you are sure it lies in here. A lone question mark hovers over the band to show no"
            " single point is claimed yet.")
def low_and_high(c):
    c.segment((_x(LO), 0), (_x(HI), 0), color="ink", width=0.9)
    for v in (10, 20, 50, 100, 200):
        c.tick((_x(v), 0), (0, -1), length=6, color="ink")
        c.text((_x(v), -0.15), str(v), pos="below", size="footnotesize")
    c.text((_x(45), 1.6), "leaves on one twig", pos="center", size="footnotesize", color="muted")
    # the band from the low to the high
    c.region([(_x(20), 0.1), (_x(80), 0.1), (_x(80), 1.0), (_x(20), 1.0)], color="accent")
    c.text((_x(20), 1.25), "low $20$", pos="center", size="footnotesize", color="accent")
    c.text((_x(80), 1.25), "high $80$", pos="center", size="footnotesize", color="accent")
    c.text((_x(40), 0.55), "$?$", pos="center", size="large", color="ink")
    c.text((_x(40), -0.9), "you are sure it lies in here", pos="center", size="footnotesize", color="muted")
