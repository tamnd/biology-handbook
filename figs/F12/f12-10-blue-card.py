"""F12, Chapter 10, fig:f12-10-blue-card (04-the-blue-card.md). The test of von Frisch in four steps."""

from _f12_10 import BLUE, bee, box, oval, say, tint, w
from bhb.figlib import figure

W, H = w(1), 1.58
PANELS = 4
S = 0.375            # the side of one card
PW = 3 * S
GAP = (W - 4 * PW - 0.04) / 3
Y0 = 0.42
GREYS = [0.95, 0.12, 0.60, 0.36, 0.80, 0.24, 0.48, 0.70]
TWIN = 0.36          # the grey that looks like the blue card to an eye without colour


def board(c, x0, order, colour=True):
    """Nine cards; order is a list of nine: None is the blue card."""
    for i, g in enumerate(order):
        x, y = x0 + S * (i % 3), Y0 + S * (2 - i // 3)
        fill = (BLUE if colour else tint("ink", TWIN)) if g is None else tint("ink", g)
        c.polygon(box(x + 0.012, y + 0.012, x + S - 0.012, y + S - 0.012), fill=fill, color="ink", width=0.7)


def spot(x0, i):
    return x0 + S * (i % 3) + S / 2, Y0 + S * (2 - i // 3) + S / 2


def dish(c, x, y):
    c.polygon(oval(x, y, 0.085), fill="white", color="ink", width=0.9)
    c.polygon(oval(x, y, 0.052), fill=tint("#E0AC25", 0.55), color="ink", width=0.5)


@figure("f12-10-blue-card", size=(W, H), aspect="equal",
        alt="Four panels, each with a board of nine square cards seen from above, one blue and eight in shades of grey from white to black. Panel a: a dish stands on the blue card in the middle, and three "
            "bees sit round it. Panel b: the blue card lies in a corner, and the dish and the bees are there. Panel c: the blue card lies in another corner, there is no dish, and three bees sit on the "
            "blue card and none on a grey one. Panel d: the board of panel c without colour: nine greys, and two of them look the same.")
def blue_card(c):
    c.view(0, W, 0, H)
    a, b, d, e, f, g, h, i = GREYS
    orders = [[a, d, b, e, None, g, h, f, i], [d, a, None, i, b, h, g, e, f], [b, h, e, f, a, g, None, i, d], [b, h, e, f, a, g, None, i, d]]
    where = [4, 2, 6, None]
    for k in range(PANELS):
        x0 = 0.02 + k * (PW + GAP)
        board(c, x0, orders[k], colour=k < 3)
        if where[k] is not None:
            x, y = spot(x0, where[k])
            if k < 2:
                dish(c, x, y)
            for u, v, t in ((-0.15, 0.10, -30), (0.15, 0.10, 210), (0.0, -0.165, 90)) if k < 2 else ((-0.07, 0.09, 20), (0.08, 0.0, 120), (-0.06, -0.10, -50)):
                bee(c, x + u, y + v, 0.155 if k < 2 else 0.17, t)
        say(c, x0 + PW / 2, 0.25, ("(a)~lesson", "(b)~new place", "(c)~the test", "(d)~no colours")[k])
        say(c, x0 + PW / 2, 0.08, ("sugar on blue", "sugar on blue", "no sugar", "twin greys")[k])
        if k < 3:
            c.arrow((x0 + PW + 0.03, Y0 + PW / 2), (x0 + PW + GAP - 0.03, Y0 + PW / 2), width=1.2)
