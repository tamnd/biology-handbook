"""F9, Chapter 13, fig:f9-13-atlas-rows (05-dayhoffs-book-and-the-protein-bank.md). The start of cytochrome c in three animals, with the letters of the Atlas of 1965."""

from _f9_13 import CYTOCHROME, RED, rect, say, w
from bhb.figlib import figure

W, H = w(1), 1.72
X0, CELL, Y0, STEP = 0.72, 0.160, 1.06, 0.30


@figure("f9-13-atlas-rows", size=(W, H), aspect="equal",
        alt="Three rows of capital letters, one row each for human, horse and hen, under a ruler from 1 to 20. Positions where the three do not all agree stand in "
        "shaded columns: positions 3, 11, 12 and 15. At the right, three boxes give the differences in the whole chain of 104 letters: human and horse 12, "
        "human and hen 11, horse and hen 9.")
def atlas_rows(c):
    c.view(0, W, 0, H)
    names = list(CYTOCHROME)
    for i in range(20):
        x = X0 + (i + 0.5) * CELL
        if len({CYTOCHROME[n][i] for n in names}) > 1:
            rect(c, x - CELL / 2, Y0 - 2 * STEP - 0.15, x + CELL / 2, Y0 + 0.15, fill=RED, color=None)
        for k, n in enumerate(names):
            say(c, x, Y0 - k * STEP, r"\texttt{" + CYTOCHROME[n][i] + "}")
        if i in (0, 4, 9, 14, 19):
            say(c, x, Y0 + 0.44, str(i + 1))
            c.segment((x, Y0 + 0.24), (x, Y0 + 0.31), color="ink", width=0.9)
    c.segment((X0 + CELL / 2, Y0 + 0.24), (X0 + 19.5 * CELL, Y0 + 0.24), color="ink", width=0.9)
    for k, n in enumerate(names):
        say(c, X0 - 0.10, Y0 - k * STEP, n, pos="left")
    x = 4.04
    say(c, (x + W - 0.03) / 2, Y0 + 0.44, "all 104 letters")
    for k, (t, n) in enumerate((("human, horse", 12), ("human, hen", 11), ("horse, hen", 9))):
        y = Y0 - k * STEP
        rect(c, x, y - 0.13, W - 0.03, y + 0.13, fill="white", color="ink", width=0.8)
        say(c, x + 0.04, y, t, pos="right")
        say(c, W - 0.06, y, r"\textbf{%d}" % n, pos="left")
    say(c, X0 + 10 * CELL, 0.12, "shaded: the three rows do not agree")
