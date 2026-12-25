"""F4, Chapter 6, fig:summary. The chapter on one picture. Leave the bare bar behind; draw every point, then read the
middle and the spread off a box plot beside it.
"""

from _f4_06 import CODE, box, strip, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single picture of the habit of looking first. On the left a plain bar with an error bar is crossed through,"
       " marked not enough on its own. An arrow points right to the same data drawn two better ways: a column of"
       " every point, and beside it a box plot whose box is the middle half, whose inside line is the median, and"
       " whose whiskers reach the far values. A banner across the top reads look at the data before any test. A note"
       " below reads every point, then the median and the spread.")

DATA = [3, 4, 5, 6, 7, 7, 8, 9, 10, 13]
FIVE = (3, 5, 7, 9, 13)
JIT = [-0.1, 0.1, -0.06, 0.06, 0.0, -0.08, 0.08, -0.05, 0.05, 0.0]
VLO, VHI, Y0, Y1 = 0, 16, 1.0, 6.2


def errbar(c, x, mean, sd):
    span = Y1 - Y0
    top = Y0 + span * (mean - VLO) / (VHI - VLO)
    d = span * sd / (VHI - VLO)
    c.rounded_rect(x - 0.5, Y0, x + 0.5, top, 0.04, color="mutedtext", width=1.0)
    c.segment((x, top - d), (x, top + d), color="mutedtext", width=0.9)


@figure("f4-06-summary", size=(w(0.9), 3.2), aspect="auto", alt=ALT)
def summary(c):
    c.text((5.0, 7.2), "look at the data before any test", pos="center", size="footnotesize")

    errbar(c, 1.2, 7.0, 2.6)
    c.segment((0.5, 1.4), (1.9, Y1), color="accent", width=1.2)        # the cross-out
    c.text((1.2, 0.5), "not enough", pos="center", size="scriptsize", color="mutedtext")

    c.path([(2.4, 3.6), (3.6, 3.6)], color="muted", width=1.1, arrow="->")

    strip(c, 4.6, DATA, Y0, Y1, VLO, VHI, JIT, r=1.2)
    c.text((4.6, 0.5), "every point", pos="center", size="scriptsize", color="mutedtext")

    box(c, 6.6, FIVE, Y0, Y1, VLO, VHI, half=0.45)
    c.text((6.6, 0.5), "box plot", pos="center", size="scriptsize", color="mutedtext")

    c.text((5.6, 0.0), "every point, then the median and the spread", pos="center", size="scriptsize",
           color="mutedtext")
