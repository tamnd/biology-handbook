"""F4, Chapter 9, fig:null-distribution. The null distribution of the difference of means over all twenty deals of
the labels, as a histogram. The observed result sits alone at the far right.
"""

from _f4_09 import CODE, NULL, histogram, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A histogram of the difference of group means over all twenty deals of the labels. The horizontal axis runs"
       " from minus nine to plus nine millimetres in steps of two; the vertical axis is the number of deals, from"
       " zero to three. The bars, from left to right, have heights one, one, two, three, three, three, three, two,"
       " one, one, so the shape is a symmetric mound centred on zero with no bar exactly at zero. The far right bar,"
       " at plus nine, is shaded and an arrow above it reads observed, nine millimetres. That bar is the only deal as"
       " wide as the real result.")

X0, DX, Y0, HBAR, HALF = 0.34, 0.68, 0.4, 1.3, 0.26


@figure("f4-09-null-distribution", size=(w(0.85), 3.0), aspect="auto", alt=ALT)
def null_distribution(c):
    c.axes(0, 6.95, 0, 4.8, xlabel=r"\text{difference of means (mm)}", ylabel=r"\text{number of deals}",
           xticks=(), yticks=(0, 1, 2, 3))
    xs = histogram(c, NULL, X0, DX, Y0, HBAR, HALF, shade=(9,))
    for (val, _cnt), x in zip(NULL, xs):
        c.text((x, Y0 - 0.18), f"{val:+d}", pos="below", size="scriptsize", color="mutedtext")
    xobs = xs[-1]
    c.path([(xobs - 0.9, 3.4), (xobs - 0.1, Y0 + HBAR + 0.15)], color="accent", width=1.0, arrow="->")
    c.text((xobs - 1.0, 3.7), "observed", pos="left", size="scriptsize", color="accent")
    c.text((xobs - 1.0, 3.2), "9 mm", pos="left", size="scriptsize", color="accent")
