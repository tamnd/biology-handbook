"""F5, Chapter 8, fig:f5-08-limit-cycle (04-a-loop-that-draws-itself.md). Two phase planes: a loop that pulls each path,
and loops that each start keeps for itself."""

import math

from _f5_08 import CODE, w, words  # noqa: F401
from bhb.figlib import figure


def paths(start, turns, r=0.35):
    """dA/dt = r A (1 - A), one radian in one unit of time: the exact solution."""
    out = []
    for k in range(int(turns * 60) + 1):
        t = k * math.pi / 30
        a = 1 / (1 + (1 / start - 1) * math.exp(-r * t))
        out.append((a * math.cos(t + 0.9), a * math.sin(t + 0.9)))
    return out


def head(c, pts, k, color):
    c.segment(pts[k], pts[k + 1], color=color, width=1.1, arrow="->")


@figure("f5-08-limit-cycle", size=(w(1), 2.75), panels=2, cols=2,
        alt="Two planes. In panel a one path starts near an open circle in the middle and winds outwards, another starts"
            " far outside and winds inwards, and both end on one thick closed loop. In panel b three closed loops lie one"
            " inside another round a point, and none leads to another.")
def loops(cs):
    for c, name in zip(cs, ("a limit cycle", "a loop for each start")):
        c.view(-1.62, 1.62, -1.5, 1.62)
        c.segment((-1.5, -1.38), (1.5, -1.38), width=0.6, arrow="->")
        c.segment((-1.5, -1.38), (-1.5, 1.42), width=0.6, arrow="->")
        c.text((1.5, -1.42), "first quantity", pos="below left", gap=1)
        c.text((-1.46, 1.5), "second quantity", pos="right", gap=1)
        c.caption = name
    a, b = cs
    one = [(math.cos(k * math.pi / 60), math.sin(k * math.pi / 60)) for k in range(121)]
    a.path(one, color="accent", width=2.0)
    for start, turns in ((0.06, 2.4), (1.36, 1.6)):
        pts = paths(start, turns)
        a.path(pts, color="ink", width=0.8)
        a.point(pts[0], r=1.5)
        head(a, pts, 60 if start < 1 else 14, "ink")
    a.point((0, 0), hollow=True, r=2.2)
    for r in (0.4, 0.75, 1.1):
        pts = [(1.08 * r * x, 0.98 * r * y) for x, y in one]
        b.path(pts, color="ink", width=1.0)
        b.point(pts[18], r=1.5)
        head(b, pts, 40, "ink")
    b.point((0, 0), r=1.8, color="muted")
