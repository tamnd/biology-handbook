"""F6, Chapter 5, fig:f6-05-slice (01). A slice before and after append."""

from _f6_05 import BIRDS, head, row, small, w
from bhb.figlib import figure

W, H = w(1), 3.02
X, B = 1.35, 0.88


def state(c, y, names, words, new=()):
    small(c, 0.22, y, "birds", words, (X - 0.04, y + 0.15), high=0.30, wide=0.72)
    row(c, X, y, names, wide=B, high=0.30, new=new)
    for i, name in enumerate(names):
        BIRDS[name](c, X + (i + 0.5) * B - (0.0 if name != "dove" else -0.05), y + 0.33, 0.50 if name != "egret" else 0.62)


@figure("f6-05-slice", size=(W, H), aspect="equal",
        alt="(a) A small box with the name birds and the words 3 boxes points to a row of three boxes with the "
            "numbers 0, 1 and 2, which hold sparrow, dove, sparrow. (b) The box birds says 4 boxes. The fourth box "
            "has the number 3, stands on a tint and holds egret. Above each box stands its bird.")
def slice_(c):
    c.view(0, W, 0, H)
    head(c, 0.06, 2.86, "(a) before", pos="right")
    state(c, 1.88, ["sparrow", "dove", "sparrow"], "3 boxes")
    head(c, 0.06, 1.32, "(b) after \\texttt{append}", pos="right")
    state(c, 0.26, ["sparrow", "dove", "sparrow", "egret"], "4 boxes", new=(3,))
