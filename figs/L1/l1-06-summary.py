"""L1, Chapter 6, fig:l1-06-summary. The chapter in three pictures: the ledger, the straight line, and the end of growth."""

import math

from _l1_06 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-06-summary", size=(w(1), 2.25), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a, a ledger: a box with the letter N, two red arrows in for births and arrivals, and two"
            " dark arrows out for deaths and leavers. Panel b, growth: dots on a straight rising line in a graph of N, in"
            " steps of times ten, against time, with the words slope r. Panel c, the end: a falling line of the growth"
            " rate per head against density, which crosses zero at a marked point and then lies below zero.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(-0.3, 6.3, -0.75, 5.3)
    a.rounded_rect(1.7, 1.3, 4.3, 3.1, 0.25, fill=tint("ink", 0.93), color="ink", width=1.0)
    a.label((3.0, 2.2), "N", pos="center")
    for p, q, name, at, color in (((2.3, 4.3), (2.3, 3.2), "births", (1.75, 4.3), "accent"),
                                  ((3.7, 3.2), (3.7, 4.3), "deaths", (4.25, 4.3), "ink"),
                                  ((2.3, 0.1), (2.3, 1.2), "arrivals", (1.65, 0.05), "accent"),
                                  ((3.7, 1.2), (3.7, 0.1), "leavers", (4.35, 0.05), "ink")):
        a.arrow(p, q, color=color, width=1.4)
        a.text(at, "\\strut " + name, pos="above" if at[1] > 2 else "below", gap=1, size="footnotesize", color=color)
    a.caption = "a ledger"
    for p in (b, c):
        p.path([(0.5, 0.2 if p is b else 0.0), (0.5, 4.4)], color="ink", width=0.9, arrow="->")
    b.path([(0.5, 0.2), (6.0, 0.2)], color="ink", width=0.9, arrow="->")
    b.segment((0.7, 0.7), (5.6, 3.9), color="accent", width=1.4)
    for k, off in enumerate((0.18, -0.2, 0.12, -0.1, 0.16, -0.12)):
        x = 1.0 + 0.85 * k
        b.point((x, 0.7 + (x - 0.7) * 3.2 / 4.9 + off), color="ink", r=1.9)
    b.text((0.5, 4.4), r"$N$, times ten a step", pos="above right", gap=1, size="footnotesize")
    b.text((4.6, 1.55), r"slope $r$", pos="center", size="footnotesize", color="accent")
    b.text((3.2, 0.2), "time", pos="below", gap=3, size="footnotesize")
    b.caption = "growth"
    c.path([(0.5, 1.2), (6.0, 1.2)], color="ink", width=0.9, arrow="->")
    c.path([(0.5 + 0.05 * k, 4.1 * math.exp(-0.45 * 0.05 * k) - 0.05) for k in range(104)], color="accent", width=1.4)
    c.point((0.5 + math.log(4.1 / 1.25) / 0.45, 1.2), color="accent", r=2.3)
    c.text((0.5, 4.4), r"$r$ per head", pos="above right", gap=1, size="footnotesize")
    c.text((3.4, 0.35), "density", pos="center", size="footnotesize")
    c.text((3.55, 1.95), "the end", pos="right", gap=0, size="footnotesize")
    c.caption = "crowding"
