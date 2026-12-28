"""F4, Chapter 6, fig:opening-plate. The same eight numbers twice. On the left a bar of the mean with an error bar,
which looks like one tidy group. On the right every point, which shows two clumps the bar hid.
"""

import statistics

from _f4_06 import errorbar, strip, w
from bhb.figlib import figure

DATA = [3, 4, 4, 5, 15, 16, 16, 17]        # mean 10, two clear clumps with a gap at the mean
JIT = [-0.16, 0.16, -0.08, 0.08, 0.0, -0.14, 0.14, -0.05]

ALT = ("Two panels of the same eight measurements, each with a dashed line at the mean. The left panel, headed the"
       " bar, shows one bar rising to a mean of ten with an error bar on top, so the group looks like a single"
       " middling lump. The right panel, headed the data, shows every one of the eight points plotted up the same"
       " scale. Four points sit low, near three to five, and four points sit high, near fifteen to seventeen, with"
       " nothing in the middle. The mean of ten falls in the empty gap between the two clumps, where no measurement"
       " lies. The bar hid the split that the points reveal.")


@figure("f4-06-opening-plate", size=(w(0.97), 3.0), panels=2, cols=2, aspect="auto", alt=ALT)
def opening_plate(left, right):
    mean, sd = statistics.fmean(DATA), statistics.stdev(DATA)
    for c in (left, right):
        c.axes(0, 2.8, 0, 20.5, xlabel="", ylabel=r"\text{value}", xticks=(), yticks=(0, 5, 10, 15, 20))
        c.segment((0, mean), (2.0, mean), color="mutedtext", width=0.8, dash="dashed")
        c.text((2.0, mean), "mean", pos="right", color="mutedtext")

    errorbar(left, 1.0, mean, sd, half=0.42)
    left.caption = "the bar"

    strip(right, 1.0, DATA, JIT, r=2.2)
    right.caption = "the data"
