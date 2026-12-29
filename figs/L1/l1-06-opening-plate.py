"""L1, Chapter 6, fig:l1-06-opening-plate. One pond on four days of an example with made-up numbers: duckweed doubles its
share of the water every three days and covers the pond on day 30."""

import math

from _l1_06 import CODE, GREEN, WATER, oval, rice, w  # noqa: F401
from bhb.figlib import figure, tint

A, B, STEP = 2.35, 1.12, 0.156       # half axes of the pond, and the distance between places for a frond
DAYS = [(18, 16, "one sixteenth"), (24, 4, "one quarter"), (27, 2, "one half"), (30, 1, "all")]


def places():
    """The places of the fronds on the water, sorted by their distance from the left end of the pond."""
    out = []
    for j in range(-10, 11):
        for i in range(-18, 19):
            x, y = (i + 0.5 * (j % 2)) * STEP, j * STEP * 0.87
            if (x / (A - 0.075)) ** 2 + (y / (B - 0.075)) ** 2 < 1:
                out.append((x, y))
    out.sort(key=lambda p: math.hypot(p[0] + 1.9, 1.35 * (p[1] - 0.25)) + 0.16 * math.sin(7 * p[0] + 11 * p[1]))
    return out


@figure("l1-06-opening-plate", size=(w(1), 3.3), aspect="equal",
        alt="Four drawings of the same oval pond between tufts of rice, in two rows. On day 18 small green dots cover one"
            " sixteenth of the water, in a patch at the left end. On day 24 they cover one quarter, on day 27 one half,"
            " and on day 30 all of it.")
def opening_plate(c):
    spots = places()
    for k, (day, part, words) in enumerate(DAYS):
        x, y = 6.1 * (k % 2), -4.0 * (k // 2)
        for q in range(9):
            t = math.radians(20 + 17.5 * q)
            rice(c, x + 2.72 * math.cos(t), y + 1.3 * math.sin(t), s=0.42)
        c.spline(oval(x, y, A + 0.2, B + 0.17), color=tint("membrane", 0.3), width=0.8, closed=True,
                 fill=tint("membrane", 0.72))
        c.spline(oval(x, y, A, B), color=tint("water", 0.2), width=0.8, closed=True, fill=WATER)
        for px, py in spots[:round(len(spots) / part)]:
            c.circle((x + px, y + py), 0.069, fill=GREEN, color=tint("plastid", 0.0), width=0.3)
        c.text((x, y - B - 0.52), f"\\strut day {day}: {words}", pos="center")
