"""L5, Chapter 14, fig:l5-14-two-axes (04-dots-before-means.md). The same two means as bars, with an axis from 2.5 and with
an axis from zero, made-up numbers."""

from collections import Counter

from _l5_14 import CODE, FENCE, GREEN, HEDGE, WOOD, w, yaxis  # noqa: F401
from bhb.figlib import figure, tint

MH, MF = sum(HEDGE) / 8, sum(FENCE) / 8
assert (MH - 2.5) / (MF - 2.5) == 8
PW, PH, X0, Y0 = 2.5, 2.5, 0.5, 0.32
XS = (1.05, 1.95)


def bars(p, low, unit, ticks):
    p.view(0, PW, 0, PH)
    for x, m, col, name in ((XS[0], MH, GREEN, "hedge"), (XS[1], MF, WOOD, "fence")):
        p.polygon([(x - 0.28, Y0), (x + 0.28, Y0), (x + 0.28, Y0 + unit * (m - low)), (x - 0.28, Y0 + unit * (m - low))],
                  fill=tint(col, 0.55), color="ink", width=0.8)
        p.text((x, Y0 - 0.16), "\\strut " + name)
    yaxis(p, X0, Y0, unit, ticks, "kinds", low)
    p.segment((X0, Y0), (PW - 0.1, Y0), color="ink", width=0.9)


@figure("l5-14-two-axes", size=(w(1), 2.8), panels=2, aspect="equal",
        alt="Two bar graphs of the same two means, 5 kinds for hedges and 2.8 for fences. Panel a: the axis starts at 2.5,"
            " and the bar of the hedge is eight times as tall as the bar of the fence. Panel b: the axis starts at 0, the"
            " bar of the hedge is less than twice as tall, and eight dots on each bar show the single stretches.")
def two_axes(a, b):
    bars(a, 2.5, 0.68, (2.5, 3, 4, 5))
    a.caption = "from 2.5"
    unit = 0.19
    bars(b, 0, unit, (0, 2, 4, 6, 8))
    for x, data in zip(XS, (HEDGE, FENCE)):
        for v, n in Counter(data).items():
            for k in range(n):
                b.circle((x + 0.12 * (k - (n - 1) / 2), Y0 + unit * v), 0.035, color=None, fill="ink", n=18)
    b.caption = "from zero"
