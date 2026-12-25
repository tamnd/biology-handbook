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

X0, BINW = 0.9, 0.52
N = 15
MEAN_X = X0 + (N / 2) * BINW


@figure("f4-07-same-mean-different-spread", size=(w(0.85), 3.4), aspect="auto", alt=ALT)
def same_mean(c):
    # upper: tight group, a narrow tall mound
    tight = [0, 0, 0, 0, 0.3, 1.0, 2.2, 2.6, 2.2, 1.0, 0.3, 0, 0, 0, 0]
    yb = 4.6
    centres = bars(c, X0, yb, tight, BINW, color="ink", fill=tint("ink", 0.88))
    axis(c, X0 - 0.1, X0 + N * BINW + 0.1, yb)
    c.segment((MEAN_X, yb), (MEAN_X, yb + 3.0), color="ink", width=1.0, dash="dashed")
    c.text((X0 + N * BINW + 0.2, yb + 1.5), "a tight group", pos="right", size="footnotesize")

    # lower: varied group, a wide low mound of the same area
    varied = mound(N, 1.2)
    yb2 = 0.6
    bars(c, X0, yb2, varied, BINW, color="ink", fill=tint("ink", 0.88))
    axis(c, X0 - 0.1, X0 + N * BINW + 0.1, yb2)
    c.segment((MEAN_X, yb2), (MEAN_X, yb2 + 3.0), color="ink", width=1.0, dash="dashed")
    c.text((X0 + N * BINW + 0.2, yb2 + 1.5), "a varied group", pos="right", size="footnotesize")

    c.text((MEAN_X, yb + 3.1), "same mean", pos="above", size="scriptsize", color="mutedtext")
    c.text((MEAN_X, yb2 - 0.3), "different spread", pos="below", size="scriptsize", color="mutedtext")
