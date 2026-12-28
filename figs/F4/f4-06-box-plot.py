"""F4, Chapter 6, fig:box-plot. The parts of a box plot, named. The box spans the lower to the upper quartile, the
line inside is the median, the whiskers reach the far values in range, and a point beyond sits on its own.
"""

from _f4_06 import box, quartiles, strip, w
from bhb.figlib import figure

DATA = [2, 5, 6, 7, 8, 9, 10, 12, 20]          # the nine values of the section before, the largest moved from 14 to 20
JIT = [0.0, -0.1, 0.1, -0.1, 0.1, -0.1, 0.1, 0.0]
lo, q1, median, q3, hi = quartiles(DATA)
FENCE = q3 + 1.5 * (q3 - q1)                   # 19.25: a value above it is far from the box
NEAR, FAR = [v for v in DATA if v <= FENCE], [v for v in DATA if v > FENCE]
hi = max(NEAR)                                 # the upper whisker ends at the largest value that is not far
FIVE = (lo, q1, median, q3, hi)
X = 1.05                                       # the column of the box

ALT = ("A box plot with every part named, drawn up a scale of value from zero to twenty. A box runs from the lower"
       " quartile at five and a half to the upper quartile at eleven, and a thick line across the box at eight marks"
       " the median. A thin whisker runs down from the box to the smallest in-range value at two and up to the"
       " largest in-range value at twelve, each ending in a short cap. One point sits well above the upper cap, at"
       " twenty, labelled a far value. To the right, the same nine measurements are drawn as separate points so the"
       " reader can match the box to the data it summarises. Labels point to the lower quartile, the median, the"
       " upper quartile, the whiskers and the far value.")


@figure("f4-06-box-plot", size=(w(0.85), 3.5), aspect="auto", alt=ALT)
def box_plot(c):
    c.axes(0, 5.6, 0, 21.5, xlabel="", ylabel=r"\text{value}", xticks=(), yticks=(0, 5, 10, 15, 20))
    box(c, X, FIVE, half=0.45)
    for v in FAR:
        c.point((X, v), r=2.2, color="accent")                 # the far value, on its own above the upper cap
    c.text((X, -1.3), "\\strut box plot")

    # the raw points, matched to the box
    for values, colour in ((NEAR, "ink"), (FAR, "accent")):
        strip(c, 4.7, values, JIT, color=colour, r=2.2)
    c.text((4.7, -1.3), "\\strut the data")

    # the labels, each with a short line to its part
    for reach, v, words, y in ((0.24, hi, "whisker", hi + 1.2), (0.47, q3, "upper quartile", q3 - 0.4),
                               (0.47, median, "median", median), (0.47, q1, "lower quartile", q1),
                               (0.24, lo, "whisker", lo)):
        c.segment((X + reach + 0.04, v), (1.75, y), color="muted", width=0.6)
        c.text((1.75, y), words, pos="right", color="ink" if words == "median" else "mutedtext")
    c.text((1.75, FAR[0]), "a far value", pos="right", color="accent")
