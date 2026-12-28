"""F2, Chapter 12, fig:rate-curve. Concentration of a reactant falling with time, with tangents giving the rate."""

import math

from _f2_12 import CODE, frame, w
from _f2_kit import lines
from bhb.figlib import figure

SECOND, MOLAR, K = 0.62, 1.95, 0.5          # inches for a second and for 1 mol/L, and the rate constant


def at(t):
    return t * SECOND, MOLAR * math.exp(-K * t)


@figure("f2-12-rate-curve", size=(w(0.85), 2.9),
        alt="A curve of the concentration of a reactant against time. The vertical axis is concentration in moles per"
            " litre, the horizontal axis is time in seconds. The curve starts high on the left and falls, steeply at"
            " first and then more gently, flattening towards a low value. A straight tangent line touches the curve at"
            " the start, where it is steep; a second, shallower tangent touches it later. A note says the slope of the"
            " tangent is the rate at that instant, so the rate is large at the start and small later.")
def rate_curve(c):
    frame(c, 4.0, 2.3, "time (s)", "concentration of A (mol/L)")
    for t in (0, 2, 4, 6):
        c.tick((t * SECOND, 0), (0, 1))
        c.text((t * SECOND, -0.03), str(t), pos="below")
    for v in ("0.5", "1"):
        c.tick((0, float(v) * MOLAR), (1, 0))
        c.text((-0.03, float(v) * MOLAR), v, pos="left")
    c.curve([at(0.1 * i) for i in range(61)])
    for t, a, b in ((0.0, 0.0, 1.5), (3.0, 1.25, 1.3)):
        (x, y), slope = at(t), -K * at(t)[1] / SECOND
        c.segment((x - a * SECOND, y - slope * a * SECOND), (x + b * SECOND, y + slope * b * SECOND), width=1.1)
        c.point((x, y), color="ink", r=2.2)
    c.text((0.62, 1.5), "steep: fast", pos="right")
    c.text((2.1, 0.62), "gentle: slow", pos="right")
    c.text((1.5, 2.05), "the slope of the tangent is the rate", pos="right", color="accent")
