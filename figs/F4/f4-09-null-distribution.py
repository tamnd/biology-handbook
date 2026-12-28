"""F4, Chapter 9, fig:null-distribution. The null distribution of the difference of means over all twenty deals of
the labels, as a histogram. The observed result sits alone at the far right.
"""

from _f4_09 import CODE, NULL, frame, histogram, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A histogram of the difference of group means over all twenty deals of the labels. The horizontal axis runs"
       " from minus nine to plus nine millimetres in steps of two; the vertical axis is the number of deals, from"
       " zero to three. The bars, from left to right, have heights one, one, two, three, three, three, three, two,"
       " one, one, so the shape is a symmetric mound centred on zero with no bar exactly at zero. The far right bar,"
       " at plus nine, is shaded and an arrow above it reads observed, nine millimetres. That bar is the only deal as"
       " wide as the real result.")

@figure("f4-09-null-distribution", size=(w(0.85), 3.0), aspect="auto", alt=ALT)
def null_distribution(c):
    values = [v for v, _ in NULL]
    frame(c, (-10.4, 10.4), (0, 3.2), xname=r"\text{difference of means (mm)}", yname=r"\text{number of deals}",
          xticks=values, xticklabels=[f"{v:+d}" for v in values], yticks=(0, 1, 2, 3))
    histogram(c, NULL, shade=(9,))
    c.path([(9, 1.75), (9, 1.08)], color="accent", width=1.0, arrow="->")
    c.text((9, 1.98), "9 mm", pos="center", color="accent")
    c.text((9, 2.2), "observed", pos="center", color="accent")
