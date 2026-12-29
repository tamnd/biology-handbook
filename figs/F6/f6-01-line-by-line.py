"""F6, Chapter 1, fig:f6-01-line-by-line (02-first-program-prints-a-cell.md). The cell grows row by row."""

from _f6_01 import CELL, printed, say, screen, w
from bhb.figlib import figure

W, H = w(1), 1.70


@figure("f6-01-line-by-line", size=(W, H), aspect="equal",
        alt="Four small screens from left to right. After instruction 2 the screen shows the two rows of the bud. After instruction 3 the row with the ring of the neck is below them. After instruction 5 the upper half of the mother "
            "cell and its nucleus are there. After instruction 7 the whole yeast cell with its bud is on the screen.")
def line_by_line(c):
    c.view(0, W, 0, H)
    wide, step = 1.18, (W - 1.18 - 0.02) / 3
    for i, n in enumerate((2, 3, 5, 7)):
        x = 0.01 + i * step
        g = screen(c, x, 0.46, wide, 1.22)
        printed(c, g, CELL[:n], 0.145, width=1.1)
        say(c, x + wide / 2, 0.12, f"after {n} rows")
        if i < 3:
            c.arrow((x + wide + 0.025, 1.07), (x + step - 0.025, 1.07), width=1.0)
