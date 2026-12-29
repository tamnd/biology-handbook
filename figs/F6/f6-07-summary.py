"""F6, Chapter 7, fig:f6-07-summary (summary.md). The way of the table, from the bird to the answer."""

from _f6_07 import GLASS, STONE, cells, lock, mark, penguin, say, sheet, tick, w
from bhb.figlib import figure

W, H = w(1), 3.3


@figure("f6-07-summary", size=(W, H), aspect="equal",
        alt="A penguin leads to the raw table with a small lock, and then to a sheet with the program and its "
            "rules. One arrow leads up to a clean table and three groups of signs, another down to a list of "
            "decisions with two lines.")
def summary(c):
    c.view(0, W, 0, H)
    penguin(c, "Adelie", 0.33, 1.18, 1.05, k=0.9)
    c.arrow((0.64, 1.70), (0.90, 1.70), width=1.3)
    # the raw table
    sheet(c, 0.98, 1.20, 0.76, 1.0)
    cells(c, 1.06, 2.00, [0.20, 0.20, 0.20], 0.14, [["", "", ""]] * 5, tinted=((1, 2), (3, 1)), k=0.8)
    lock(c, 1.58, 1.08, 0.26)
    say(c, 1.36, 2.42, "the raw table")
    c.arrow((1.92, 1.70), (2.16, 1.70), width=1.3)
    # the program with its rules
    c.rounded_rect(2.24, 1.20, 3.04, 2.20, 0.07, fill=GLASS, color="ink", width=1.2)
    for i, long in enumerate((0.42, 0.50, 0.36, 0.46)):
        v = 1.98 - 0.20 * i
        c.circle((2.37, v), 0.032, n=20, fill="ink", color=None)
        c.segment((2.46, v), (2.46 + long, v), color="muted", width=1.4)
    say(c, 2.64, 2.42, "the rules")
    # up: the clean table and the groups
    c.arrow((3.10, 1.92), (3.38, 2.36), width=1.3)
    cells(c, 3.46, 2.86, [0.22, 0.22, 0.22], 0.17, [["", "", ""]] * 4)
    tick(c, 4.18, 2.30, 0.20)
    say(c, 3.80, 3.10, "the clean table")
    c.arrow((4.26, 2.60), (4.50, 2.60), width=1.3)
    for x, kind, n in ((4.66, "Adelie", 4), (4.90, "Chinstrap", 3), (5.14, "Gentoo", 5)):
        for i in range(n):
            mark(c, x, 2.26 + 0.135 * i, kind, r=0.055)
        c.segment((x - 0.09, 2.17), (x + 0.09, 2.17), color="ink", width=0.9)
    say(c, 4.90, 3.10, "the groups")
    # down: the decisions
    c.arrow((3.10, 1.48), (3.38, 1.06), width=1.3)
    sheet(c, 3.46, 0.42, 1.10, 0.86)
    for v in (0.96, 0.70):
        c.polygon([(3.56, v - 0.06), (3.68, v - 0.06), (3.68, v + 0.06), (3.56, v + 0.06)], fill=STONE, color="ink", width=0.7)
        c.segment((3.76, v), (4.42, v), color="muted", width=1.4)
    say(c, 4.02, 0.22, "the decisions")
