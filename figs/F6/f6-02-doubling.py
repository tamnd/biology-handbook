"""F6, Chapter 2, fig:f6-02-doubling. One cell that doubles every 20 min, against the largest int."""

import math

from _f6_02 import CODE, w  # noqa: F401
from bhb.figlib import figure

LARGEST = 2 ** 63 - 1
RATE = 3 * math.log10(2)                 # powers of ten in one hour
FULL_AT = 63 / 3
assert abs(FULL_AT - 21) < 1e-9 and 2 ** 62 <= LARGEST < 2 ** 63
TOP = math.log10(LARGEST)


@figure("f6-02-doubling", size=(w(1), 2.75), aspect="auto",
        alt="A graph of the number of cells against time in hours, from 0 to 24. The vertical axis is a logarithmic"
            " scale from 1 to ten to the power 20. A straight line rises from one cell at 0 hours. A dashed horizontal"
            " line near the top marks the largest int, and the rising line meets it at 21 hours. Beyond that point the"
            " line goes on dashed.")
def doubling(c):
    c.axes(0, 24, 0, 20, xlabel="", ylabel="", xticks=[0, 3, 6, 9, 12, 15, 18, 21, 24], yticks=[0, 5, 10, 15, 20],
           yticklabels=["1", "10^{5}", "10^{10}", "10^{15}", "10^{20}"])
    c.segment((0, TOP), (24, TOP), color="ink", width=1.0, dash="dashed")
    c.segment((0, 0), (FULL_AT, RATE * FULL_AT), color="accent", width=2.0)
    c.segment((FULL_AT, RATE * FULL_AT), (22, RATE * 22), color="accent", width=1.4, dash="dashed")
    c.segment((21, 0), (21, TOP), color="muted", width=0.7, dash="dotted")
    c.point((21, TOP), color="accent", r=2.6)
    c.text((8, TOP), "the largest \\texttt{int}", pos="below", size="small")
    c.text((12.2, 9.2), "doubles every 20 min", pos="right", size="small")
    c.text((0.4, 21.6), "cells", pos="right", size="small")
    c.text((12, -3.6), "time in hours", size="small")
