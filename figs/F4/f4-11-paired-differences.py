"""F4, Chapter 11, fig:paired-differences. Eight littermate pairs. Drawn as two groups the wide scatter hides the
effect; drawn as the within-pair differences the scatter cancels and the gain stands clear above zero.
"""

from _f4_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels about eight pairs of littermate mice. The left panel, headed the two groups, has a control column"
       " and a treated column of weight-gain points in grams, each spread widely from about 20 to 29, with a thin"
       " line joining each control point to its treated littermate. Every joining line slopes gently upward, so the"
       " treated mouse of each pair gained a little more than its control, but the wide scatter of the columns hides"
       " this because the columns overlap almost completely. The right panel, headed the differences, shows the eight"
       " within-pair differences as one column of points, all bunched tightly between 0.7 and 1.4 grams, well above a"
       " marked line at zero. The caption notes the wide spread of the two columns cancels in the differences, which"
       " are tight and clearly above zero.")

CONTROL = [24.0, 21.0, 27.0, 22.0, 28.0, 20.5, 26.0, 23.0]
DIFFS = [1.3, 0.9, 1.2, 0.7, 1.4, 0.8, 1.2, 0.9]
TREATED = [c + d for c, d in zip(CONTROL, DIFFS)]

XC, XT = 0.7, 1.9
GLO, GHI, GY0, GY1 = 18.0, 31.0, 1.0, 5.6       # left panel, grams
DLO, DHI, DY0, DY1 = -0.2, 1.8, 1.0, 5.6        # right panel, differences
JIT = [-0.1, 0.1, -0.05, 0.08, 0.0, -0.08, 0.06, 0.03]


def gy(v, lo, hi, y0, y1):
    return y0 + (y1 - y0) * (v - lo) / (hi - lo)


@figure("f4-11-paired-differences", size=(w(0.97), 3.2), panels=2, cols=2, aspect="auto", alt=ALT)
def paired_differences(left, right):
    left.axes(0, 2.6, GLO, GHI, xlabel="", ylabel=r"\text{weight gain (g)}", xticks=(), yticks=(20, 25, 30))
    for cv, tv in zip(CONTROL, TREATED):
        yc = gy(cv, GLO, GHI, GY0, GY1)
        yt = gy(tv, GLO, GHI, GY0, GY1)
        left.segment((XC, yc), (XT, yt), color="light", width=0.7)
    for cv in CONTROL:
        left.point((XC, gy(cv, GLO, GHI, GY0, GY1)), color="muted", r=1.6)
    for tv in TREATED:
        left.point((XT, gy(tv, GLO, GHI, GY0, GY1)), color="ink", r=1.6)
    left.text((XC, GLO), "control", pos="below", size="scriptsize", color="mutedtext")
    left.text((XT, GLO), "treated", pos="below", size="scriptsize", color="mutedtext")
    left.caption = "the two groups"

    right.axes(0, 2.0, DLO, DHI, xlabel="", ylabel=r"\text{difference (g)}", xticks=(), yticks=(0, 1))
    y_zero = gy(0.0, DLO, DHI, DY0, DY1)
    right.segment((0.2, y_zero), (1.8, y_zero), color="muted", width=0.8, dash="dotted")
    right.text((1.8, y_zero), "zero", pos="right", size="scriptsize", color="mutedtext")
    for k, d in enumerate(DIFFS):
        right.point((1.0 + JIT[k], gy(d, DLO, DHI, DY0, DY1)), color="ink", r=1.7)
    right.text((1.0, DLO), "treated minus control", pos="below", size="scriptsize", color="mutedtext")
    right.caption = "the differences"
