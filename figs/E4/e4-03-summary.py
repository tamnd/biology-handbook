"""E4, Chapter 3, fig:e4-03-summary (summary.md). The chapter on one page. Drawings not to scale."""

from _e4_03 import CODE, MAT, SAND, cell_thread, cone_row, dome, mineral_thread, say, sign, spring, triangle, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.6
MID = W / 2


def X(age):
    return 0.35 + (W - 0.7) * (4540 - age) / 4540


@figure("e4-03-summary", size=(W, H), aspect="equal",
        alt="Four fields. How a mound grows: a layered dome and four steps, sand, film, crust, sand again. What stands well: cones of 3,430 to 3,350 and a dome beside a spring of 3,480. In"
            " dispute: a thread, cells or plates, and a triangle, cone or ridge. Four questions: age, place, sign, rival. Below, a line from 4,540 to today with a mark at 3,480.")
def page(c):
    c.view(0, W, 0, H)
    for x0, x1, y0, y1 in ((0.03, MID - 0.05, 2.2, 3.57), (MID + 0.05, W - 0.03, 2.2, 3.57), (0.03, MID - 0.05, 0.74, 2.1), (MID + 0.05, W - 0.03, 0.74, 2.1)):
        c.rounded_rect(x0, y0, x1, y1, 0.06, fill=None, color="muted", width=0.8)
    # how a mound grows
    a = MID / 2
    say(c, a, 3.42, "How a mound grows")
    dome(c, 0.72, 2.36, 0.5, 0.78, layers=6, skin=MAT)
    say(c, 1.42, 3.05, ["1~~sand is caught", "2~~a film", "3~~a crust", "4~~sand again"], pos="right")
    # what stands well
    b = MID + 0.05
    sign(c, b + 0.55, 3.42, True)
    say(c, b + 0.68, 3.42, "What stands well", pos="right")
    cone_row(c, b + 0.12, b + 1.12, 2.62, [(b + 0.35, 0.3, 0.15), (b + 0.64, 0.34, 0.15), (b + 0.92, 0.28, 0.14)], layers=4, step=0.055)
    say(c, b + 0.62, 2.42, "3,430 to 3,350")
    dome(c, b + 1.6, 2.62, 0.25, 0.4, layers=5)
    spring(c, b + 2.19, 2.74, 0.29)
    say(c, b + 1.88, 2.42, "about 3,480")
    # in dispute
    sign(c, 0.72, 1.95, False)
    say(c, 0.85, 1.95, "In dispute", pos="right")
    cell_thread(c, 0.72, 1.62, 0.94, 0.09, cells=7)
    mineral_thread(c, 0.72, 1.3, 0.94, 0.1, plates=9, seed=11, spurs=False)
    say(c, 0.72, 0.92, "cells or plates?")
    triangle(c, 1.93, 1.16, 0.33, 0.55)
    say(c, 1.93, 0.92, "cone or ridge?")
    # four questions
    say(c, b + 1.28, 1.95, "Four questions")
    for k, t in enumerate(("age", "place", "sign", "rival")):
        x, y = b + 0.5 + 1.2 * (k % 2), 1.55 - 0.42 * (k // 2)
        c.circle((x - 0.18, y), 0.12, fill=tint("accent", 0.8), color="accent", width=0.8, n=40)
        say(c, x - 0.18, y, str(k + 1))
        say(c, x + 0.02, y, t, pos="right")
    # the line
    c.segment((X(4540), 0.42), (X(0), 0.42), color="ink", width=1.4)
    c.segment((X(3480), 0.42), (X(0), 0.42), color=MAT, width=3.0)
    for v in (4540, 0):
        c.segment((X(v), 0.36), (X(v), 0.48), color="ink", width=1.0)
    sign(c, X(3480), 0.42, True)
    say(c, X(4540), 0.2, "4,540")
    say(c, X(3480), 0.2, "3,480")
    say(c, X(0) + 0.02, 0.2, "today")
    say(c, X(3480) + 0.14, 0.6, "oldest accepted trace so far", pos="right")
