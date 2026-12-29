"""E4, Chapter 4, fig:e4-04-sulfur-ranges (02-sulfur-remembers-the-air.md). The odd part of sulfur in three regions, as ranges.

Luo and co-workers (2016): up to +8 before 2,330, within 0.3 of zero after it. Warke and co-workers (2020): -0.43 to +0.25 from 2,501 to
2,434. Philippot and co-workers (2018): 0.88 with a spread of 0.27 at about 2,313. Poulton and co-workers (2021): ups and downs from about
2,430 to 2,220. Only numbers from the text of the papers; the width in time of the South African boxes follows the text and no sample."""

from _e4_04 import BRASS, CODE, GAS, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.4
X0, X1, Y0, Y1 = 0.62, W - 0.1, 0.54, H - 0.1


def X(age):
    return X0 + (2550 - age) * (X1 - X0) / 350


def Y(v):
    return Y0 + 0.02 + (v + 2.6) * (Y1 - Y0 - 0.04) / 11.8


@figure("e4-04-sulfur-ranges", size=(W, H), aspect="equal",
        alt="A plot of the odd part of sulfur, from minus 2 to plus 9 parts per thousand, against age, from 2,550 to 2,200 million years ago. A narrow band around zero is shaded. Russia,"
            " 2,501 to 2,434: a small box from minus 0.43 to plus 0.25. South Africa before 2,330: a tall bar up to plus 8, and after 2,330 a flat box in the band. Western Australia at"
            " about 2,313: a short bar near plus 0.9. A grey bar at the bottom from 2,430 to 2,220 marks ups and downs.")
def ranges(c):
    c.view(0, W, 0, H)
    c.polygon(rect(X0, Y(-0.3), X1, Y(0.3)), fill=GAS, color=None)
    c.segment((X0, Y(0)), (X1, Y(0)), color="plastid", width=0.6)
    c.path([(X0, Y1), (X0, Y0), (X1, Y0)], color="ink", width=0.8)
    for v in (-2, 0, 2, 4, 6, 8):
        c.segment((X0 - 0.05, Y(v)), (X0, Y(v)), color="ink", width=0.8)
        say(c, X0 - 0.08, Y(v), f"${v:+d}$" if v else "$0$", pos="left", gap=0)
    for age in (2550, 2500, 2450, 2400, 2350, 2300, 2250, 2200):
        c.segment((X(age), Y0 - 0.05), (X(age), Y0), color="ink", width=0.8)
        if age % 100 == 0:
            say(c, X(age) - (0.06 if age == 2200 else 0), Y0 - 0.16, f"{age // 1000},{age % 1000:03d}")
    say(c, (X0 + X1) / 2, 0.12, "million years ago")
    say(c, X0 + 0.1, Y(8.75), "odd part of sulfur, in parts per thousand", pos="right", gap=0)
    # Russia
    c.polygon(rect(X(2501), Y(-0.43), X(2434), Y(0.25)), fill=tint("muted", 0.4), color="ink", width=1.0)
    say(c, X(2467.5), Y(1.35), "Russia")
    # South Africa, below and above the change
    c.polygon(rect(X(2345), Y(0.3), X(2331), Y(8)), fill=BRASS, color="ink", width=1.0)
    c.polygon(rect(X(2329), Y(-0.3), X(2318), Y(0.3)), fill=BRASS, color="ink", width=1.0)
    say(c, X(2345) - 0.08, Y(5.2), ["South Africa,", "below the change"], pos="left", gap=0)
    c.path([(X(2322), Y(3.75)), (X(2323), Y(0.45))], color="ink", width=0.6)
    say(c, X(2325), Y(4.9), ["South Africa,", "above the change"], pos="right", gap=0)
    # Western Australia
    c.polygon(rect(X(2314.5), Y(0.61), X(2311.5), Y(1.15)), fill=tint("accent", 0.35), color="ink", width=1.0)
    say(c, X(2307), Y(1.9), "Western Australia", pos="right", gap=0)
    # the ups and downs
    c.polygon(rect(X(2430), Y(-2.1), X(2220), Y(-1.55)), fill=tint("muted", 0.72), color="ink", width=0.8)
    say(c, X(2325), Y(-1.2) + 0.03, "ups and downs, South Africa")
