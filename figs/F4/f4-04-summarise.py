"""F4, Chapter 4, fig:summarise. The cure in two steps. First collapse the many looks at each mouse to one number,

its mean. Then compare those numbers across mice. The count is the number of mice, and the error bar, built from
three numbers, is honestly wide.
"""

from _f4_04 import DUMMY, MOUSE, TREATED, cells, group, mouse, w
from bhb.figlib import figure

ALT = ("A two-step diagram. In the first step, headed one number per unit, three rows each show a mouse on the left"
       " with a spray of cell dots, an arrow, and a single dot on the right in the colour of that mouse. The three"
       " single dots are marked the mean of each mouse. In the second step, headed compare the units, the three dots"
       " of the treated mice stand in one column and the three dots of the dummy mice in another column, lower down."
       " Beside each column is its mean with a wide error bar. A bracket under both columns reads n equals three per"
       " side. A note at the bottom reads the spread is the spread of mice, not of cells.")


@figure("f4-04-summarise", size=(w(0.85), 3.4), aspect="equal", alt=ALT)
def summarise(c):
    c.text((2.25, 6.6), "\\strut step 1: one number per unit")
    for k, y in enumerate((5.65, 4.4, 3.15)):
        mouse(c, 0.95, y, s=0.42, color=MOUSE[k])
        cells(c, 2.15, y, n=30, spread=0.42, color=MOUSE[k], seed=k, r=1.1)
        c.segment((2.75, y), (3.35, y), color="muted", width=0.9, arrow="->")
        c.point((3.65, y), r=2.2, color=MOUSE[k])
    c.text((3.6, 2.55), "\\strut the mean", color="mutedtext")
    c.text((3.6, 2.22), "\\strut of each mouse", color="mutedtext")

    c.segment((4.75, 1.0), (4.75, 6.75), color="muted", width=0.8, dash="dashed")

    c.text((7.0, 6.6), "\\strut step 2: compare the units")
    group(c, 5.95, TREATED, lambda v: 2.55 + 0.145 * (v - 27), MOUSE)
    group(c, 7.75, DUMMY, lambda v: 2.55 + 0.145 * (v - 27), ["mutedtext"] * 3)
    c.text((6.1, 2.1), "\\strut treated")
    c.text((7.9, 2.1), "\\strut dummy")
    c.brace((8.6, 1.75), (5.4, 1.75), "n = 3 per side", math=False)
    c.text((4.5, 0.45), "the spread is the spread of mice, not of cells", color="mutedtext")
