"""P1, Chapter 1, fig:p1-01-sixty-days (section 6). Dry soil and dry plant in one pot, an example with made-up numbers."""

from _p1_01 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.55
GRAM = 0.185                                 # one gram on the page, in both charts
DAYS = tuple(range(0, 61, 5))
PLANT = (0.40, 0.34, 0.30, 0.42, 0.75, 1.3, 2.2, 3.4, 4.9, 6.5, 8.1, 9.2, 10.0)
SOIL_LOSS = 0.5
X0, X1 = 0.58, W - 0.18


@figure("p1-01-sixty-days", size=(W, H), aspect="equal",
        alt="Two charts, one above the other, with days from 0 to 60 across and the same length for one gram. Upper chart: dry soil in the pot, a nearly level line from "
            "500 to 499.5 grams. Lower chart: dry mass of the bean, 0.40 grams at the start, 0.30 at day 10, 0.75 at day 20, 2.2 at day 30, 4.9 at day 40, 8.1 at day "
            "50 and 10.0 at day 60. An arrow marks the lowest point.")
def days(c):
    c.view(0, W, 0, H)
    low = ph.Frame(c, (0, 60), (0, 10.5), box=(X0, 0.48, X1, 0.48 + 10.5 * GRAM))
    low.axes("", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(0, 5, 10), xticklabels=("0", "10", "20", "30", "40", "50", "60"), yticklabels=("0", "5", "10"), grid=False, over=(0.10, 0.10))
    y0 = 2.92
    top = ph.Frame(c, (0, 60), (499, 501), box=(X0, y0, X1, y0 + 2 * GRAM))
    top.axes("", "", xticks=(), yticks=(499, 500, 501), xticklabels=(), yticklabels=("499", "500", "501"), grid=False, over=(0.10, 0.04))
    end = PLANT[-1] - PLANT[0]
    c.path([top(d, 500 - SOIL_LOSS * (p - PLANT[0]) / end) for d, p in zip(DAYS, PLANT, strict=True)], color="membrane", width=1.8)
    pts = [low(d, p) for d, p in zip(DAYS, PLANT, strict=True)]
    c.spline(pts, color="plastid", width=1.6)
    for q in pts:
        c.point(q, r=2.0, color="plastid")
    x, y = low(10, 0.30)
    c.arrow((x, y + 0.42), (x, y + 0.08), color="ink", width=1.0)
    say(c, x, y + 0.53, "lowest point")
    say(c, 0.02, H - 0.10, "dry soil in g", pos="right")
    say(c, 0.02, 0.48 + 10.5 * GRAM + 0.24, "dry plant in g", pos="right")
    say(c, (X0 + X1) / 2, 0.13, "days")
