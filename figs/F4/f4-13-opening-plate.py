"""F4, Chapter 13, fig:opening-plate. Four groups of seedlings under four treatments, every plant drawn up one
scale, with a line at each group mean. The question: do these groups differ at all?
"""

from _f4_13 import CODE, groups, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four columns of points up one scale of shoot height in centimetres, one column for each treatment: a"
       " control, fertiliser A, fertiliser B and fertiliser C. Within each column the five points sit close"
       " together, a narrow bunch. Across the columns the bunches sit at different heights: the control near"
       " thirteen, fertiliser B near fifteen, fertiliser A near seventeen, and fertiliser C near twenty-one. A short"
       " line marks the mean of each group. The gaps between the group means are wide next to the tight spread"
       " inside each group. A heading asks, do these groups differ at all?")

DATA = [
    [11, 12, 13, 14, 15],      # control
    [15, 16, 17, 18, 19],      # feed A
    [13, 14, 15, 16, 17],      # feed B
    [19, 20, 21, 22, 23],      # feed C
]
NAMES = ["control", "A", "B", "C"]
XS = [1.0, 2.0, 3.0, 4.0]
JIT = [-0.14, 0.14, -0.07, 0.07, 0.0]
VLO, VHI = 8, 25


@figure("f4-13-opening-plate", size=(w(0.95), 3.2), aspect="auto", alt=ALT)
def opening_plate(c):
    c.axes(0.3, 4.9, VLO, VHI, xlabel="", ylabel=r"\text{height / cm}", xticks=(), yticks=(10, 15, 20, 25),
           origin=(0.3, VLO))
    c.text((2.6, 26.4), "do these groups differ at all?", pos="center", size="footnotesize")
    groups(c, XS, DATA, VLO, VHI, VLO, VHI, JIT)
    for x, name in zip(XS, NAMES):
        c.text((x, VLO - 0.9), name, pos="below", size="footnotesize", color="mutedtext")
