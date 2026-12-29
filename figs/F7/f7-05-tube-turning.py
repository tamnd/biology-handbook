"""F7, Chapter 5, fig:f7-05-tube-turning. One tube at three moments, the circle of the water and the spiral of a grain."""

import math

import numpy as np
from _f7_05 import CODE, GLASS, MUD, WATER, inch, lines, say  # noqa: F401
from bhb.figlib import figure

A0, A1 = 163.0, 17.0       # the tube turns clockwise from the first moment to the third
INNER, OUTER, WIDE = 0.55, 2.24, 0.4
R0, R1 = 0.86, 2.0         # the grain at the first and at the third moment


def grain(angle):
    """The distance of the grain from the axis: the force grows with the distance, so it grows as an exponential."""
    return R0 * (R1 / R0) ** ((A0 - angle) / (A0 - A1))


def at(r, angle):
    return r * math.cos(math.radians(angle)), r * math.sin(math.radians(angle))


@figure(
    "f7-05-tube-turning",
    size=(5.29, 3.1),
    alt=(
        "Three moments of one tube that turns round an axis, seen from above. A grain starts near the axis, is in the "
        "middle of the tube at the second moment, and near the outer end at the third. A dashed line shows its spiral "
        "path. A dotted circle shows the path of a drop of water."
    ))
def turning(c):
    inch(c)
    for n, a in enumerate((A0, (A0 + A1) / 2, A1), 1):
        u = np.array(at(1, a))
        v = np.array((-u[1], u[0]))
        pts = [INNER * u + WIDE / 2 * v]
        for t in np.radians(np.linspace(90, -90, 15)):
            pts.append((OUTER - WIDE / 2 + WIDE / 2 * math.cos(t)) * u + WIDE / 2 * math.sin(t) * v)
        pts.append(INNER * u - WIDE / 2 * v)
        c.polygon(pts, fill=WATER, color=None, width=0)
        c.polyline(pts, color=GLASS, width=1.3)
        c.segment(INNER * u + 0.24 * v, INNER * u - 0.24 * v, color=GLASS, width=2.0)
        c.text(tuple((OUTER + 0.14) * u), r"\textbf{" + str(n) + "}")
    c.arc((0, 0), R0, A1 - 14, A0, color="series1", width=1.3, dash="dotted")
    c.path([at(grain(a), a) for a in np.linspace(A0, A1, 80)], color=MUD, width=1.2, dash="dashed")
    for a in (A0, (A0 + A1) / 2, A1):
        c.circle(at(R0, a), 0.05, fill="series1", color="white", width=0.6)
        if a != A0:
            c.circle(at(grain(a), a), 0.075, fill=MUD, color="ink", width=0.8)
    c.circle(at(R0, A0), 0.095, fill=MUD, color="ink", width=0.8)
    c.circle(at(R0, A0), 0.05, fill="series1", color="white", width=0.6)
    c.circle((0, 0), 0.07, fill="ink", color=None)
    c.arc((0, 0), 0.3, 25, 155, color="ink", width=1.1, arrow="<-")
    say(c, 0, -0.2, "axis")
    x, y = at(R0, 52)
    c.segment((x + 0.03, y + 0.02), (1.32, 1.98), color="muted", width=0.7)
    say(c, 1.34, 2.03, "drop of water", pos="right", gap=0, color="series1")
    x, y = at(grain(118), 118)
    c.segment((x - 0.03, y + 0.02), (-1.3, 1.98), color="muted", width=0.7)
    say(c, -1.32, 2.03, "path of the grain", pos="left", gap=0, color=MUD)
