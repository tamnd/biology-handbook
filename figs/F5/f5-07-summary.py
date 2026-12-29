"""F5, Chapter 7, fig:f5-07-summary. The loop, the crossings and the way back. The curves are those of the model of the
chapter, with made-up numbers.
"""

import math

from _f5_07 import CODE, G, STRONG, WEAK, Plot, box, folded, making, rests, signal, w  # noqa: F401
from bhb.figlib import figure


@figure("f5-07-summary", size=(w(1), 2.42), aspect="equal",
        alt="Three panels. Panel a: a box named protein, a solid arrow in, a solid arrow out, and a dashed arrow with a"
            " plus from the box back to the making. Panel b: an S-shaped curve and a straight line that meet at three"
            " points, marked off, border and on. Panel c: a folded curve with an arrow up at the right turn and an"
            " arrow down at the left turn.")
def summary(c):
    W = w(1)
    c.view(0, W, 0, 2.42)
    c.text((0.02, 2.28), "\\strut (a) a loop with a plus", pos="right", gap=0)
    box(c, 0.85, 0.95, 0.7, 0.34, ("protein",))
    c.segment((0.02, 0.95), (0.47, 0.95), color="ink", width=1.3, arrow="->")
    c.segment((1.23, 0.95), (1.68, 0.95), color="ink", width=1.3, arrow="->")
    c.text((0.24, 0.76), "\\strut making", pos="center")
    c.text((1.46, 0.76), "\\strut loss", pos="center")
    pts = [(0.24 + 0.62 * i / 40, 1.02 + 0.13 * i / 40 + 0.45 * math.sin(math.pi * i / 40)) for i in range(40, -1, -1)]
    c.path(pts, color="accent", width=1.1, dash="dashed", arrow="->")
    c.label((0.55, 1.68), "+", pos="center", color="accent")
    b = Plot(c, 2.02, 0.42, 1.35, 1.25, 0, 250, 0, 125)
    b.axes(xlabel="copies", ylabel="copies per hour", xgap=0.32)
    c.text((1.95, 2.28), "\\strut (b) three crossings", pos="right", gap=0)
    b.line([(x, making(x, STRONG)) for x in range(0, 251, 5)], color="accent", width=1.3)
    b.line([(0, 0), (250, 125)], color="ink", width=0.9, dash="dashed")
    for v, h, t, dx, dy in ((0, False, "off", 0.0, -0.14), (50, True, "border", 0.34, -0.1), (200, False, "on", 0.02, -0.2)):
        c.point(b.p(v, G * v), color="ink", hollow=h, r=2.4)
        c.text((b.x(v) + dx, b.y(G * v) + dy), "\\strut " + t, pos="center")
    d = Plot(c, 3.8, 0.42, 1.35, 1.25, 0, 10, 0, 160)
    d.axes(xlabel="signal", ylabel="copies", xgap=0.32)
    c.text((3.72, 2.28), "\\strut (c) two ways", pos="right", gap=0)
    up, down = folded(d, WEAK)
    s1, s2 = signal(up, WEAK), signal(down, WEAK)
    c.segment(d.p(s1, up + 4), (d.x(s1), d.y(rests(s1 + 1e-3, WEAK)[-1]) - 0.03), color="ink", width=1.1, arrow="->")
    c.segment(d.p(s2, down - 4), (d.x(s2), d.y(rests(s2 - 1e-3, WEAK)[0]) + 0.03), color="ink", width=1.1, arrow="->")
