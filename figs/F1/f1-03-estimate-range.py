"""F1, Chapter 3, fig:estimate-range. The estimate of the leaves on a tree as a best value and an honest range on a
ratio scale of powers of ten.
"""

import math

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e3, 1e7


def _x(v):
    return 10.0 * (math.log10(v) - math.log10(LO)) / (math.log10(HI) - math.log10(LO))


@figure("f1-03-estimate-range", size=(w(0.85), 2.3), aspect="auto",
        alt="A logarithmic scale of the number of leaves, marked at powers of ten from ten cubed to ten to the"
            " seventh. A shaded band runs from the low, about 6000, to the high, about 1500000. A point in the middle"
            " of the band marks the best estimate, about 100000. The band spans roughly two rungs of the ladder either"
            " side of the point.")
def estimate_range(c):
    c.segment((_x(LO), 0), (_x(HI), 0), color="ink", width=0.9)
    for n in range(3, 8):
        v = 10.0 ** n
        c.tick((_x(v), 0), (0, -1), length=6, color="ink")
        c.text((_x(v), -0.15), "$10^{%d}$" % n, pos="below", size="footnotesize")
    c.text((_x(1e5), 1.9), "leaves on a tree", pos="center", size="footnotesize", color="muted")
    # the honest range
    c.region([(_x(6e3), 0.15), (_x(1.5e6), 0.15), (_x(1.5e6), 0.95), (_x(6e3), 0.95)], color="accent")
    c.segment((_x(6e3), 0.55), (_x(1.5e6), 0.55), color="accent", width=1.1)
    c.tick((_x(6e3), 0.55), (0, 1), length=6, color="accent")
    c.tick((_x(1.5e6), 0.55), (0, 1), length=6, color="accent")
    c.text((_x(6e3), 1.2), "low $6\\times10^{3}$", pos="center", size="footnotesize", color="accent")
    c.text((_x(1.5e6), 1.2), "high $1.5\\times10^{6}$", pos="center", size="footnotesize", color="accent")
    # the best estimate
    c.point((_x(1e5), 0.55), color="ink", r=2.8)
    c.text((_x(1e5), -0.9), "best $\\approx 1\\times10^{5}$", pos="center", size="footnotesize")
