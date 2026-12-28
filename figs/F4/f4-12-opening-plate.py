"""F4, Chapter 12, fig:opening-plate. A pea cross drawn as 160 dots. On the left the counts seen, 132 purple and 28
white. On the right the 120 and 40 a three to one ratio predicts. The gap between 28 and 40 white is the question:
twelve plants, drawn in the accent.
"""

from _f4_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels about a cross of pea plants. The left panel, headed what we counted, shows a tray of one hundred"
       " and sixty plants drawn as small dots, each dot a plant. The dots split into one hundred and thirty-two"
       " filled dots for purple flowers and twenty-eight open dots for white flowers. The right panel, headed what a"
       " three to one ratio predicts, shows the same one hundred and sixty plants split as the rule of inheritance"
       " would have it, one hundred and twenty purple and forty white. Twelve of the open dots on the right are in"
       " the accent, and a bracket marks them as the gap: twelve plants that are white in the prediction and purple"
       " in the count.")

COLS, TOTAL, STEP = 10, 160, 0.17          # dots in a row, plants, inches between two dots
SEEN, RULE = 132, 120                      # purple flowers


def tray(c, purple, seen=None):
    """The plants in rows from the bottom: purple ones filled, white ones hollow. The plants from `purple` up to
    `seen` are in the accent."""
    for k in range(TOTAL):
        gap = seen is not None and purple <= k < seen
        c.point((STEP * (k % COLS), STEP * (k // COLS)), r=2.0, color="accent" if gap else "ink", hollow=k >= purple)


@figure("f4-12-opening-plate", size=(w(0.96), 3.3), panels=2, cols=2, alt=ALT)
def opening_plate(left, right):
    mid, top = STEP * (COLS - 1) / 2, STEP * (TOTAL // COLS - 1)
    for c, purple, name in ((left, SEEN, "132 purple, 28 white"), (right, RULE, "120 purple, 40 white")):
        c.view(-0.35, 2.05, -0.06, top + 0.32)
        tray(c, purple, SEEN if purple < SEEN else None)
        c.text((mid, top + 0.24), name)
    x = STEP * COLS - 0.06
    y0, y1 = STEP * (RULE // COLS) - 0.05, STEP * ((SEEN - 1) // COLS) + 0.05
    right.brace((x, y1), (x, y0), "", color="accent")
    right.text((x + 0.1, (y0 + y1) / 2 + 0.08), "the gap:", pos="right", color="accent")
    right.text((x + 0.1, (y0 + y1) / 2 - 0.08), "12 plants", pos="right", color="accent")
    left.caption = "what we counted"
    right.caption = "what a three to one ratio predicts"
