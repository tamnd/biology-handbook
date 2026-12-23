"""F2, Chapter 12, fig:summary. The chapter in one picture: the rate, the barrier, the catalyst."""

import math

from _f2_12 import CODE, barrier, level, w  # noqa: F401
from bhb.figlib import figure

C0, K = 1.0, 1.3


def conc(t):
    return C0 * math.exp(-K * t)


@figure("f2-12-summary", size=(w(0.95), 2.8), aspect="auto",
        alt="Three panels. The left panel, the rate, shows a falling concentration-time curve with a steep tangent at"
            " the start marked the rate is the slope. The middle panel, the barrier, shows an energy path with"
            " reactants, a peak marked activation energy E a, and products, with a note the barrier sets the speed."
            " The right panel, the catalyst, shows the same energy path with a second, lower hill marked with a"
            " catalyst, the same reactants and products at the ends, and a note a lower barrier means a faster"
            " reaction.")
def summary(c):
    # panel 1: the rate
    c.text((0.95, 2.6), "the rate", pos="center", size="footnotesize", color="ink")
    c.arrow((0.3, 0.5), (0.3, 2.2), color="ink", width=0.6)
    c.arrow((0.3, 0.5), (1.8, 0.5), color="ink", width=0.6)
    pts = [(0.3 + 1.4 * i / 40, 0.5 + 1.5 * conc(2.0 * i / 40)) for i in range(41)]
    c.path(pts, color="accent", width=1.3)
    s0 = -K * conc(0.0) * 1.5 / (1.4 / 2.0)
    c.segment((0.3, 2.0), (0.9, 2.0 + s0 * 0.6 / 1.0), color="ink", width=0.8)
    c.text((1.0, 1.7), "slope is the rate", pos="right", size="scriptsize", color="mutedtext")

    # panel 2: the barrier
    c.text((2.85, 2.6), "the barrier", pos="center", size="footnotesize", color="ink")
    yr, yp = 1.3, 0.75
    level(c, 2.15, 2.5, yr, width=0.8)
    barrier(c, 2.5, 3.55, yr, yp, 2.1, xpeak=3.0, width=1.1)
    level(c, 3.55, 3.75, yp, width=0.8)
    c.arrow((2.42, yr), (2.42, 2.1), color="accent", width=0.8, both=True)
    c.label((2.33, 1.7), r"E_\mathrm{a}", pos="left", size="scriptsize", color="accent")
    c.text((2.95, 0.45), "sets the speed", pos="center", size="scriptsize", color="mutedtext")

    # panel 3: the catalyst
    c.text((4.75, 2.6), "the catalyst", pos="center", size="footnotesize", color="ink")
    yr, yp = 1.3, 0.75
    level(c, 4.05, 4.4, yr, width=0.8)
    barrier(c, 4.4, 5.45, yr, yp, 2.1, xpeak=4.9, color="ink", width=1.0)
    cpts = [(4.4, yr), (4.65, 1.6), (4.9, 1.45), (5.15, 1.6), (5.45, yp)]
    c.spline(cpts, color="accent", width=1.1)
    level(c, 5.45, 5.65, yp, width=0.8)
    c.text((4.9, 1.75), "with a catalyst", pos="above", size="scriptsize", color="accent")
    c.text((4.85, 0.45), "a lower barrier, faster", pos="center", size="scriptsize", color="mutedtext")
