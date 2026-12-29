"""F5, Chapter 5, fig:f5-05-flower-and-bee. The phase plane of a made-up flower and its only bee, with a saddle."""

from _f5_05 import CODE, Plot, island, run, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A phase plane with plants from 0 to 10 hundred to the right and bees from 0 to 10 hundred upwards. A solid"
       " straight line and a dashed bent line cross at filled circles at 0 and 0 and at 8 and 8, and at an open circle at"
       " 2 and 2. A dotted line runs through the open circle from the upper left to the lower right. Paths that start"
       " below it end at zero, and paths that start above it end at 8 and 8.")


def border():
    """The two halves of the line of arrival of the saddle, run back in time from two states beside it."""
    m = -(1.6 ** 0.5)      # near (2, 2) dx/dt = y - x and dy/dt = 1.6 (x - 2) - (y - 2): the line of arrival has this slope
    out = []
    for d in (-0.005, 0.005):
        z = run(island, (2 + d, 2 + m * d), 6, -0.01)
        out.append([q for q in z if 0 <= q[0] <= 10 and 0 <= q[1] <= 10])
    return out[0][::-1] + out[1]


@figure("f5-05-flower-and-bee", size=(w(0.8), 3.2), alt=ALT)
def flower(c):
    c.view(0, 4.1, 0, 3.08)
    p = Plot(c, (0.42, 3.9, 0.44, 2.7), (0, 10), (0, 10))
    p.frame((0, 2, 4, 6, 8, 10), (0, 2, 4, 6, 8, 10), "plants in hundreds", "bees in hundreds")
    p.line([(0, 0), (10, 10)], width=1.3)
    p.draw(lambda x: 10 * x * x / (16 + x * x), 0, 10, dash="dashed")
    p.line(border(), width=1.3, dash="dotted")
    for s, h in (((1, 3), 0.2), ((3, 0.25), 0.22), ((1, 4), 0.12), ((3, 1), 0.4), ((1, 9), 0.4), ((9.7, 3), 0.45)):
        p.flow(run(island, s, 14)[::10], heads=(h,), width=1.2)
        c.point(p.at(*s), color="accent", r=1.8)
    p.rest(0, 0)
    p.rest(8, 8)
    p.rest(2, 2, stable=False)
