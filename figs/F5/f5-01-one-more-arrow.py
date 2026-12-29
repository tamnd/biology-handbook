"""F5, Chapter 1, fig:f5-01-one-more-arrow (04-each-arrow-is-an-assumption.md). The ship with an arrow from recovered back
to susceptible, and what it does to the number of ill people."""

from _f5_01 import CODE, ILL, NOT_YET, OVER, Plot, box, flow, ship, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.45


@figure("f5-01-one-more-arrow", size=(W, H), aspect="equal",
        alt="Panel a: boxes S, I and R in a row with solid arrows from S to I and from I to R, and a thick curved"
            " arrow from R back to S, named protection lost. Panel b: the number of ill people from day 0 to day 60."
            " The solid line without the extra arrow peaks at 20 on day 7 and falls to 0. The dashed line with it peaks"
            " at nearly the same height, falls to 8 near day 22, rises to 11 near day 40 and stays near 10.")
def one_more_arrow(c):
    c.view(0, W, 0, H)
    c.text((0.02, 2.32), "(a)~one more arrow", pos="right")
    y = 1.45
    for x, name, colour in ((0.3, "$S$", NOT_YET), (1.1, "$I$", ILL), (1.9, "$R$", OVER)):
        box(c, x, y, name, colour)
    flow(c, (0.54, y), (0.86, y))
    flow(c, (1.34, y), (1.66, y))
    c.text((0.7, y + 0.27), "\\strut catch")
    c.text((1.5, y + 0.27), "\\strut recover")
    flow(c, (1.9, y - 0.19), (1.65, y - 0.55), (1.1, y - 0.68), (0.55, y - 0.55), (0.3, y - 0.19), width=2.4)
    c.text((1.1, y - 0.87), "\\strut protection lost")
    c.text((2.55, 2.32), "(b)~number of ill people", pos="right")
    f = Plot(c, (0, 60), (0, 22), (2.85, 0.5, 5.05, 2.0))
    f.axes((0, 20, 40, 60), (0, 10, 20), "day", "")
    f.line(range(61), ship(60)[:, 1], color=ILL, width=1.6)
    f.line(range(61), ship(60, omega=0.1)[:, 1], color=ILL, width=1.6, dash="dashed")
    c.text((f(23, 0)[0], f(0, 13.2)[1]), "with the new arrow", pos="right")
    c.text((f(23, 0)[0], f(0, 2.2)[1]), "without it", pos="right")
