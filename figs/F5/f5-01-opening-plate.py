"""F5, Chapter 1, fig:f5-01-opening-plate (index.md). One made-up outbreak of a cold on a ship, drawn four times: dots,
a table, boxes with arrows, equations. The numbers come from the rule of the chapter."""

import numpy as np

from _f5_01 import CODE, ILL, NOT_YET, OVER, box, dot, flow, lines, ship, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5


@figure("f5-01-opening-plate", size=(W, H), aspect="equal",
        alt="One made-up outbreak of a cold on a ship with 100 people. Panel a, ten by ten dots for day 4: 73 open for"
            " not yet ill, 14 filled for ill, 13 crossed for recovered. Panel b, a table of day, not yet ill, ill,"
            " recovered: 0, 95, 5, 0; 1, 91, 7, 2; 2, 86, 9, 5; 3, 80, 12, 8; 4, 73, 14, 13. Panel c, boxes S, I and R"
            " in a row with solid arrows from S to I and from I to R. Panel d, three equations for their rates of"
            " change.")
def opening_plate(c):
    c.view(0, W, 0, H)
    rows = ship(4)
    # (a) ten by ten people on day 4
    c.text((0.02, 3.38), "(a)~as dots, on day 4", pos="right")
    many = ["S"] * 73 + ["I"] * 14 + ["R"] * 13
    order = np.random.default_rng(12).permutation(100)
    for k, q in enumerate(order):
        dot(c, 0.2 + 0.135 * (k % 10), 3.1 - 0.135 * (k // 10), many[q])
    for k, (state, words) in enumerate((("S", "73 not yet ill"), ("I", "14 ill"), ("R", "13 recovered"))):
        dot(c, 1.68, 2.8 - 0.28 * k, state, r=0.055)
        c.text((1.76, 2.8 - 0.28 * k), words, pos="right")
    # (b) the table
    c.text((2.95, 3.38), "(b)~as a table", pos="right")
    xs = (3.1, 3.72, 4.32, 4.88)
    for x, word in zip(xs, ("day", "not yet ill", "ill", "recovered"), strict=True):
        c.text((x, 3.12), "\\strut " + word)
    c.segment((2.95, 3.0), (5.24, 3.0), color="ink", width=0.8)
    whole = [(95, 5, 0), (91, 7, 2), (86, 9, 5), (80, 12, 8), (73, 14, 13)]
    for k, row in enumerate(whole):
        assert all(abs(a - b) <= 0.51 for a, b in zip(row, rows[k], strict=True)), k
        for x, v in zip(xs, (k, *row), strict=True):
            c.text((x, 2.86 - 0.2 * k), f"{v}")
    c.segment((2.95, 1.94), (5.24, 1.94), color="ink", width=0.8)
    # (c) the boxes
    c.text((0.02, 1.55), "(c)~as boxes with arrows", pos="right")
    y = 0.95
    for x, name, colour, word in ((0.4, "$S$", NOT_YET, "not yet ill"), (1.3, "$I$", ILL, "ill"), (2.2, "$R$", OVER, "recovered")):
        box(c, x, y, name, colour)
        lines(c, x, y - 0.31, [word])
    flow(c, (0.64, y), (1.06, y))
    flow(c, (1.54, y), (1.96, y))
    # (d) the equations
    c.text((2.95, 1.55), "(d)~as equations", pos="right")
    for k, words in enumerate((r"\frac{\mathrm{d}S}{\mathrm{d}t} = -\beta \, \frac{S I}{N}",
                               r"\frac{\mathrm{d}I}{\mathrm{d}t} = \beta \, \frac{S I}{N} - \gamma I",
                               r"\frac{\mathrm{d}R}{\mathrm{d}t} = \gamma I")):
        c.label((3.05, 1.2 - 0.46 * k), words, pos="right")
