"""F4, Chapter 11, fig:opening-plate. The same gap between two means told two ways. On the left the groups are tight,
so the gap stands clear. On the right the same means sit the same distance apart, but each group spreads so wide that
the gap is lost in the scatter.
"""

from _f4_11 import CODE, two_groups, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels, each with a control group and a treated group drawn as a column of points, with a short line at"
       " the mean of each group. The left panel, headed a clear gap, has two tight columns: the treated points sit"
       " well above the control points, and the gap between the two means is far wider than the scatter within either"
       " group. The right panel, headed a gap buried in spread, has the same two means the same distance apart, but"
       " each column is spread so wide that the two clouds of points overlap and the gap is lost in the scatter. The"
       " same gap between the means tells a different story depending on how wide the groups spread.")

CTRL_TIGHT = [7.3, 8.0, 8.6, 7.7, 8.4]
TREAT_TIGHT = [12.4, 13.1, 13.6, 12.7, 13.2]
CTRL_WIDE = [1.0, 8.5, 15.0, 4.5, 11.0]
TREAT_WIDE = [6.5, 13.0, 19.5, 9.0, 17.0]
JIT = [-0.12, 0.12, -0.05, 0.06, 0.0]


@figure("f4-11-opening-plate", size=(w(0.97), 3.1), panels=2, cols=2, aspect="auto", alt=ALT)
def opening_plate(left, right):
    assert two_groups(left, CTRL_TIGHT, TREAT_TIGHT, JIT) == two_groups(right, CTRL_WIDE, TREAT_WIDE, JIT) == (8, 13)
    left.caption = "a clear gap"
    right.caption = "a gap buried in spread"
