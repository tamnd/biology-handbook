"""F4, Chapter 8, fig:root-n. The standard error against sample size. It falls with the root of the sample size, so

it drops fast for the first few units and then flattens. Each halving of the standard error costs four times the
sample, marked at 4, 16 and 64.
"""

import math

from _f4_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A curve on axes. The horizontal axis is the sample size n, from 1 to 100. The vertical axis is the standard"
       " error. The curve starts high at small n, drops steeply up to about n equals 10, then flattens and creeps"
       " down slowly towards the right. Four points are marked with dashed lines: at n equals 4 the standard error"
       " is half its value at n equals 1, at n equals 16 it is a quarter, at n equals 64 it is an eighth. A note"
       " reads to halve the standard error, quadruple the sample.")

# plot box in canvas units
X0, X1 = 1.1, 9.3
Y0, Y1 = 1.0, 5.4
NMAX = 100.0
SE1 = 4.0           # the curve height for n = 1, in plot units above Y0


def px(n):
    return X0 + (X1 - X0) * (n / NMAX)


def py(se):
    return Y0 + se


@figure("f4-08-root-n", size=(w(0.8), 2.9), aspect="auto", alt=ALT)
def root_n(c):
    c.path([(X0, Y1), (X0, Y0), (X1, Y0)], color="ink", width=1.0)        # the axes
    c.text((X1, Y0 - 0.05), "sample size n", pos="below", size="scriptsize", color="mutedtext")
    c.text((X0 - 0.1, Y1), "standard error", pos="left", size="scriptsize", color="mutedtext")

    pts = []
    n = 1
    while n <= NMAX:
        pts.append((px(n), py(SE1 / math.sqrt(n))))
        n += 1
    c.curve(pts, color="accent", width=1.3)

    for n, label in ((4, "1/2"), (16, "1/4"), (64, "1/8")):
        se = SE1 / math.sqrt(n)
        c.segment((X0, py(se)), (px(n), py(se)), color="mutedtext", width=0.6, dash="dashed")
        c.segment((px(n), Y0), (px(n), py(se)), color="mutedtext", width=0.6, dash="dashed")
        c.point((px(n), py(se)), color="ink", r=1.8)
        c.text((px(n), Y0), str(n), pos="below", size="scriptsize", color="mutedtext")
        c.text((X0 - 0.08, py(se)), label, pos="left", size="scriptsize", color="mutedtext")

    c.text((5.3, 4.4), "to halve the standard error, quadruple the sample",
           pos="center", size="scriptsize")
