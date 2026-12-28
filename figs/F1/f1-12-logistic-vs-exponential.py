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


@figure("f1-12-logistic-vs-exponential", size=(w(0.85), 2.4), aspect="equal",
        alt="A chart of number of cells against time, with two curves from the same start at the bottom left."
            " One curve, labelled exponential, the paper answer, rises ever more steeply and runs off the top of"
            " the chart. The other curve, labelled logistic, the real culture, follows the first closely at the"
            " start, then bends over and flattens into a level line near the top, marked carrying capacity with"
            " a dashed horizontal line. An arrow marks where the two curves part, labelled food runs short,"
            " waste builds up. The picture shows that real growth tracks the runaway curve only at the start and"
            " then levels off at a ceiling set by food and room.")
def logistic_vs_exponential(c):
    # the unit of the canvas is one inch
    x0, x1, yb, yt = 0.12, 4.4, 0.32, 2.05

    def at(t, v):
        return (x0 + (x1 - x0) * t / TMAX, yb + (yt - yb) * v / YTOP)

    def logistic(t):
        return K / (1.0 + (K - 1.0) * math.exp(-RATE * t))

    c.segment((x0, yb), (x1, yb), color="ink", width=1.0)
    c.segment((x0, yb), (x0, yt), color="ink", width=1.0)
    c.text(((x0 + x1) / 2, 0.13), "\\strut time", pos="center", size="footnotesize", color="mutedtext")
    c.text((x0, yt + 0.17), "\\strut number of cells", pos="right", size="footnotesize", color="mutedtext", gap=0)
    # the ceiling
    c.segment(at(0, K), at(TMAX, K), color="muted", width=0.8, dash="dashed")
    c.text((x1, at(0, K)[1] + 0.11), "\\strut carrying capacity", pos="left", size="footnotesize", color="mutedtext", gap=0)
    # the exponential, drawn until it leaves the top, and the logistic, the full S curve
    end = math.log(YTOP * 1.06) / RATE
    c.path([at(end * i / 200, math.exp(RATE * end * i / 200)) for i in range(201)], color="ink", width=1.2, arrow="->")
    c.text((at(end, 0)[0] + 0.06, yt + 0.12), "\\strut exponential", pos="right", size="footnotesize", gap=0)
    c.path([at(TMAX * i / 200, logistic(TMAX * i / 200)) for i in range(201)], color="ink", width=1.8)
    c.text(at(78, 37), "\\strut logistic", pos="center", size="footnotesize")
    # where they part
    tip = at(29, 9.5)
    c.segment((2.02, 0.68), (tip[0] + 0.06, tip[1] - 0.01), color="muted", width=0.9, arrow="->")
    c.text((2.08, 0.77), "\\strut food runs short,", pos="right", size="footnotesize", color="mutedtext", gap=0)
    c.text((2.08, 0.59), "\\strut waste builds up", pos="right", size="footnotesize", color="mutedtext", gap=0)
