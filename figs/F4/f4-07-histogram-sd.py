"""F4, Chapter 7, fig:histogram-sd. The standard deviation as the ruler of the histogram: one step of s from the

mean reaches the edge of the central bulk, holding about two thirds of a single mound of data.
"""

from _f4_07 import CODE, axis, bars, mound, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A histogram of measurements in the shape of a single mound, higher in the middle and lower at both ends. A"
       " solid vertical line marks the mean at the centre. Two dashed vertical lines stand one standard deviation"
       " to the left and one to the right of the mean, and the region between them is lightly shaded and labelled"
       " about two thirds of the measurements. Two further dashed lines stand two standard deviations out on each"
       " side, labelled almost all within two standard deviations. A short double-headed arrow from the mean to the"
       " first dashed line on the right is labelled one standard deviation, s.")

W, H = w(0.85), 2.82
N = 18
X0, BINW = 0.1, 0.238
SIGMA = 3              # one standard deviation, in bars
HEIGHTS = mound(N, 1.4, SIGMA)
YB = 0.85
MEAN_X = X0 + (N / 2) * BINW
SD = SIGMA * BINW
MID = N // 2
assert 0.66 < sum(HEIGHTS[MID - SIGMA:MID + SIGMA]) / sum(HEIGHTS) < 0.7
assert 0.94 < sum(HEIGHTS[MID - 2 * SIGMA:MID + 2 * SIGMA]) / sum(HEIGHTS) < 0.97


@figure("f4-07-histogram-sd", size=(W, H), alt=ALT)
def histogram_sd(c):
    c.view(0, W, 0, H)
    top = YB + 1.55
    c.polygon([(MEAN_X - SD, YB), (MEAN_X + SD, YB), (MEAN_X + SD, top), (MEAN_X - SD, top)], color=None,
              width=0, fill=tint("accent", 0.88))
    bars(c, X0, YB, HEIGHTS, BINW, color="ink", fill=tint("ink", 0.86))
    axis(c, X0 - 0.05, X0 + N * BINW + 0.05, YB)

    c.segment((MEAN_X, YB), (MEAN_X, top + 0.24), color="ink", width=1.2)
    c.text((MEAN_X, top + 0.35), "mean", size="footnotesize")
    y1, y2 = YB - 0.14, YB - 0.5
    for sgn in (-1, 1):
        c.segment((MEAN_X + sgn * SD, y1 - 0.06), (MEAN_X + sgn * SD, top), color="ink", width=0.9, dash="dashed")
        c.segment((MEAN_X + sgn * 2 * SD, y2 - 0.06), (MEAN_X + sgn * 2 * SD, YB + 0.75),
                  color="mutedtext", width=0.9, dash="dashed")

    c.path([(MEAN_X, top), (MEAN_X + SD, top)], color="ink", width=1.0, arrow="<->")
    c.text((MEAN_X + SD / 2, top + 0.11), r"one $s$", size="footnotesize")
    c.path([(MEAN_X - SD, y1), (MEAN_X + SD, y1)], color="accent", width=1.0, arrow="<->")
    c.text((MEAN_X, y1 - 0.12), "about two thirds", size="footnotesize", color="accent")
    c.path([(MEAN_X - 2 * SD, y2), (MEAN_X + 2 * SD, y2)], color="mutedtext", width=1.0, arrow="<->")
    c.text((MEAN_X, y2 - 0.12), "almost all within two standard deviations", size="footnotesize", color="mutedtext")
