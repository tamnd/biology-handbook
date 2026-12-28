"""F4, Chapter 6, fig:summary. The chapter on one picture. Leave the bare bar behind; draw every point, then read the
middle and the spread off a box plot beside it.
"""

import statistics

from _f4_06 import box, errorbar, quartiles, strip, w
from bhb.figlib import figure

DATA = [3, 4, 5, 6, 7, 7, 8, 9, 10, 13]
JIT = [-0.12, 0.12, -0.08, 0.08, -0.12, 0.12, -0.08, 0.08, -0.05, 0.0]

ALT = ("A single picture of the habit of looking first. On the left a plain bar with an error bar is crossed out by"
       " two strokes, marked bar, not enough. An arrow points right to the same data drawn two better ways: a column"
       " of every point, and beside it a box plot whose box is marked the middle half, whose inside line is marked"
       " the median, and whose whiskers reach the smallest and largest values. A line across the top reads look at"
       " the data before any test. A note below reads every point, then the median and the spread.")


@figure("f4-06-summary", size=(w(0.9), 3.2), aspect="auto", alt=ALT)
def summary(c):
    c.text((4.3, 16.3), "look at the data before any test")
    for x0, x1 in ((0.2, 2.0), (3.6, 8.4)):                                    # the zero of the common scale
        c.segment((x0, 0), (x1, 0), color="muted", width=0.8)

    # the bar, crossed out
    errorbar(c, 1.1, statistics.fmean(DATA), statistics.stdev(DATA), half=0.45, color="mutedtext")
    c.segment((0.35, 0.6), (1.85, 11.2), color="accent", width=1.4)
    c.segment((0.35, 11.2), (1.85, 0.6), color="accent", width=1.4)
    c.text((1.1, -0.9), "\\strut bar")
    c.text((1.1, -2.0), "\\strut not enough", color="accent")

    c.segment((2.35, 6.0), (3.35, 6.0), color="muted", width=1.1, arrow="->")

    # the same data, every point and the box plot
    five = quartiles(DATA)
    strip(c, 4.2, DATA, JIT, r=2.0)
    c.text((4.2, -0.9), "\\strut every point")
    box(c, 6.7, five, half=0.45)
    c.text((6.7, -0.9), "\\strut box plot")
    c.text((6.22, five[2]), "median", pos="left", color="mutedtext")
    c.brace((7.25, five[3]), (7.25, five[1]), "middle half", math=False, color="mutedtext")
    c.text((5.6, -2.9), "every point, then the median and the spread", color="mutedtext")
