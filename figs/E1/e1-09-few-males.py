"""E1, Chapter 9, fig:e1-09-few-males (02-contests-and-choice.md). Shares of male and female elephant seals that mated: 4 in
100 males with 85 in 100 females. Data: Le Boeuf and Peterson 1969."""

from _e1_09 import CODE, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure


def square(c, x0, y0, filled, side=4.6):
    box(c, x0, y0, x0 + side, y0 + side, fill=None, width=0.7)
    d = side / 10
    for k in range(100):
        row, col = divmod(k, 10)
        on = k < filled
        c.circle((x0 + d * (col + 0.5), y0 + side - d * (row + 0.5)), 0.155, color="accent" if on else "muted",
                 fill="accent" if on else "white", width=0.7)


@figure("e1-09-few-males", size=(w(1), 6.6 / 2.54), aspect="equal",
        alt="Two squares of one hundred small marks each. In the left square, one hundred males, four marks are filled. In the"
            " right square, one hundred females, eighty-five marks are filled. An arrow leads from left to right.")
def few_males(c):
    sheet(c, 13.4, 6.6)
    square(c, 0.6, 0.2, 4)
    square(c, 8.2, 0.2, 85)
    words(c, 2.9, 5.85, "4 of 100 males")
    words(c, 10.5, 5.85, "85 of 100 females")
    c.arrow((5.4, 4.57), (8.0, 4.57), width=1.2)
    words(c, 6.7, 4.95, "mated with")
