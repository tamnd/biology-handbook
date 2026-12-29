"""F9, Chapter 3, fig:f9-03-november. Three meetings of 1677, from Birch 1757, pages 346 to 352. The fields are ours."""

import math

from _f9_03 import CODE, animal, grain, rect, scatter, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 3
X, Y, R = 2.6, 4.6, 2.05


def spots(n, apart, seed):
    return scatter(n, lambda x, y: math.hypot(x - X, y - Y) < R - 0.35, apart, seed, (X - R, X + R, Y - R, Y + R))


ALL = spots(20, 0.58, 4)


def meeting(p, water, days, grains=(), animals=()):
    p.view(0, 5.2, 0, 6.8)
    p.circle((X, Y), R, color="ink", width=1.3, fill="white")
    for k, (x, y) in enumerate(grains):
        grain(p, x, y, 0.2 + 0.05 * (k % 3), 47 * k)
    for k, (x, y) in enumerate(animals):
        animal(p, x, y, (k * 137.5) % 360, r=0.15)
    for k in range(10):
        x = X - 2.05 + 0.41 * k
        full = k + 1 <= days[0]
        part = days[0] < k + 1 <= days[1]
        rect(p, x + 0.04, 1.55, x + 0.37, 1.88, fill="ink" if full else tint("ink", 0.55) if part else "white", color="ink", width=0.8)
    words(p, X, 0.7, water, color="ink")


@figure("f9-03-november", size=(w(1), 2.65), panels=3, cols=3, aspect="equal",
        alt="Three round fields, each with a row of ten squares for days. 1 November: an empty field, pump water,"
            " no pepper. 8 November: grey grains, pepper for 2 to 3 days. 15 November: many small red ovals with "
            "tails among the grains, pepper for 9 to 10 days.")
def november(a, b, c):
    meeting(a, ["pump water,", "no pepper"], (0, 0))
    meeting(b, ["pepper for", "2 to 3 days"], (2, 3), grains=ALL[:9])
    meeting(c, ["pepper for", "9 to 10 days"], (9, 10), grains=ALL[:5], animals=ALL[5:])
    a.caption, b.caption, c.caption = "1 November", "8 November", "15 November"
