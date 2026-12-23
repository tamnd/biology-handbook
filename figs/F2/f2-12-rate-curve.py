"""F2, Chapter 12, fig:rate-curve. Concentration of a reactant falling with time, with tangents giving the rate."""

import math

from _f2_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

C0, K = 1.0, 0.5


def conc(t):
    return C0 * math.exp(-K * t)


@figure("f2-12-rate-curve", size=(w(0.85), 2.9), aspect="auto",
        alt="A curve of the concentration of a reactant against time. The vertical axis is concentration in moles per"
            " litre, the horizontal axis is time in seconds. The curve starts high on the left and falls, steeply at"
            " first and then more gently, flattening towards a low value. A straight tangent line touches the curve at"
            " the start, where it is steep; a second, shallower tangent touches it later. A note says the slope of the"
            " tangent is the rate at that instant, so the rate is large at the start and small later.")
def rate_curve(c):
    c.axes(0, 6, 0, 1.1, xlabel=r"\text{time}/\mathrm{s}", ylabel=r"[\mathrm{A}]/(\mathrm{mol/L})")
    c.function(conc, 0, 6, n=200, color="accent", width=1.4)
    # tangent at the start, t = 0
    t0 = 0.0
    s0 = -K * conc(t0)
    c.segment((0, conc(t0)), (1.4, conc(t0) + s0 * 1.4), color="ink", width=0.9)
    c.point((t0, conc(t0)), color="ink", r=1.8)
    c.text((1.5, conc(t0) + s0 * 1.4), "steep: fast", pos="right", size="footnotesize", color="ink")
    # tangent later, t = 3
    t1 = 3.0
    s1 = -K * conc(t1)
    c.segment((t1 - 1.1, conc(t1) - s1 * 1.1), (t1 + 1.4, conc(t1) + s1 * 1.4), color="ink", width=0.9)
    c.point((t1, conc(t1)), color="ink", r=1.8)
    c.text((t1 + 1.3, conc(t1) + 0.12), "gentle: slow", pos="right", size="footnotesize", color="ink")
    c.text((3.0, 1.0), "slope of the tangent is the rate", pos="center", size="footnotesize", color="mutedtext")
