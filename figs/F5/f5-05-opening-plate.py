"""F5, Chapter 5, fig:f5-05-opening-plate. Two cultures of yeast on table sugar for six days: a drawing of the wells and
the densities of our calculation.

The growth rule is that of Sanchez and Gore (2013) for a culture of makers: one day has 23.5 hours, of which the first 3 are
a wait. Then each cell line grows at 0.31 per hour below 276 cells per microlitre and at 0.47 per hour above, with room for
83,341. One part in 667 goes on to the next day. The numbers below are the ends of the days."""

import math

from _f5_05 import CODE, Plot, w, well  # noqa: F401
from bhb.figlib import figure

ALT = ("On the left a drawing of two rows of seven round wells, for days 0 to 6. In the upper row the wells grow paler,"
       " and in the lower row they grow darker. On the right a graph with one line for each row, on a logarithmic axis"
       " from 100 to 100,000 cells in one microlitre. One line falls from 300 to 122. The other climbs from 600 to"
       " 15,236. A dashed level at 430 lies between the two starts.")
LOW = (300, 258, 222, 191, 164, 142, 122)
HIGH = (600, 709, 910, 1323, 2304, 5156, 15236)


def shade(n):
    return (math.log10(n) - 2) / 2.4


@figure("f5-05-opening-plate", size=(w(1), 2.2), alt=ALT)
def opening(c):
    c.view(0, 5.17, 0, 2.08)
    step, r = 0.32, 0.135
    c.rounded_rect(0.0, 0.42, 2.42, 1.72, 0.08, color="muted", width=0.9)
    for y, row, words in ((1.3, LOW, "from 300 cells"), (0.68, HIGH, "from 600 cells")):
        c.text((0.08, y + 0.27), "\\strut " + words, pos="right", gap=0)
        for k, n in enumerate(row):
            well(c, 0.25 + step * k, y, r, shade(n))
    for k in range(7):
        c.text((0.25 + step * k, 0.28), str(k), size="footnotesize")
    c.text((1.21, 0.1), "\\strut day")
    p = Plot(c, (3.15, 4.95, 0.42, 1.72), (0, 6), (100, 100000), log=True)
    p.frame((0, 2, 4, 6), (100, 1000, 10000, 100000), "day", "cells per microlitre", xdrop=0.32)
    p.line([(0, 430), (6, 430)], color="muted", width=0.9, dash="dashed")
    for row in (HIGH, LOW):
        p.line(list(enumerate(row)), color="accent", width=1.4)
