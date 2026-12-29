"""L1, Chapter 16, fig:l1-16-carbon-pools. The carbon of five pools about 1750, drawn with areas to scale."""

import math

from _l1_16 import CODE, MUD, SEA, w, words  # noqa: F401
from bhb.figlib import figure, tint

K = 4.85 / math.sqrt(37100)        # units for the root of a billion tonnes
POOLS = {"air": 591, "plants": 450, "soil": 1700, "surface": 900, "below": 37100}      # Canadell et al. 2021


def square(c, x, y, name, fill):
    """The square of a pool with its middle at (x, y). It returns half of its side."""
    h = K * math.sqrt(POOLS[name]) / 2
    c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill=fill, color="ink", width=0.9)
    return h


def arrow(c, p, q, number, at, pos):
    c.arrow(p, q, color="accent", width=1.2)
    words(c, *at, number, color="accent", pos=pos, gap=2)


@figure("l1-16-carbon-pools", size=(w(1), 3.58), aspect="equal",
        alt="Five squares whose areas show billions of tonnes of carbon: air 591, plants 450, soil 1,700, surface of the sea 900,"
            " sea below 37,100. Arrows carry the yearly flows: 113 from air to plants, 61 back, 52 from plants to soil, 52 from"
            " soil to air, 54 each way between air and sea, 275 each way between the surface and the sea below.")
def carbon_pools(c):
    c.view(0, 10.58, 0, 7.15)
    X, Y, S, B = {"air": 4.45, "plants": 0.95, "soil": 0.95, "surface": 8.1, "below": 8.1}, 6.0, 2.6, 2.45
    air = square(c, X["air"], Y, "air", tint("water", 0.88))
    plants = square(c, X["plants"], Y, "plants", tint("plastid", 0.5))
    soil = square(c, X["soil"], S, "soil", MUD)
    top = square(c, X["surface"], Y, "surface", tint("water", 0.6))
    deep = square(c, X["below"], B, "below", SEA)
    words(c, X["air"], Y, "3.5")
    words(c, X["plants"], Y, "4.0")
    words(c, X["soil"], S, "33")
    words(c, X["surface"], Y, "2.7")
    words(c, X["below"], B - 0.55, "135")
    words(c, X["below"], B + 0.55, "sea below the surface")
    words(c, X["below"], B + 0.10, "37,100")
    words(c, X["air"], Y + air + 0.24, "air 591")
    words(c, X["plants"], Y + plants + 0.24, "plants 450")
    words(c, X["surface"], Y + top + 0.24, "surface of the sea 900")
    words(c, X["soil"], S - soil - 0.24, "soil 1,700")
    words(c, 0.1, 1.05, "area of a square: carbon,", pos="right", gap=0)
    words(c, 0.1, 0.70, "billions of tonnes", pos="right", gap=0)
    words(c, 0.1, 0.25, "number in it: mean stay, years", pos="right", gap=0)
    left, right = X["plants"] + plants + 0.12, X["air"] - air - 0.12
    arrow(c, (right, Y + 0.16), (left, Y + 0.16), "113", ((left + right) / 2, Y + 0.16), "above")
    arrow(c, (left, Y - 0.16), (right, Y - 0.16), "61", ((left + right) / 2, Y - 0.16), "below")
    arrow(c, (X["plants"], Y - plants - 0.12), (X["soil"], S + soil + 0.12), "52", (X["soil"], (Y + S) / 2 + 0.1), "right")
    arrow(c, (X["soil"] + soil + 0.12, S + 0.2), (X["air"] - 0.05, Y - air - 0.12), "52", (3.12, 4.15), "right")
    left, right = X["air"] + air + 0.12, X["surface"] - top - 0.12
    arrow(c, (left, Y + 0.16), (right, Y + 0.16), "54", ((left + right) / 2, Y + 0.16), "above")
    arrow(c, (right, Y - 0.16), (left, Y - 0.16), "54", ((left + right) / 2, Y - 0.16), "below")
    y0, y1 = B + deep + 0.08, Y - top - 0.08
    arrow(c, (X["below"] - 0.18, y1), (X["below"] - 0.18, y0), "275", (X["below"] - 0.18, (y0 + y1) / 2), "left")
    arrow(c, (X["below"] + 0.18, y0), (X["below"] + 0.18, y1), "275", (X["below"] + 0.18, (y0 + y1) / 2), "right")
