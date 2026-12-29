"""F5, Chapter 8, fig:f5-08-quarter-turn (02-a-late-brake-on-growth.md). Why a delay of a quarter turn keeps a swing
alive: the gap now, and the gap that the brake still feels."""

import math

from _f5_08 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.5)
X0, STEP, MID, HIGH = 0.45, 0.68, 1.2, 0.62        # inches: the left end, one delay, the line of K, the height


@figure("f5-08-quarter-turn", size=SIZE,
        alt="A solid wave is the gap now, and a dashed wave of the same form lies one delay to the right. At a dotted line"
            " the solid wave crosses zero on its way up, and the dashed wave is at its lowest point there.")
def quarter(c):
    sheet(c, *SIZE)

    def at(t, late=0.0):
        return X0 + STEP * t, MID - HIGH * math.cos(math.pi / 2 * (t - late))
    end = X0 + STEP * 5.4
    c.segment((X0, MID), (end + 0.1, MID), width=0.6, arrow="->")
    words(c, end + 0.16, MID, "time", pos="right")
    ts = [0.05 * k for k in range(109)]
    c.path([at(t) for t in ts], color="accent", width=1.4)
    c.path([at(t, 1.0) for t in ts], color="ink", width=1.1, dash="dashed")
    x = X0 + STEP
    c.segment((x, 0.42), (x, 2.05), color="muted", width=0.7, dash="dotted")
    c.point((x, MID), color="accent", r=2.2)
    c.point((x, MID - HIGH), r=2.2)
    c.segment((x, MID), (x + 0.24, MID + 0.36), color="accent", width=1.1, arrow="->")
    words(c, x, 2.17, "now at $K$, and still rising")
    words(c, end + 0.04, at(5.4)[1], "gap now", pos="right", color="accent")
    words(c, end + 0.04, at(5.4, 1.0)[1] , "gap felt", pos="right")
    a, b = at(4), at(5, 1.0)
    y = 0.34
    c.segment((a[0], y), (b[0], y), width=0.9, arrow="<->")
    c.segment((a[0], y - 0.05), (a[0], a[1] - 0.05), color="light", width=0.6)
    c.segment((b[0], y - 0.05), (b[0], b[1] - 0.05), color="light", width=0.6)
    words(c, (a[0] + b[0]) / 2, y - 0.17, "one delay")
