"""F6, Chapter 14, fig:f6-14-new-box (section 6). A cell that changes its own input, and a cell that makes a new row."""

from _f6_14 import GLASS, HOLE, code, row, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
WIDE, HIGH = 0.50, 0.29


@figure("f6-14-new-box", size=(W, H), aspect="equal",
        alt="Two panels. In the left one the row mass is overwritten three times: 3900, 3950, 3400, then 3750, 3800, 3250, "
            "then 3600, 3650, 3100. In the right one with bag stays 3900, 3950, 3400, and two arrows lead to the "
            "same row net, 3750, 3800, 3250.")
def new_box(c):
    c.view(0, W, 0, H)
    say(c, 0.05, 2.58, "(a)~one row, written over", pos="right")
    say(c, 2.80, 2.58, "(b)~a new row each time", pos="right")
    c.segment((2.62, 0.10), (2.62, 2.66), color="light", width=0.8)
    v = [3900, 3950, 3400]
    for i in range(3):
        y = 1.86 - 0.78 * i
        code(c, 0.52, y + HIGH / 2, "mass", pos="left")
        row(c, 0.60, y, WIDE, HIGH, [str(a) for a in v], fills=["white" if i == 0 else HOLE] * 3)
        if i < 2:
            c.arrow((1.35, y - 0.05), (1.35, y - 0.44), width=1.2)
            say(c, 1.44, y - 0.24, ["run once", "run twice"][i], pos="right")
        v = [a - 150 for a in v]
    x = 3.62
    code(c, x - 0.08, 1.86 + HIGH / 2, "with_bag", pos="left")
    row(c, x, 1.86, WIDE, HIGH, ["3900", "3950", "3400"], fills=[GLASS] * 3)
    for dx, words, side in ((0.35, "run once", "left"), (1.15, "run twice", "right")):
        c.arrow((x + dx, 1.80), (x + dx, 0.66), width=1.2)
        say(c, x + dx + (-0.07 if side == "left" else 0.07), 1.23, words, pos=side)
    code(c, x - 0.08, 0.30 + HIGH / 2, "net", pos="left")
    row(c, x, 0.30, WIDE, HIGH, ["3750", "3800", "3250"], fills=[HOLE] * 3)
