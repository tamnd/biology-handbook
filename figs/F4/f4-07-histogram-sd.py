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

X0, BINW = 0.8, 0.6
N = 13
HEIGHTS = mound(N, 2.6)
YB = 1.0
MEAN_X = X0 + (N / 2) * BINW
SD = 2 * BINW          # one standard deviation drawn as two bins


@figure("f4-07-histogram-sd", size=(w(0.85), 3.0), aspect="auto", alt=ALT)
def histogram_sd(c):
    # shade the central band within one standard deviation
    c.rounded_rect(MEAN_X - SD, YB, MEAN_X + SD, YB + 2.9, 0.02, color="muted", width=0.4, fill=tint("accent", 0.9))
    bars(c, X0, YB, HEIGHTS, BINW, color="ink", fill=tint("ink", 0.86))
    axis(c, X0 - 0.1, X0 + N * BINW + 0.1, YB)

    c.segment((MEAN_X, YB), (MEAN_X, YB + 3.0), color="ink", width=1.2)
    c.text((MEAN_X, YB + 3.05), "mean", pos="above", size="scriptsize")
    for sgn in (-1, 1):
        c.segment((MEAN_X + sgn * SD, YB), (MEAN_X + sgn * SD, YB + 2.7), color="ink", width=0.9, dash="dashed")
        c.segment((MEAN_X + sgn * 2 * SD, YB), (MEAN_X + sgn * 2 * SD, YB + 2.2),
                  color="mutedtext", width=0.8, dash="dashed")

    c.path([(MEAN_X, YB + 1.4), (MEAN_X + SD, YB + 1.4)], color="ink", width=1.0, arrow="<->")
    c.text((MEAN_X + SD / 2, YB + 1.5), r"one $s$", pos="above", size="scriptsize")
    c.text((MEAN_X, YB + 0.5), "about two thirds", pos="center", size="scriptsize", color="accent")
    c.text((MEAN_X, YB - 0.35), "almost all within two standard deviations",
           pos="below", size="scriptsize", color="mutedtext")
