"""F1, Chapter 2, fig:opening-plate. Two counts of the cells in one human body on a number line: a sharp 37.2 trillion
with no bar, and about 30 trillion with a range.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-opening-plate", size=(w(1), 1.8), aspect="equal",
        alt="A number line of the count of cells in one human body, running from 20 trillion to 40 trillion."
            " Two readings sit on it. The first, from 2013, is a single sharp point at 37.2 trillion, with no"
            " bar around it. The second, from 2016, is a point at 30 trillion, below the line, with a wide"
            " bracket across it, from about 20 to about 40 trillion, marked give or take.")
def opening_plate(c):
    def X(v):                  # the unit of the canvas is one inch
        return 0.25 * (v - 20)

    # the line, with its numbers below it
    c.segment((-0.1, 0), (5.1, 0), arrow="<->", width=0.9)
    for v in range(20, 41, 5):
        c.tick((X(v), 0), (0, 1), length=5)
        c.text((X(v), -0.04), str(v), pos="below", size="footnotesize")
    c.text((X(20), 0.62), "cells in one human body (trillions)", pos="right", size="footnotesize",
           color="mutedtext", gap=0)
    # 2013: a sharp point, no bar
    c.segment((X(37.2), 0), (X(37.2), 0.3), width=0.6, dash="dashed")
    c.point((X(37.2), 0.3), r=2.6)
    c.text((X(37.2), 0.47), "\\strut 37.2 trillion", size="small")
    c.text((X(37.2), 0.65), "\\strut 2013: one sharp point", size="footnotesize", color="mutedtext")
    # 2016: a range
    y = -0.5
    c.segment((X(20), y), (X(40), y), color="accent", width=1.4)
    for v in (20, 40):
        c.segment((X(v), y - 0.07), (X(v), y + 0.07), color="accent", width=1.4)
    c.segment((X(30), -0.22), (X(30), y), color="accent", width=0.6, dash="dashed")
    c.point((X(30), y), color="accent", r=2.6)
    c.text((X(30), y - 0.18), "\\strut about 30, give or take", size="small", color="accent")
    c.text((X(30), y - 0.36), "\\strut 2016: an honest range", size="footnotesize", color="mutedtext")
