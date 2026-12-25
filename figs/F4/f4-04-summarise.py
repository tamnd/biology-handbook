"""F4, Chapter 4, fig:summarise. The cure in two steps. First collapse the many looks at each mouse to one number,

its mean. Then compare those numbers across mice. The count is the number of mice, and the error bar, built from
three numbers, is honestly wide.
"""

from _f4_04 import CODE, MOUSE, cells, errorbar, mouse, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A two-step diagram. In the first step, headed one number per unit, three rows each show a mouse on the left"
       " with a spray of cell dots, an arrow, and a single dot on the right marked the mean of this mouse. In the"
       " second step, headed compare the units, the three single dots from the treated mice are gathered in one"
       " column and the three from the dummy mice in another column, with a short wide error bar on each column and"
       " a bracket reading n equals three per side. A note at the bottom reads the spread is the spread of mice, not"
       " of cells.")

YS = [8.4, 6.6, 4.8]


@figure("f4-04-summarise", size=(w(0.85), 3.4), aspect="equal", alt=ALT)
def summarise(c):
    c.text((2.6, 9.6), "step 1: one number per unit", pos="center", size="footnotesize")
    for k, y in enumerate(YS):
        mouse(c, 1.3, y, s=0.55, color=MOUSE[k])
        cells(c, 2.7, y, n=10, spread=0.5, color=MOUSE[k], seed=k)
        c.segment((3.4, y), (4.1, y), color="muted", width=0.9, arrow="->")
        c.point((4.5, y), r=2.2, color=MOUSE[k])
    c.text((4.5, 3.9), "the mean", pos="center", size="scriptsize", color="mutedtext")
    c.text((4.5, 3.5), "of each mouse", pos="center", size="scriptsize", color="mutedtext")

    c.segment((5.6, 1.5), (5.6, 9.2), color="muted", width=0.8, dash="dashed")

    c.text((8.0, 9.6), "step 2: compare the units", pos="center", size="footnotesize")
    treated = [(7.1, 7.1), (7.1, 7.9), (7.1, 6.5)]
    dummy = [(9.0, 5.0), (9.0, 5.8), (9.0, 4.6)]
    for k, (x, y) in enumerate(treated):
        c.point((x, y), r=2.0, color=MOUSE[k])
    for k, (x, y) in enumerate(dummy):
        c.point((x, y), r=2.0, color="mutedtext")
    errorbar(c, 7.1, 7.1, 0.9, color="ink")
    errorbar(c, 9.0, 5.1, 0.9, color="ink")
    c.text((7.1, 5.0), "treated", pos="center", size="scriptsize")
    c.text((9.0, 3.3), "dummy", pos="center", size="scriptsize")
    c.text((8.0, 2.4), "n = 3 per side", pos="center", size="footnotesize")
    c.text((5.0, 0.8), "the spread is the spread of mice, not of cells", pos="center", size="scriptsize",
           color="mutedtext")
