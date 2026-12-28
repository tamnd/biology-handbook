"""F4, Chapter 6, fig:same-bar-four. Four data sets with the same mean and the same spread, so the same bar, yet
four different shapes. The bars on the left are copies of each other; the points on the right are not.
"""

import statistics

from _f4_06 import errorbar, strip, w
from bhb.figlib import figure

PATTERNS = {
    "A": [-3.0, -1.4, -0.7, -0.2, 0.2, 0.7, 1.4, 3.0],          # a bell
    "B": [-3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 3.5],          # an even spread
    "C": [-3.0, -2.8, -2.5, -2.3, 2.3, 2.5, 2.8, 3.0],          # two clumps
    "D": [-1.1, -1.0, -0.9, -0.8, -0.7, -0.6, -0.5, 5.6],       # low with one far point
}
MEAN, SD = 10.0, 2.6
JIT = [-0.14, 0.14, -0.07, 0.07, 0.0, -0.12, 0.12, -0.05]
XS = {"A": 0.6, "B": 1.5, "C": 2.4, "D": 3.3}


def shaped(dev):
    """Centre a pattern, rescale it to the common spread, and shift it to the common mean, so every group shares the
    same mean and the same standard deviation."""
    m = statistics.fmean(dev)
    cen = [d - m for d in dev]
    s = statistics.pstdev(cen)
    return [MEAN + SD * d / s for d in cen]

ALT = ("Two panels about four data sets A, B, C and D. The left panel, headed the bars, shows four bars of equal"
       " height rising to a mean of ten, each with the same error bar, so the four groups look identical. The right"
       " panel, headed the data, shows the same four groups as columns of points up the same scale. Group A is a bell"
       " from about five to about fifteen, with most of its points near ten. Group B is spread evenly from about six"
       " to fourteen. Group C splits into two clumps, one near seven and one near thirteen, with a gap at ten. Group"
       " D sits near nine with one far point near seventeen that drags the mean up to ten. Same mean, same spread,"
       " same bar, four different shapes.")


@figure("f4-06-same-bar-four", size=(w(1.0), 3.2), panels=2, cols=2, aspect="auto", alt=ALT)
def same_bar_four(left, right):
    for c in (left, right):
        c.axes(0, 3.9, 0, 18, xlabel="", ylabel=r"\text{value}", xticks=(), yticks=(0, 5, 10, 15))
        for name, x in XS.items():
            c.text((x, 0), name, pos="below", gap=4)

    for name, x in XS.items():
        values = shaped(PATTERNS[name])
        errorbar(left, x, statistics.fmean(values), statistics.stdev(values), half=0.28)
        strip(right, x, values, JIT, r=1.7)
    left.caption = "the bars"
    right.caption = "the data"
