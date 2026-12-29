"""P1, Chapter 9, fig:p1-09-fourteen (03-the-list-of-mineral-elements.md). The amounts of fourteen elements that a crop leaf needs, on a scale of factors of ten.

The numbers are the ranges of White and Brown (2010), Table 1, in milligrams for each gram of dry leaf."""

import math

from _p1_09 import say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
NEED = [("nitrogen, N", 15, 40), ("potassium, K", 5, 40), ("calcium, Ca", 0.5, 10), ("phosphorus, P", 2, 5), ("sulfur, S", 1, 5), ("magnesium, Mg", 1.5, 3.5),
        ("chlorine, Cl", 0.1, 6), ("iron, Fe", 0.05, 0.15), ("boron, B", 0.005, 0.1), ("zinc, Zn", 0.015, 0.03), ("manganese, Mn", 0.01, 0.02), ("copper, Cu", 0.001, 0.005),
        ("molybdenum, Mo", 0.0001, 0.001), ("nickel, Ni", 0.0001, 0.0001)]
X0, X1 = 1.32, W - 0.22
TOP = H - 0.12
ROW = 0.203


def at(v):
    return X0 + (math.log10(v) + 4.15) / 6.15 * (X1 - X0)


@figure("p1-09-fourteen", size=(W, H), aspect="equal",
        alt="A chart with fourteen elements in rows and the amount in a leaf along a scale in which each step is ten times the last, from 0.0001 to 100 milligrams in a gram "
            "of dry leaf. Nitrogen and potassium are at the right end and nickel is at the left end.")
def fourteen(c):
    c.view(0, W, 0, H)
    foot = TOP - ROW * len(NEED) - 0.02
    for k, t in zip(range(-4, 3), ("0.0001", "0.001", "0.01", "0.1", "1", "10", "100"), strict=True):
        x = at(10.0 ** k)
        c.path([(x, foot), (x, TOP)], color="light", width=0.7)
        say(c, x, foot - 0.12, t)
    c.path([(X0, foot), (X1, foot)], color="ink", width=0.8)
    for k, (name, a, b) in enumerate(NEED):
        y = TOP - ROW * (k + 0.5)
        if k in (6,):
            c.path([(0.04, y + ROW / 2), (X1, y + ROW / 2)], color="muted", width=0.7, dash="dashed")
        say(c, X0 - 0.06, y, name, pos="left")
        big = k < 6
        if a == b:
            c.circle((at(a), y), 0.055, fill=tint("plastid", 0.62), color="plastid", width=0.8)
        else:
            c.rounded_rect(at(a), y - 0.055, at(b), y + 0.055, 0.03, fill="plastid" if big else tint("plastid", 0.62), color="plastid", width=0.8)
    say(c, (X0 + X1) / 2, 0.12, "milligrams in one gram of dry leaf")
    for u, k in ((at(0.0001) + 0.03, 3), (at(1.7), 10.5)):
        c.polygon([(u, TOP - ROW * k - 0.08), (u + 0.86, TOP - ROW * k - 0.08), (u + 0.86, TOP - ROW * k + 0.08), (u, TOP - ROW * k + 0.08)], fill="white", color=None)
    say(c, at(0.00009), TOP - ROW * 3, "macronutrients", pos="right")
    say(c, at(1.6), TOP - ROW * 10.5, "micronutrients", pos="right")
