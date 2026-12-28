"""F4, Chapter 4, fig:summary. The chapter on one picture. Count the units, not the looks: collapse each mouse to

one number and compare the mice, where the honest error bar is wide; the pooled count of cells gives a falsely
narrow bar that lies.
"""

from _f4_04 import DUMMY, MOUSE, TREATED, cells, errorbar, group, mouse, w
from bhb.figlib import figure


def wrong_mark(c, x, y, s):
    """The sign of the wrong path: a triangle with an exclamation mark, in grey, so that the only colours of the figure
    are those of the mice."""
    c.polygon([(x, y + s), (x + 1.1 * s, y - 0.85 * s), (x - 1.1 * s, y - 0.85 * s)], color="mutedtext", width=1.1)
    c.text((x, y - 0.25 * s), "!", color="mutedtext")


ALT = ("A single picture of the unit. Across the top a line reads count the units, not the looks. On the left, three"
       " mice, each with a cloud of cell dots beside it, are bracketed as three units, many looks each. An arrow to"
       " the right, labelled step one, one number per unit, turns each mouse into a single dot. In the middle the"
       " three dots of the treated mice stand in one column and three dots of dummy mice in a second column, each"
       " column with its mean and a wide error bar beside it. A bracket under them reads step two, compare the units,"
       " n equals three per side, the bar is honestly wide. To the right, behind a dashed line, a warning triangle"
       " marks the wrong path, where the cell dots are poured into one heap and pooled as three hundred, drawn with a"
       " falsely narrow error bar and the note the bar lies. A line at the foot reads the spread is the spread of"
       " units.")


@figure("f4-04-summary", size=(w(1.0), 3.3), aspect="equal", alt=ALT)
def summary(c):
    c.text((5.3, 6.45), "count the units, not the looks")

    # left: three mice with their cells
    for k, y in enumerate((5.5, 4.45, 3.4)):
        mouse(c, 0.95, y, s=0.42, color=MOUSE[k])
        cells(c, 2.15, y, n=100, spread=0.42, color=MOUSE[k], seed=k, r=0.7)
    c.brace((2.65, 2.7), (0.1, 2.7))
    c.text((1.4, 2.2), "\\strut three units,", color="mutedtext")
    c.text((1.4, 1.87), "\\strut many looks each", color="mutedtext")

    c.segment((2.85, 4.45), (4.15, 4.45), color="muted", width=0.9, arrow="->")
    c.text((3.5, 4.75), "\\strut step 1", color="mutedtext")
    c.text((3.5, 4.17), "\\strut one number", color="mutedtext")
    c.text((3.5, 3.84), "\\strut per unit", color="mutedtext")

    # middle: compare the units, wide honest bars
    group(c, 4.75, TREATED, lambda v: 3.45 + 0.095 * (v - 27), MOUSE)
    group(c, 6.25, DUMMY, lambda v: 3.45 + 0.095 * (v - 27), ["mutedtext"] * 3)
    c.text((4.9, 3.05), "\\strut treated")
    c.text((6.4, 3.05), "\\strut dummy")
    c.brace((7.0, 2.7), (4.3, 2.7))
    c.text((5.6, 2.2), "\\strut step 2: compare the units")
    c.text((5.6, 1.87), "\\strut n = 3 per side")
    c.text((5.6, 1.54), "\\strut the bar is honestly wide", color="mutedtext")

    # right: the wrong path, a falsely narrow bar
    c.segment((7.75, 1.35), (7.75, 6.05), color="muted", width=0.8, dash="dashed")
    wrong_mark(c, 9.15, 5.6, 0.3)
    cells(c, 9.15, 4.25, n=300, spread=0.85, color="mutedtext", seed=7, r=0.7)
    errorbar(c, 9.15, 2.85, 0.1, color="mutedtext", r=1.5)
    c.text((9.15, 2.2), "\\strut pooled as 300:", color="mutedtext")
    c.text((9.15, 1.87), "\\strut the bar lies", color="mutedtext")

    c.text((5.3, 0.8), "the spread is the spread of units")
