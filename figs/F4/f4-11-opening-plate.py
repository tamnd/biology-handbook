"""F4, Chapter 11, fig:opening-plate. The same gap between two means told two ways. On the left the groups are tight,
so the gap stands clear. On the right the same means sit the same distance apart, but each group spreads so wide that
the gap is lost in the scatter.
"""

from _f4_11 import CODE, column, mean_line, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels, each with a control group and a treated group drawn as a column of points, with a short line at"
       " the mean of each group. The left panel, headed a clear gap, has two tight columns: the treated points sit"
       " well above the control points, and the gap between the two means is far wider than the scatter within either"
       " group. The right panel, headed a gap buried in spread, has the same two means the same distance apart, but"
       " each column is spread so wide that the two clouds of points overlap and the gap is lost in the scatter. The"
       " same gap between the means tells a different story depending on how wide the groups spread.")

CTRL_TIGHT = [7.3, 8.0, 8.6, 7.7, 8.4]
TREAT_TIGHT = [12.4, 13.1, 13.6, 12.7, 13.2]
CTRL_WIDE = [5.0, 8.0, 11.0, 6.5, 9.5]
TREAT_WIDE = [10.0, 13.0, 16.0, 11.5, 14.5]
JIT = [-0.12, 0.12, -0.05, 0.06, 0.0]
VLO, VHI, Y0, Y1 = 0, 20, 0.6, 5.6
XC, XT = 0.7, 1.9


def panel(c, ctrl, treat, title):
    c.axes(0, 2.6, VLO, VHI, xlabel="", ylabel=r"\text{measurement}", xticks=(), yticks=(0, 10, 20))
    column(c, XC, ctrl, Y0, Y1, VLO, VHI, JIT, color="muted")
    column(c, XT, treat, Y0, Y1, VLO, VHI, JIT, color="ink")
    mc = mean_line(c, XC, sum(ctrl) / len(ctrl), Y0, Y1, VLO, VHI, color="muted")
    mt = mean_line(c, XT, sum(treat) / len(treat), Y0, Y1, VLO, VHI, color="ink")
    c.segment((XT + 0.5, mc), (XT + 0.5, mt), color="accent", width=0.9, dash="dotted")
    c.text((XC, VLO), "control", pos="below", size="scriptsize", color="mutedtext")
    c.text((XT, VLO), "treated", pos="below", size="scriptsize", color="mutedtext")
    c.caption = title


@figure("f4-11-opening-plate", size=(w(0.97), 3.1), panels=2, cols=2, aspect="auto", alt=ALT)
def opening_plate(left, right):
    panel(left, CTRL_TIGHT, TREAT_TIGHT, "a clear gap")
    panel(right, CTRL_WIDE, TREAT_WIDE, "a gap buried in spread")
