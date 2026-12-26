"""F4, Chapter 12, fig:opening-plate. A pea cross drawn as 160 dots. On the left the counts seen, 132 purple and 28
white. On the right the 120 and 40 a three to one ratio predicts. The gap between 28 and 40 white is the question.
"""

from _f4_12 import CODE, dots, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels about a cross of pea plants. The left panel, headed what we counted, shows a tray of one hundred"
       " and sixty plants drawn as small dots, each dot a plant. The dots split into one hundred and thirty-two"
       " filled dots for purple flowers and twenty-eight open dots for white flowers. The right panel, headed what a"
       " three to one ratio predicts, shows the same one hundred and sixty plants split as the rule of inheritance"
       " would have it, one hundred and twenty purple and forty white. A bracket marks the gap between the"
       " twenty-eight white seen and the forty white predicted. A question across the top reads is the gap chance, or"
       " is the ratio wrong?")

COLS = 10
TOTAL = 160


@figure("f4-12-opening-plate", size=(w(0.96), 3.4), panels=2, cols=2, aspect="auto", alt=ALT)
def opening_plate(left, right):
    dots(left, 0.2, 0.2, COLS, TOTAL, 132)
    left.text((1.37, 4.6), "132 purple, 28 white", pos="center", size="footnotesize")
    left.caption = "what we counted"

    dots(right, 0.2, 0.2, COLS, TOTAL, 120)
    right.text((1.37, 4.6), "120 purple, 40 white", pos="center", size="footnotesize")
    right.brace((3.0, 3.12), (3.0, 4.16), label="the gap", math=False)
    right.caption = "what a three to one ratio predicts"
