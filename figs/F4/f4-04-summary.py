"""F4, Chapter 4, fig:summary. The chapter on one picture. Count the units, not the looks: collapse each mouse to

one number and compare the mice, where the honest error bar is wide; the pooled count of cells gives a falsely
narrow bar that lies.
"""

from _f4_04 import CODE, MOUSE, cells, errorbar, mouse, w  # noqa: F401
from bhb.figlib import figure


def wrong_mark(c, x, y, s=0.5):
    """A small marker for the wrong path, a triangle with an exclamation mark, drawn in muted grey so the figure
    keeps to the series colours."""
    c.spline([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)],
             color="mutedtext", width=1.1, closed=True)
    c.text((x, y - 0.22), "!", pos="center", size="footnotesize", color="mutedtext")

ALT = ("A single picture of the unit. Across the top a question reads count the units, not the looks. On the left,"
       " three mice, each with a spray of cell dots inside it, are bracketed as three units, many looks each. A"
       " downward arrow labelled step one, one number per unit turns each mouse into a single dot. In the middle"
       " the three single dots stand in one column for the treated side and three more in a second column for the"
       " dummy side, bracketed as compare the units, n equals three per side, each column carrying a short wide"
       " error bar. To the right a warning triangle marks the wrong path, where the cell dots are poured into one"
       " heap and counted as three hundred, drawn with a falsely narrow error bar and the note the bar lies. A"
       " banner at the foot reads the spread is the spread of units.")


@figure("f4-04-summary", size=(w(0.75), 3.4), aspect="equal", alt=ALT)
def summary(c):
    c.text((5.0, 9.6), "count the units, not the looks", pos="center", size="footnotesize")

    # left: three mice with cells
    for k, y in enumerate((8.2, 7.0, 5.8)):
        mouse(c, 1.5, y, s=0.5, color=MOUSE[k])
        cells(c, 2.7, y, n=8, spread=0.42, color=MOUSE[k], seed=k)
    c.text((2.1, 4.9), "three units,", pos="center", size="scriptsize", color="mutedtext")
    c.text((2.1, 4.5), "many looks each", pos="center", size="scriptsize", color="mutedtext")

    c.segment((3.7, 7.0), (4.6, 7.0), color="muted", width=0.9, arrow="->")
    c.text((4.15, 7.4), "step 1", pos="above", size="scriptsize", color="mutedtext")

    # middle: compare the units, wide honest bars
    for k, y in enumerate((7.5, 7.0, 6.5)):
        c.point((5.6, y), r=1.8, color=MOUSE[k])
    for k, y in enumerate((4.9, 4.4, 3.9)):
        c.point((6.6, y), r=1.8, color="mutedtext")
    errorbar(c, 5.6, 7.0, 0.8, color="ink")
    errorbar(c, 6.6, 4.4, 0.8, color="ink")
    c.text((6.1, 2.8), "n = 3 per side", pos="center", size="scriptsize")
    c.text((6.1, 2.3), "the bar is honestly wide", pos="center", size="scriptsize", color="mutedtext")

    # right: the wrong path, a falsely narrow bar
    wrong_mark(c, 9.0, 8.4)
    cells(c, 9.0, 6.3, n=18, spread=0.9, color="mutedtext", seed=7)
    errorbar(c, 9.0, 4.4, 0.18, color="mutedtext")
    c.text((9.0, 3.6), "pooled as 300:", pos="center", size="scriptsize", color="mutedtext")
    c.text((9.0, 3.2), "the bar lies", pos="center", size="scriptsize", color="mutedtext")

    c.text((5.0, 0.6), "the spread is the spread of units", pos="center", size="footnotesize")
