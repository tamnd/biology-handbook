"""F4, Chapter 11, fig:signal-over-noise. The t statistic is the gap between the means over the scatter within the
groups. The same gap counts as a large t when the groups are tight and a small t when they are wide.
"""

from _f4_11 import CODE, XG, two_groups, w, welch_t  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels, each with a control column and a treated column of points and a line at each mean, with the gap"
       " between the means marked by an arrow of the same height in both. The left panel is headed strong, t is"
       " large: both columns are tight, the points of each group bunch close to their mean, and the gap is about"
       " five times the standard deviation within a group, so the treated points sit wholly above the control points. The right panel is headed weak, t is small: the same two means sit the same distance apart, but each"
       " column is spread about eight times as wide, so the two clouds overlap heavily and the gap is a small part of"
       " the scatter. A label in each panel gives the t statistic, about eight on the left and about one on the right.")

CTRL_TIGHT = [7.0, 8.0, 9.0, 7.5, 8.5]
TREAT_TIGHT = [11.1, 12.1, 13.0, 11.4, 12.4]
CTRL_WIDE = [0.5, 8.0, 15.5, 4.0, 12.0]
TREAT_WIDE = [5.0, 12.5, 19.5, 7.5, 15.5]
JIT = [-0.12, 0.12, -0.05, 0.06, 0.0]


def panel(c, ctrl, treat, title, t):
    mc, mt = two_groups(c, ctrl, treat, JIT)
    assert round(mt - mc, 9) == 4 and round(welch_t(ctrl, treat)) == t
    c.label((XG + 0.04, (mc + mt) / 2), r"\text{gap}", pos="right")
    c.label((1.65, 20.2), rf"t \approx {t}", pos="center")
    c.caption = title


@figure("f4-11-signal-over-noise", size=(w(0.95), 3.2), panels=2, cols=2, aspect="auto", alt=ALT)
def signal_over_noise(left, right):
    panel(left, CTRL_TIGHT, TREAT_TIGHT, r"strong, $t$ is large", 8)
    panel(right, CTRL_WIDE, TREAT_WIDE, r"weak, $t$ is small", 1)
