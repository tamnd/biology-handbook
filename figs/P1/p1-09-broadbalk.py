"""P1, Chapter 9, fig:p1-09-broadbalk (05-the-mineral-in-short-supply.md). Wheat after wheat on Broadbalk, means of 2005 to 2012, from Poulton and co-workers (2023), Table 1."""

from _p1_09 import say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
STRIPS = [("nothing", 0.97), ("all but N", 1.26), ("all but P", 0.79), ("all but K", 4.09), ("all but Mg", 5.74), ("all four", 6.07)]
CURVE = [(0, 1.26), (48, 3.07), (96, 4.89), (144, 5.22), (192, 6.07), (240, 6.20), (288, 6.61)]
FOOT, TOP = 0.68, 2.62
UNIT = (TOP - FOOT) / 7


@figure("p1-09-broadbalk", size=(W, H), aspect="equal",
        alt="(a) Six bars of grain yield in tonnes per hectare for the strips nothing 1.0, all but nitrogen 1.3, all but phosphorus 0.8, all but potassium 4.1, all but magnesium "
            "5.7, and all four 6.1. (b) Yield against nitrogen with the other three given, seven points joined by a line that rises from 1.3 at 0 to 4.9 at 96 and 6.6 at 288.")
def broadbalk(c):
    c.view(0, W, 0, H)
    x0, ux = 0.82, 1.32 / 6.07
    row = (TOP - FOOT) / 6
    for k, (t, v) in enumerate(STRIPS):
        y = TOP - row * (k + 0.5)
        c.polygon([(x0, y - 0.10), (x0 + v * ux, y - 0.10), (x0 + v * ux, y + 0.10), (x0, y + 0.10)], fill="accent" if t == "all but P" else tint("accent", 0.66), color="ink", width=0.7)
        say(c, x0 - 0.05, y, t, pos="left")
        say(c, x0 + v * ux + 0.04, y, f"{v:.1f}", pos="right")
    c.path([(x0, FOOT), (x0, TOP)], color="ink", width=0.8)
    say(c, x0 + 0.60, FOOT - 0.14, "tonnes per hectare")
    a, b = 3.12, W - 0.16
    fx = lambda n: a + n / 300 * (b - a)
    fy = lambda v: FOOT + v * UNIT
    for v in range(0, 8, 2):
        c.path([(a, fy(v)), (b, fy(v))], color="ink" if v == 0 else "light", width=0.8)
        say(c, a - 0.04, fy(v), str(v), pos="left")
    c.path([(a, FOOT), (a, TOP)], color="ink", width=0.8)
    for n in (0, 96, 192, 288):
        c.path([(fx(n), FOOT), (fx(n), FOOT - 0.04)], color="ink", width=0.8)
        say(c, fx(n), FOOT - 0.14, str(n))
    c.path([(fx(n), fy(v)) for n, v in CURVE], color="accent", width=1.4)
    for n, v in CURVE:
        c.circle((fx(n), fy(v)), 0.035, fill="accent", color="accent", width=0.4)
    say(c, a + 0.06, TOP + 0.02, "tonnes per hectare", pos="right")
    say(c, (a + b) / 2, FOOT - 0.32, "nitrogen, kg per hectare")
    say(c, 1.10, 0.13, "(a)~one element left out")
    say(c, (a + b) / 2, 0.13, "(b)~more and more nitrogen")
