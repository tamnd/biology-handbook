"""F1, Chapter 12, fig:logistic-vs-exponential. Two curves from one start: the exponential answer runs off the

top, while a real culture follows it at first and then bends and flattens at the carrying capacity. Real growth is
logistic once the limits of food, waste and room bite.
"""

import math

from _f1_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

TMAX = 100.0
K = 50.0                                # carrying capacity, in the number units of the y axis
YTOP = 60.0
RATE = 0.09


@figure("f1-12-logistic-vs-exponential", size=(w(0.85), 2.3), aspect="auto",
        alt="A chart of number of cells against time, with two curves from the same start at bottom left. One"
            " curve, labelled exponential, the paper answer, rises ever more steeply and runs off the top of the"
            " chart with an upward arrow. The other, labelled logistic, a real culture, follows the first closely"
            " at the start, then bends over and flattens into a level line near the top, at a dashed horizontal"
            " line marked carrying capacity. A note where the two part reads food runs short, waste builds up. The"
            " picture shows that real growth tracks the runaway curve only at the start and then levels off at a"
            " ceiling set by food and room.")
def logistic_vs_exponential(c):
    x0, x1 = 14, 92
    yb, yt = 8, 66

    def X(t):
        return x0 + (x1 - x0) * (t / TMAX)

    def Y(v):
        return yb + (yt - yb) * (v / YTOP)

    # Axes.
    c.segment((x0, yb), (x1, yb), color="ink", width=1.0)
    c.segment((x0, yb), (x0, yt), color="ink", width=1.0)
    c.text(((x0 + x1) / 2, yb - 5.5), "time", pos="below", size="footnotesize", color="mutedtext")
    c.text((x0 - 3, yt), "number", pos="left", size="footnotesize", color="mutedtext")

    # Carrying capacity.
    c.segment((x0, Y(K)), (x1, Y(K)), color="muted", width=0.8, dash="dashed")
    c.text((x1, Y(K)), "carrying capacity", pos="left", size="footnotesize", color="mutedtext")

    # Exponential, drawn until it leaves the top.
    pts_e = []
    for i in range(0, 401):
        t = TMAX * i / 400.0
        v = math.exp(RATE * t)
        if v > YTOP:
            pts_e.append((X(t), Y(YTOP)))
            break
        pts_e.append((X(t), Y(v)))
    c.path(pts_e, color="ink", width=1.2)
    tx, ty = pts_e[-1]
    c.path([(tx, ty), (tx, ty + 2.0)], color="ink", width=1.2, arrow="->")
    c.text((tx + 1.0, ty - 4), "exponential", pos="right", size="footnotesize")

    # Logistic, the full S curve.
    pts_l = []
    for i in range(0, 401):
        t = TMAX * i / 400.0
        v = K / (1.0 + (K - 1.0) * math.exp(-RATE * t))
        pts_l.append((X(t), Y(v)))
    c.path(pts_l, color="ink", width=1.4)
    c.text((X(88), Y(K) - 5), "logistic", pos="left", size="footnotesize")

    # Where they part.
    c.point((X(38), Y(K / 2.2)), color="ink", r=1.8)
    c.text((X(38), Y(K / 2.2) - 1.5), "food runs short", pos="below", size="footnotesize", color="mutedtext")
