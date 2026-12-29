"""L1, Chapter 1, fig:l1-01-two-walls. Two walls of one lane with a made-up count of ants. The frame is 1 m wide; the ants
are drawn much too large."""

import math

from _l1_01 import CODE, ant, bend, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

M = 1.45       # units for one metre


def window(c, x, y, wide=1.15, high=1.35):
    slab(c, x, x + wide, y, y + high, tint("ink", 0.55), width=1.1)
    for k in (0, 1):
        slab(c, x + 0.08 + k * (wide / 2 - 0.02), x + wide / 2 - 0.06 + k * (wide / 2 - 0.02) + 0.02, y + 0.1, y + high - 0.1,
             tint("water", 0.72), width=0.7)
    slab(c, x - 0.1, x + wide + 0.1, y - 0.12, y, tint("ink", 0.8), width=0.9)


@figure("l1-01-two-walls", size=(w(1), 2.6), aspect="equal",
        alt="Two house walls side by side. The west wall has a drain pipe on its left with a crack beside it, a damp patch,"
            " and a window on the right. A line of small ants runs from the crack to the window, through a square frame"
            " marked 45 ants in one minute. The east wall has a window, dry paint and no ants, and its frame is marked"
            " none seen in one minute.")
def two_walls(c):
    for x, name in ((0, "west wall"), (5.6, "east wall")):
        slab(c, x, x + 5.0, 0, 3.85, tint("membrane", 0.86), width=1.0)
        c.segment((x - 0.15, 0), (x + 5.15, 0), color="ink", width=1.6)
        words(c, x + 2.5, 4.12, name)
        window(c, x + 3.55, 1.85)
        slab(c, x + 1.75, x + 1.75 + M, 0.95, 0.95 + M, None, edge="accent", width=1.4)
    c.spline([(0.55, 0.05), (0.5, 0.7), (0.62, 1.1), (0.95, 1.15), (1.3, 0.8), (1.45, 0.4), (1.4, 0.05)],
             color=tint("water", 0.35), width=0.6, closed=True, fill=tint("water", 0.72))
    slab(c, 0.22, 0.5, 0.0, 3.85, tint("ink", 0.72), width=0.9)
    for y in (0.75, 3.1):
        slab(c, 0.16, 0.56, y, y + 0.12, tint("ink", 0.5), width=0.7)
    c.path([(0.62, 0.25), (0.78, 0.42), (0.7, 0.58), (0.9, 0.78)], color="ink", width=1.8)
    line = bend((0.98, 0.86), (2.0, 1.25), (2.5, 1.62), 6) + bend((2.5, 1.62), (3.0, 1.98), (3.62, 1.66), 6)[1:]
    for k in range(len(line) - 1):
        (a, b), (p, q) = line[k], line[k + 1]
        ant(c, (a + p) / 2, (b + q) / 2, 0.125, math.degrees(math.atan2(q - b, p - a)), fill="ink",
            tail=tint("membrane", 0.6), width=0.4)
    words(c, 2.5, -0.36, "45 ants in one minute")
    words(c, 8.1, -0.36, "none seen in one minute")
    c.path([(1.75, 2.62), (1.75 + M, 2.62)], color="ink", width=0.7, arrow="<->")
    words(c, 1.75 + M / 2, 2.85, "1 m")
    c.path([(7.35, 2.62), (7.35 + M, 2.62)], color="ink", width=0.7, arrow="<->")
    words(c, 7.35 + M / 2, 2.85, "1 m")
