"""G1, Chapter 3, fig:too-good. A fit can miss in two directions. The right tail is a count that strays too far; the
left tail, near zero, is a fit too good. Fisher placed Mendel's combined counts in the left tail.
"""

from _g1_03 import CODE, chisq_pdf, w  # noqa: F401
from bhb.figlib import figure, tint


XMAX = 24.0
DF = 10
YSCALE = 18.0
XSCALE = 0.33


def px(x):
    return 0.7 + x * XSCALE


def py(d):
    return d * YSCALE


@figure("g1-03-too-good", size=(w(0.9), 2.9), aspect="auto",
        alt="A single chi-square curve drawn as a broad hump, the chance density of a combined chi-square under a true"
            " ratio. The horizontal axis is the combined chi-square value. The bulk of the curve sits over a middle"
            " range, labelled what chance usually gives. The far right tail is shaded and labelled too much scatter, a"
            " count that strays far from the ratio. The far left tail, near zero, is shaded in the accent colour and"
            " labelled too little scatter, a fit too good. A short downward arrow over the left tail is marked"
            " Mendel's combined counts fall here, by Fisher's reckoning. A note reads a true ratio gives a middling"
            " chi-square, rarely a tiny one.")
def too_good(c):
    xs = [0.05 + 0.08 * i for i in range(int((XMAX - 0.05) / 0.08) + 1)]
    pts = [(px(x), py(chisq_pdf(x, DF))) for x in xs]
    # baseline
    c.segment((px(0), 0), (px(XMAX) + 0.3, 0), color="ink", width=1.0, arrow="->")
    c.text((px(XMAX) + 0.3, 0), "combined chi-square", pos="below", size="footnotesize", color="mutedtext")
    c.spline(pts, color="ink", width=1.2)

    # left tail shaded (too good)
    xl = 4.0
    left = [(px(x), py(chisq_pdf(x, DF))) for x in xs if x <= xl] + [(px(xl), 0), (px(0), 0)]
    c.region(left, color="accent", edge=None)
    # right tail shaded (too much scatter)
    xr = 18.0
    right = [(px(xr), 0)] + [(px(x), py(chisq_pdf(x, DF))) for x in xs if x >= xr] + [(px(XMAX), 0)]
    c.region(right, color="ink", edge=None)

    # labels
    c.text((px(9), py(0.10) + 0.25), "what chance usually gives", pos="center", size="footnotesize",
           color="mutedtext")
    c.text((px(2.0), py(0.015)), "too little scatter:", pos="above", size="footnotesize", color="accent")
    c.text((px(2.0), py(0.015) + 0.4), "a fit too good", pos="above", size="footnotesize", color="accent")
    c.text((px(20.5), py(0.01)), "too much scatter", pos="above", size="footnotesize", color="mutedtext")
    # arrow marking Mendel's position in the left tail
    c.arrow((px(2.2), py(0.07) + 1.0), (px(2.2), py(0.02)), color="accent", width=1.0)
    c.text((px(2.2), py(0.07) + 1.1), "Mendel's combined counts,", pos="above", size="footnotesize",
           color="accent")
    c.text((px(2.2), py(0.07) + 1.5), "by Fisher's reckoning", pos="above", size="footnotesize", color="accent")
    c.text((px(12), py(0.09) + 1.6), "a true ratio gives a middling chi-square, rarely a tiny one", pos="center",
           size="footnotesize", color="mutedtext")
