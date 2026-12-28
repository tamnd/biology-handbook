"""F4, Chapter 11, fig:paired-differences. Eight littermate pairs. Drawn as two groups the wide scatter hides the
effect; drawn as the within-pair differences the scatter cancels and the gain stands clear above zero.
"""

from _f4_11 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels about eight pairs of littermate mice. The left panel, headed the two groups, has a control column"
       " and a treated column of weight-gain points in grams, each spread widely from about 20 to 29, with a thin"
       " line joining each control point to its treated littermate. Every joining line slopes gently upward, so the"
       " treated mouse of each pair gained a little more than its control, but the wide scatter of the columns hides"
       " this because the columns overlap almost completely. The right panel, headed the differences, shows the eight"
       " within-pair differences as one column of points, all bunched tightly between 0.7 and 1.4 grams, well above a"
       " marked line at zero. The wide spread of the two columns cancels in the differences, which are tight and"
       " stand clear above zero.")

CONTROL = [24.0, 21.0, 27.0, 22.0, 28.0, 20.5, 26.0, 23.0]
DIFFS = [1.3, 0.9, 1.2, 0.7, 1.4, 0.8, 1.2, 0.9]
TREATED = [c + d for c, d in zip(CONTROL, DIFFS)]

assert abs(sum(DIFFS) / 8 - 1.05) < 1e-9

XC, XT = 0.7, 1.9
JIT = [-0.1, 0.1, -0.05, 0.08, 0.0, -0.08, 0.06, -0.03]


@figure("f4-11-paired-differences", size=(w(0.95), 3.2), panels=2, cols=2, aspect="auto", alt=ALT)
def paired_differences(left, right):
    frame(left, (0, 2.6), (18, 31), yname=r"\text{weight gain (g)}", yticks=(20, 25, 30))
    for cv, tv in zip(CONTROL, TREATED):
        left.segment((XC, cv), (XT, tv), color="muted", width=0.6)
        left.point((XC, cv), color="muted", r=1.8)
        left.point((XT, tv), color="ink", r=1.8)
    left.text((XC, 18), "control", pos="below", gap=4, color="mutedtext")
    left.text((XT, 18), "treated", pos="below", gap=4, color="mutedtext")
    left.caption = "the two groups"

    frame(right, (0, 2.0), (-0.25, 1.6), yname=r"\text{difference (g)}", yticks=(0, 0.5, 1, 1.5))
    right.segment((0, 0), (2.0, 0), color="muted", width=0.9, dash="dashed")
    right.text((2.0, 0), "zero", pos="above left", color="mutedtext")
    for d, dx in zip(DIFFS, JIT):
        right.point((1.0 + dx, d), color="accent", r=1.9)
    right.text((1.0, -0.25), "treated minus control", pos="below", gap=4, color="mutedtext")
    right.caption = "the differences"
