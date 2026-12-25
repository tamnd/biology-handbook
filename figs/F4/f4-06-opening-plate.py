"""F4, Chapter 6, fig:opening-plate. The same eight numbers twice. On the left a bar of the mean with an error bar,
which looks like one tidy group. On the right every point, which shows two clumps the bar hid.
"""

from _f4_06 import CODE, errorbar, strip, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels of the same eight measurements. The left panel, headed the bar, shows one bar rising to a mean of"
       " about ten with a short error bar on top, so the group looks like a single middling lump. The right panel,"
       " headed the data, shows every one of the eight points plotted up the same scale. Four points sit low, near"
       " three to five, and four points sit high, near fifteen to seventeen, with nothing in the middle. The mean of"
       " ten falls in the empty gap between the two clumps, where no measurement lies. The bar hid the split that the"
       " points reveal.")

DATA = [3, 4, 4, 5, 15, 16, 16, 17]        # mean 10, two clear clumps with a gap at the mean
JIT = [-0.16, 0.16, -0.08, 0.08, 0.0, -0.14, 0.14, -0.05]
VLO, VHI, Y0, Y1 = 0, 20, 0.6, 5.6


@figure("f4-06-opening-plate", size=(w(0.97), 3.0), panels=2, cols=2, aspect="auto", alt=ALT)
def opening_plate(left, right):
    for c in (left, right):
        c.axes(0, 2.0, VLO, VHI, xlabel="", ylabel=r"\text{value}", xticks=(), yticks=(0, 10, 20))
        c.segment((0, Y0 + (Y1 - Y0) * 10 / 20), (2.0, Y0 + (Y1 - Y0) * 10 / 20),
                  color="light", width=0.6, dash="dotted")
        c.text((2.0, Y0 + (Y1 - Y0) * 10 / 20), "mean", pos="right", size="scriptsize", color="mutedtext")

    errorbar(left, 1.0, 10.0, 6.4, Y0, Y1, VLO, VHI)
    left.caption = "the bar"

    strip(right, 1.0, DATA, Y0, Y1, VLO, VHI, JIT)
    right.caption = "the data"
