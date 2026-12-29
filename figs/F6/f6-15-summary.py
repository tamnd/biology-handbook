"""F6, Chapter 15, fig:f6-15-summary (summary.md). One formula is a question, and three things come out of it."""

from _f6_15 import HUE, KINDS, PALE, STONE, code, mark, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95


@figure("f6-15-summary", size=(W, H), aspect="equal",
        alt="At the left a small table with rows of circles, squares and triangles. An arrow leads to a large box with the "
            "formula mass tilde flipper times species. Under the tilde stand the words is modelled by. "
            "Two arrows leave the box: one to a table of numbers with a base row and rows of differences, the "
            "other to a plot with three lines.")
def summary(c):
    c.view(0, W, 0, H)
    # the table
    for i, kind in enumerate(("Adelie", "Adelie", "Chinstrap", "Gentoo", "Gentoo")):
        y = 1.86 - 0.22 * i
        rect(c, 0.04, y, 0.74, y + 0.22, width=0.8)
        c.segment((0.28, y), (0.28, y + 0.22), color="ink", width=0.6)
        c.segment((0.51, y), (0.51, y + 0.22), color="ink", width=0.6)
        mark(c, 0.16, y + 0.11, kind, 0.055, width=0.8)
        for u in (0.395, 0.625):
            c.segment((u - 0.06, y + 0.11), (u + 0.06, y + 0.11), color=STONE, width=2.4)
    say(c, 0.39, 0.80, "a data frame")
    c.arrow((0.82, 1.53), (1.14, 1.53), width=1.8)
    # the formula
    c.rounded_rect(1.20, 1.08, 3.42, 1.98, 0.08, fill="white", color="ink", width=1.3)
    y = 1.68
    code(c, 1.50, y, "mass")
    code(c, 1.93, y, r"\textasciitilde")
    code(c, 2.70, y, "flipper * species")
    c.segment((1.93, 1.58), (1.93, 1.36), color="muted", width=0.8)
    say(c, 1.93, 1.24, "is modelled by")
    say(c, 2.31, 2.14, "a formula is a question")
    c.arrow((3.48, 1.70), (3.84, 2.06), width=1.8)
    c.arrow((3.48, 1.36), (3.84, 1.00), width=1.8)
    # the rows of numbers
    for i, words in enumerate(("base", "+ difference", "+ difference")):
        v = 2.36 - 0.23 * i
        rect(c, 3.94, v, 5.18, v + 0.23, fill=PALE if i == 0 else "white", width=0.8)
        say(c, 4.56, v + 0.115, words)
    say(c, 4.56, 2.74, "numbers")
    # the plot
    a, b = 4.06, 0.36
    c.segment((a, b), (a + 1.06, b), color="ink", width=1.0)
    c.segment((a, b), (a, b + 0.94), color="ink", width=1.0)
    for kind, p, q in zip(KINDS, ((0.08, 0.16), (0.18, 0.10), (0.52, 0.36)), ((0.54, 0.42), (0.62, 0.34), (0.98, 0.86)), strict=True):
        c.segment((a + p[0], b + p[1]), (a + q[0], b + q[1]), color=HUE[kind], width=2.0)
        mark(c, a + (p[0] + q[0]) / 2, b + (p[1] + q[1]) / 2, kind, 0.055, width=0.8)
    say(c, a + 0.53, 0.18, "layers of a plot")
