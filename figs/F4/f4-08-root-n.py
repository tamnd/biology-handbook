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

W, H = w(0.8), 2.75
X0, Y0 = 0.42, 0.5          # the origin of the plot, in inches
XN, YS = 0.0352, 1.85       # inches for one unit of n, and for the standard error at n = 1, which equals s


def at(n):
    return X0 + XN * n, Y0 + YS / math.sqrt(n)


@figure("f4-08-root-n", size=(W, H), alt=ALT)
def root_n(c):
    c.view(0, W, 0, H)
    c.path([(X0, Y0), (X0 + XN * 106, Y0)], color="ink", width=1.0, arrow="->")
    c.path([(X0, Y0), (X0, Y0 + YS + 0.14)], color="ink", width=1.0, arrow="->")
    c.text((0.05, Y0 + YS + 0.26), "standard error", pos="right", size="footnotesize", gap=0)
    c.text((X0 + XN * 50, 0.13), "sample size $n$", size="footnotesize")

    c.curve([at(1.05 ** k) for k in range(95)] + [at(100)], color="ink", width=1.5)
    for n, share in ((1, "$s$"), (4, "$s/2$"), (16, "$s/4$"), (64, "$s/8$")):
        x, y = at(n)
        c.path([(X0, y), (x, y), (x, Y0)], color="accent", width=0.9, dash="dashed")
        c.point((x, y), color="accent", r=2.4)
        c.text((X0 - 0.06, y), share, pos="left", size="footnotesize", gap=0)
        c.text((x, Y0 - 0.12), str(n), size="footnotesize")
    c.segment((at(100)[0], Y0), (at(100)[0], Y0 - 0.04), color="ink", width=1.0)
    c.text((at(100)[0], Y0 - 0.12), "100", size="footnotesize")
    c.text((2.75, 1.95), "to halve the standard error,", size="footnotesize")
    c.text((2.75, 1.77), "quadruple the sample", size="footnotesize")
