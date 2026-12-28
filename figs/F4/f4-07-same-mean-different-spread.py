"""F4, Chapter 7, fig:same-mean-different-spread. Two histograms with the same mean, one tight and one varied, to

show that the mean alone cannot tell two groups apart.
"""

from _f4_07 import CODE, axis, bars, mound, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Two histograms stacked, both centred on the same mean value marked by a dashed vertical line. The upper"
       " histogram is tall and narrow, with almost all the bars close to the mean, and is labelled a tight group."
       " The lower histogram is low and wide, with bars spread far to the left and right of the same mean, and is"
       " labelled a varied group. A note reads same mean, different spread, and the mean alone cannot tell the two"
       " groups apart.")

W, H = w(0.85), 2.9
N = 15
X0, BINW = 0.15, 0.2
MEAN_X = X0 + (N / 2) * BINW
AREA = 4.9          # inches of bar height in all, the same in both histograms, since the groups have the same size


def scaled(heights):
    return [AREA * h / sum(heights) for h in heights]


@figure("f4-07-same-mean-different-spread", size=(W, H), alt=ALT)
def same_mean(c):
    c.view(0, W, 0, H)
    right = X0 + N * BINW
    tight = scaled([h if h > 0.03 else 0 for h in mound(N, 1.0, 1.35)])
    varied = scaled(mound(N, 1.0, 3.6))
    y1, y2 = 1.16, 0.28
    c.segment((MEAN_X, y2 - 0.06), (MEAN_X, H - 0.24), color="ink", width=1.0, dash="dashed")
    for yb, heights, name in ((y1, tight, "a tight group"), (y2, varied, "a varied group")):
        bars(c, X0, yb, heights, BINW, color="ink", fill=tint("ink", 0.88))
        axis(c, X0 - 0.05, right + 0.05, yb)
        c.text((right + 0.15, yb + 0.25), name, pos="right", size="footnotesize")
    c.segment((MEAN_X, y2), (MEAN_X, H - 0.24), color="ink", width=1.0, dash="dashed")
    c.text((MEAN_X, H - 0.12), "same mean", size="footnotesize")
    c.text((MEAN_X, y2 - 0.17), "different spread", size="footnotesize")
