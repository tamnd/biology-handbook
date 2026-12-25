"""F4, Chapter 6, fig:box-plot. The parts of a box plot, named. The box spans the lower to the upper quartile, the
line inside is the median, the whiskers reach the far values in range, and a point beyond sits on its own.
"""

from _f4_06 import CODE, box, strip, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A box plot with every part named, drawn up a scale of value from zero to twenty-four. A box runs from the"
       " lower quartile at about five and a half to the upper quartile at eleven, and a thick line across the box at"
       " eight marks the median. A thin whisker runs down from the box to the smallest in-range value at two and up"
       " to the largest in-range value at fourteen, each ending in a short cap. One point sits well above the upper"
       " cap, at twenty, labelled a far value. To the right, the same nine measurements are drawn as separate points"
       " so the reader can match the box to the data it summarises. Labels point to the lower quartile, the median,"
       " the upper quartile, the whiskers and the far value.")

FIVE = (2, 5.5, 8, 11, 14)          # smallest, lower quartile, median, upper quartile, largest in range
RAW = [2, 5, 6, 7, 8, 9, 10, 12, 14]
JIT = [0.0, -0.08, 0.08, -0.05, 0.05, -0.08, 0.08, -0.05, 0.05]
VLO, VHI, Y0, Y1 = 0, 24, 0.8, 6.4


def Y(v):
    return Y0 + (Y1 - Y0) * (v - VLO) / (VHI - VLO)


@figure("f4-06-box-plot", size=(w(0.85), 3.4), aspect="auto", alt=ALT)
def box_plot(c):
    c.axes(0, 4.2, VLO, VHI, xlabel="", ylabel=r"\text{value}", xticks=(), yticks=(0, 12, 24))
    box(c, 1.2, FIVE, Y0, Y1, VLO, VHI, half=0.5)
    c.point((1.2, Y(20)), r=1.8)                      # the far value, on its own above the upper cap

    # the raw points, matched to the box
    strip(c, 3.2, RAW, Y0, Y1, VLO, VHI, JIT, hollow=True)
    c.point((3.2, Y(20)), r=1.8, hollow=True)
    c.text((3.2, Y0 - 0.2), "the data", pos="below", size="footnotesize", color="mutedtext")

    # labels
    c.text((0.5, Y(11)), "upper quartile", pos="left", size="scriptsize", color="mutedtext")
    c.text((0.5, Y(8)), "median", pos="left", size="scriptsize")
    c.text((0.5, Y(5.5)), "lower quartile", pos="left", size="scriptsize", color="mutedtext")
    c.text((1.9, Y(13)), "whisker", pos="right", size="scriptsize", color="mutedtext")
    c.text((1.9, Y(20)), "a far value", pos="right", size="scriptsize", color="accent")
