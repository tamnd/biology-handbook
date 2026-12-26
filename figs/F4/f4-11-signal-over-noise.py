"""F4, Chapter 11, fig:signal-over-noise. The t statistic is the gap between the means over the scatter within the
groups. The same gap counts as a large t when the groups are tight and a small t when they are wide.
"""

from _f4_11 import CODE, column, mean_line, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels, each with a control column and a treated column of points and a line at each mean, with the gap"
       " between the means marked by a bracket of the same height in both. The left panel is headed strong, t is"
       " large: both columns are tight, the points of each group bunch close to their mean, and the bracketed gap is"
       " about three times the scatter within a group, so the treated points sit almost wholly above the control"
       " points. The right panel is headed weak, t is small: the same two means sit the same distance apart, but each"
       " column is spread about three times as wide, so the two clouds overlap heavily and the gap is a small part of"
       " the scatter. Below each panel the t statistic is shown large on the left and near one on the right.")

CTRL_TIGHT = [7.4, 8.0, 8.5, 7.7, 8.3]
TREAT_TIGHT = [12.5, 13.1, 13.5, 12.8, 13.1]
CTRL_WIDE = [4.9, 8.0, 11.0, 6.4, 9.6]
TREAT_WIDE = [9.9, 13.0, 16.1, 11.4, 14.6]
JIT = [-0.12, 0.12, -0.05, 0.06, 0.0]
VLO, VHI, Y0, Y1 = 0, 20, 1.0, 6.0
XC, XT = 0.7, 1.9


def panel(c, ctrl, treat, title, tval):
    c.axes(0, 3.0, VLO, VHI, xlabel="", ylabel=r"\text{measurement}", xticks=(), yticks=(0, 10, 20))
    column(c, XC, ctrl, Y0, Y1, VLO, VHI, JIT, color="muted")
    column(c, XT, treat, Y0, Y1, VLO, VHI, JIT, color="ink")
    mc = mean_line(c, XC, sum(ctrl) / len(ctrl), Y0, Y1, VLO, VHI, color="muted")
    mt = mean_line(c, XT, sum(treat) / len(treat), Y0, Y1, VLO, VHI, color="ink")
    c.brace((XT + 0.45, mc), (XT + 0.45, mt), label=r"\text{gap}", size="scriptsize")
    c.text((XC, VLO - 0.4), "control", pos="below", size="scriptsize", color="mutedtext")
    c.text((XT, VLO - 0.4), "treated", pos="below", size="scriptsize", color="mutedtext")
    c.label((1.5, 0.0), tval, size="footnotesize")
    c.caption = title


@figure("f4-11-signal-over-noise", size=(w(0.97), 3.2), panels=2, cols=2, aspect="auto", alt=ALT)
def signal_over_noise(left, right):
    panel(left, CTRL_TIGHT, TREAT_TIGHT, r"strong, $t$ is large", r"t \approx 8")
    panel(right, CTRL_WIDE, TREAT_WIDE, r"weak, $t$ is small", r"t \approx 1")
