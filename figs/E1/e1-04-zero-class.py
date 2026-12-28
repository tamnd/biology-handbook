"""E1, Chapter 4, fig:e1-04-zero-class (04-cultures-with-none.md). The curve e^(-m), and the reading of the mean number
of mutations from 29 cultures with no mutant of 87 (experiment 23 of Luria and Delbrueck, 1943)."""

import math

from _e1_04 import CODE, num, sheet, w, words  # noqa: F401
from bhb.figlib import figure

X0, X1, Y0, Y1 = 1.1, 11.5, 1.2, 5.7


def x(m):
    return X0 + (X1 - X0) * m / 4


def y(s):
    return Y0 + (Y1 - Y0) * s


@figure("e1-04-zero-class", size=(w(0.9), 6.5 / 2.54), aspect="equal",
        alt="A falling curve. The horizontal axis is the mean number of mutations in a culture, from 0 to 4. The"
            " upright axis is the share of cultures with no mutant, from 0 to 1. The curve starts at 1, passes 0.37 at"
            " a mean of 1, and falls close to 0.02 at a mean of 4. A dashed line goes from 0.33 on the upright axis"
            " across to the curve and then down to 1.10 on the horizontal axis, where a point in the accent colour"
            " marks 29 of 87 cultures.")
def zero_class(c):
    sheet(c, w(0.9) * 2.54, 6.5)
    c.arrow((X0, Y0), (X1 + 0.35, Y0), color="ink", width=1.0)
    c.arrow((X0, Y0), (X0, Y1 + 0.3), color="ink", width=1.0)
    for m in range(5):
        c.tick((x(m), Y0), (0, 1))
        num(c, x(m), Y0 - 0.05, m, pos="below")
    for s in (0, 0.5, 1):
        c.tick((X0, y(s)), (1, 0))
        num(c, X0 - 0.08, y(s), s, pos="left")
    c.polyline([(x(4 * i / 120), y(math.exp(-4 * i / 120))) for i in range(121)], color="ink", width=1.5)
    m, s = math.log(87 / 29), 29 / 87
    c.arrow((X0, y(s)), (x(m) - 0.1, y(s)), color="accent", width=0.9, dash="dashed")
    c.arrow((x(m), y(s) - 0.1), (x(m), Y0), color="accent", width=0.9, dash="dashed")
    c.point((x(m), y(s)), color="accent", r=2.4)
    num(c, X0 - 0.08, y(s), "0.33", pos="left", color="accent")
    num(c, x(m) + 0.12, Y0 + 0.32, "1.10", pos="right", color="accent")
    words(c, x(m) + 0.25, y(s) + 0.35, "29 of 87 cultures", pos="right", color="accent")
    words(c, X0 + 0.25, Y1 + 0.25, "share of cultures with no mutant", pos="right")
    words(c, (X0 + X1) / 2, 0.35, "mean number of mutations in a culture")
