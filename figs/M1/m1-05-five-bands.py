"""M1, Chapter 5, fig:m1-05-five-bands (section 5). Two kinds of chain on four places: five bands in the proportions 1, 4, 6, 4, 1."""

from math import comb

from _m1_05 import GREY, ball, crossed, inch, say, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import MAIN

W, H = w(1), 2.80
TOP, STEP = 2.20, 0.46


@figure("m1-05-five-bands", size=(W, H), aspect="equal",
        alt="Left: a gel with two lanes. The lane before freezing has two bands, one at the top and one at the bottom. The lane after the thaw has five bands, "
            "thickest in the middle. Right: beside each of the five bands four circles stand for the four chains, from four dark circles with a cross through "
            "mixed ones to four white circles. A bar for each shows the number of cases out of 16: 1, 4, 6, 4 and 1.")
def bands(c):
    inch(c, W, H)
    lanes = (0.55, 1.45)
    c.rounded_rect(0.12, TOP - 4 * STEP - 0.30, 1.88, TOP + 0.26, 0.04, fill=tint("series1", 0.90), color="muted", width=0.8)
    say(c, lanes[0], 2.64, "before")
    say(c, lanes[1], 2.64, "after")
    say(c, 2.60, 2.64, "four chains")
    say(c, 4.35, 2.64, "cases out of 16")
    for k in range(5):
        y, n = TOP - STEP * k, comb(4, k)
        for lane, thick in ((0, 0.09 if k in (0, 4) else 0), (1, 0.030 + 0.030 * n)):
            if thick:
                x = lanes[lane]
                c.rounded_rect(x - 0.33, y - thick / 2, x + 0.33, y + thick / 2, min(0.03, thick / 2.2), fill="series1", color=None, layer=MAIN)
        c.path([(1.96, y), (2.10, y)], color="muted", width=0.8)
        for j in range(4):
            x = 2.27 + 0.22 * j
            if j < 4 - k:
                crossed(c, x, y, 0.095)
            else:
                ball(c, x, y, 0.095, fill="white")
        c.polygon([(3.40, y - 0.09), (3.40 + 0.25 * n, y - 0.09), (3.40 + 0.25 * n, y + 0.09), (3.40, y + 0.09)], fill=GREY, color="ink", width=0.6)
        c.label((3.40 + 0.25 * n + 0.05, y), str(n), pos="right", gap=1)
    c.path([(3.40, TOP + 0.2), (3.40, TOP - 4 * STEP - 0.2)], color="ink", width=0.8)
