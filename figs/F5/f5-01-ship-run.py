"""F5, Chapter 1, fig:f5-01-ship-run (03-four-days-by-hand.md). Thirty days of the ship, calculated by the rule of the
chapter with steps of one day."""

from _f5_01 import CODE, ILL, NOT_YET, OVER, Plot, lines, ship, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.0


@figure("f5-01-ship-run", size=(W, H), aspect="equal",
        alt="Number of people from 0 to 100 against the day from 0 to 30. The solid line S, not yet ill, falls from 95"
            " to 16, most steeply between day 4 and day 10. The dashed line I, ill, rises from 5 to a peak of 20 on day"
            " 7 and falls to nearly 0. The dotted line R, recovered, rises from 0 to 84. Marks at day 0 to day 4 show"
            " the table made by hand. A note reads 16 never ill.")
def ship_run(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0, 30), (0, 100), (0.5, 0.5, 4.05, 2.55))
    f.axes((0, 10, 20, 30), (0, 20, 40, 60, 80, 100), "day", "number of people")
    rows = ship(30)
    for j, (colour, dash) in enumerate(((NOT_YET, "solid"), (ILL, "dashed"), (OVER, "dotted"))):
        f.line(range(31), rows[:, j], color=colour, width=1.7, dash=dash)
        for d in range(5):
            c.point(f(d, rows[d, j]), color=colour, r=1.9)
    y = f(0, 100)[1]
    c.path([(f(0, 0)[0] + 0.03, y - 0.05), (f(0, 0)[0] + 0.03, y), (f(4, 0)[0], y), (f(4, 0)[0], y - 0.05)], color="ink", width=0.7)
    c.text((f(4.2, 0)[0], y), "worked out by hand", pos="right")
    x = 4.12
    c.text((x, f(0, 84)[1]), "$R$, recovered", pos="right")
    lines(c, x, 1.0, ["$S$, not yet ill:", "16 never ill"], pos="right")
    c.text((x + 0.08, 0.62), "$I$, ill", pos="right")
