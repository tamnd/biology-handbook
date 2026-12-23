"""F1, Chapter 2, fig:opening-plate. Two counts of the cells in one human body on a number line: a sharp 37.2 trillion
with no bar, and about 30 trillion with a range.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-opening-plate", size=(w(1), 2.4), aspect="auto",
        alt="A number line of the count of cells in one human body, in trillions, from 20 to 40. The reading of 2013"
            " is a single sharp point at 37.2 trillion with no bar around it. The reading of 2016 is a point at 30"
            " trillion with a wide bracket across it, from about 20 to about 40, marked give or take.")
def opening_plate(c):
    c.text((30, 2.1), "cells in one human body (trillions)", pos="center", size="footnotesize", color="muted")
    c.number_line(20, 40, step=5, y=0, size="footnotesize")
    # 2013: a sharp point, no bar
    c.segment((37.2, 0), (37.2, 1.0), color="ink", width=0.6, dash="dashed")
    c.point((37.2, 1.0), color="ink", r=2.6)
    c.text((37.2, 1.1), "37.2 trillion", pos="above", size="small")
    c.text((34.0, 1.5), "2013: one sharp point", pos="center", size="footnotesize", color="muted")
    # 2016: a range
    c.segment((20, -1.1), (40, -1.1), color="accent", width=1.4)
    c.tick((20, -1.1), (0, 1), length=7, color="accent")
    c.tick((40, -1.1), (0, 1), length=7, color="accent")
    c.segment((30, 0), (30, -1.1), color="accent", width=0.6, dash="dashed")
    c.point((30, -1.1), color="accent", r=2.6)
    c.text((30, -1.2), "about 30, give or take", pos="below", size="small", color="accent")
    c.text((30, -1.9), "2016: an honest range", pos="below", size="footnotesize", color="muted")
