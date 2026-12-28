"""L5, Chapter 4, fig:l5-04-day-ring (01-who-is-out-when.md). The day as a ring of 24 hours with the hours at which five
kinds of animal were out at Corner 1. Made-up hours. Noon at the top, night grey."""

import numpy as np

from _l5_04 import DARK, GREY, NIGHT, SOFT, bat, bee, cat, hour_point, moth, put, w
from bhb.figlib import figure

W, H = w(1), 3.55
X, Y = 1.76, H / 2
ARCS = [  # radius, spans in hours (past 24 for after midnight), color
    (1.30, [(6, 18)], DARK), (1.10, [(7, 11), (14, 17)], GREY), (0.90, [(17, 21), (28, 31)], SOFT), (0.70, [(18, 20), (28, 29.5)], DARK),
    (0.50, [(19, 29)], "accent")]
NAMES = ["tree sparrow", "honeybee", "cat", "bats", "moths at the lamp"]
AT = [9, 9, 19, 19, 24]


@figure("l5-04-day-ring", size=(W, H), aspect="equal",
        alt="A ring of 24 hours with noon at the top and midnight at the bottom. The lower half, from 18 to 6 o'clock, is grey"
            " for the night. Numbered arcs from the rim inwards: 1, tree sparrows from 6 to 18; 2, honeybees from 7 to 11 and"
            " from 14 to 17; 3, a cat from 17 to 21 and from 4 to 7; 4, bats from 18 to 20 and from 4 to 5.30; 5, in red,"
            " moths at the lamp from 19 to 5. A key at the right shows a small drawing of each.")
def day(c):
    c.view(0, W, 0, H)
    c.circle((X, Y), 1.45, color="ink", width=0.9, fill="white", n=160)
    c.polygon(hour_point(X, Y, 1.45, np.linspace(18, 30, 90)), fill=NIGHT, color="ink", width=0.9)
    for h in range(24):
        c.segment(hour_point(X, Y, 1.45, h), hour_point(X, Y, 1.51 if h % 3 else 1.54, h), color="ink", width=0.8)
    for h in range(0, 24, 3):
        c.text(hour_point(X, Y, 1.655 if h % 12 else 1.64, h), str(h) if h else "0")
    for k, (r, spans, color) in enumerate(ARCS):
        for a, b in spans:
            c.path(hour_point(X, Y, r, np.linspace(a, b, 60)), color=color, width=5.0)
        p = hour_point(X, Y, r, AT[k])
        c.circle(p, 0.088, color=color, width=0.8, fill="white", n=24)
        c.text(p, str(k + 1))
    x = 4.0
    draw = [lambda y: put(c, "sparrow", x - 0.02, y - 0.12, 0.42).shadow(DARK), lambda y: bee(c, x, y, 0.36),
            lambda y: cat(c, x + 0.04, y - 0.16, 0.42), lambda y: bat(c, x, y, 0.5), lambda y: moth(c, x, y, 0.44)]
    for k, name in enumerate(NAMES):
        y = 3.0 - 0.6 * k
        c.text((3.66, y), str(k + 1))
        draw[k](y)
        c.text((4.28, y), r"\strut " + ("moths at" if k == 4 else name), pos="right", color="accent" if k == 4 else "ink")
        if k == 4:
            c.text((4.28, y - 0.165), r"\strut the lamp", pos="right", color="accent")
