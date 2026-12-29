"""F5, Chapter 8, fig:f5-08-gene-ring (05-three-genes-in-a-ring.md). Three repressors in a ring, and a run of the model
with n = 3 and alpha = 20."""

import math

from _f5_08 import CODE, axes, ring, state, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.5)
LOOK = (("series1", "solid"), ("series2", "dashed"), ("series3", "dotted"))


@figure("f5-08-gene-ring", size=SIZE,
        alt="On the left three boxes, protein 1, protein 2 and protein 3, in a ring. A dashed arrow with a minus sign leads"
            " from each to the next. On the right three waves of the same form follow each other, with tops in the order"
            " 1, 3, 2, between about 0.5 and 13, over 20 lifetimes.")
def genes(c):
    c.view(0, SIZE[0] - 0.12, 0, SIZE[1] - 0.12)
    mid, r = (0.98, 1.12), 0.72
    places = [(mid[0] + r * 0.95 * math.cos(math.radians(a)), mid[1] + r * math.sin(math.radians(a))) for a in (90, 330, 210)]
    for k, (x, y) in enumerate(places):
        state(c, x, y, f"protein {k + 1}", wide=0.72, high=0.3)
    (x1, y1), (x2, y2), (x3, y3) = places
    for p, q, sign in (((x1 + 0.2, y1 - 0.2), (x2 + 0.02, y2 + 0.2), (x2 + 0.05, (y1 + y2) / 2)),
                       ((x2 - 0.38, y2), (x3 + 0.38, y3), (mid[0], y2 - 0.14)),
                       ((x3 - 0.02, y3 + 0.2), (x1 - 0.2, y1 - 0.2), (x3 - 0.05, (y1 + y3) / 2))):
        c.segment(p, q, width=1.0, dash="dashed", arrow="->")
        c.text(sign, "$-$", gap=0)
    f = axes(c, (0, 20), (0, 15), (2.45, 0.5, 4.95, 1.9), [(t, str(t)) for t in (0, 5, 10, 15, 20)],
             [(t, str(t)) for t in (0, 5, 10)], "time, in lifetimes", "amount of protein")
    ts, ps = ring(60)
    first = next(k for k in range(len(ts)) if ts[k] >= 28)
    cut = first + 1000
    for i, (color, dash) in enumerate(LOOK):
        c.path([f(ts[k] - ts[first], ps[k][i]) for k in range(first, cut, 8)], color=color, width=1.3, dash=dash)
        tops = [k for k in range(first + 20, cut - 20) if ps[k][i] > ps[k - 1][i] and ps[k][i] >= ps[k + 1][i]]
        for k in tops:
            c.text(f(ts[k] - ts[first], ps[k][i] + 0.4), str(i + 1), pos="above", gap=0, color=color)
