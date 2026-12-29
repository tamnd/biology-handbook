"""F6, Chapter 5, fig:f6-05-one-row (02). Two names for one row, and a real copy."""

from _f6_05 import code, head, row, small, w
from bhb.figlib import figure

W, H = w(1), 3.30
B, BOX = 0.45, 0.52
OLD, NEW = ["3750", "3800", "32500", "3450"], ["3750", "3800", "3250", "3450"]


@figure("f6-05-one-row", size=(W, H), aspect="equal",
        alt="(a) The small box raw points to a row of four boxes, 3750, 3800, 32500, 3450. (b) The small boxes raw "
            "and clean point to the same row. (c) The third box now holds 3250, and both names still point to the "
            "row. (d) Two rows: raw points to the old one with 32500, clean to a new one with 3250.")
def one_row(c):
    c.view(0, W, 0, H)
    left, right = 0.05, 2.76

    def names(x, y, second, to2=None):
        small(c, x, y, "raw", "", (x + 0.66, y + 0.15), wide=BOX)
        if second:
            small(c, x, y - 0.66, "clean", "", to2 or (x + 0.66, y + 0.04), wide=BOX)

    head(c, left, 3.16, "(a) the record", pos="right")
    names(left, 2.46, False)
    row(c, left + 0.70, 2.46, OLD, wide=B, new=())

    head(c, right, 3.16, "(b)", pos="right")
    code(c, right + 0.28, 3.16, "clean := raw", pos="right")
    names(right, 2.46, True)
    row(c, right + 0.70, 2.46, OLD, wide=B)

    head(c, left, 1.42, "(c)", pos="right")
    code(c, left + 0.28, 1.42, "clean[2] = 3250", pos="right")
    names(left, 0.74, True)
    row(c, left + 0.70, 0.74, NEW, wide=B, new=(2,))

    head(c, right, 1.42, "(d)", pos="right")
    c.text((right + 0.28, 1.42), r"\strut\texttt{make} and \texttt{copy}", pos="right")
    names(right, 0.74, True, (right + 0.66, 0.74 - 0.66 + 0.15))
    row(c, right + 0.70, 0.74, OLD, wide=B, numbers=False)
    row(c, right + 0.70, 0.08, NEW, wide=B, new=(2,), numbers=False)
