"""F4, Chapter 13, fig:opening-plate. Four groups of seedlings under four treatments, every plant drawn up one
scale, with a line at each group mean. The question: do these groups differ at all?
"""

from _f4_13 import CODE, groups, w  # noqa: F401
from _f4_page import page, plot
from bhb.figlib import figure

ALT = ("Four columns of points up one scale of shoot height in centimetres, one column for each treatment: a"
       " control, feed A, feed B and feed C. Within each column the five points sit close"
       " together, a narrow bunch. Across the columns the bunches sit at different heights: the control near"
       " thirteen, feed B near fifteen, feed A near seventeen, and feed C near twenty-one. A short"
       " line marks the mean of each group. The gaps between the group means are wide next to the tight spread"
       " inside each group. A heading asks, do these groups differ at all?")

DATA = [
    [11, 12, 13, 14, 15],      # control
    [15, 16, 17, 18, 19],      # feed A
    [13, 14, 15, 16, 17],      # feed B
    [19, 20, 21, 22, 23],      # feed C
]
NAMES = ["control", "feed A", "feed B", "feed C"]
SIZE = (w(0.95), 3.2)


@figure("f4-13-opening-plate", size=SIZE, alt=ALT)
def opening_plate(c):
    wid, _ = page(c, *SIZE)
    c.text((wid / 2 + 0.2, 2.94), "do these groups differ at all?")
    f = plot(c, (0.4, 4.6), (8, 24), (0.35, 0.3, wid - 0.1, 2.6), ylabel="height / cm", yticks=(10, 15, 20))
    groups(f, DATA, r=2.2)
    for x, name in enumerate(NAMES, start=1):
        c.text(f(x, 8), name, pos="below", color="muted")
