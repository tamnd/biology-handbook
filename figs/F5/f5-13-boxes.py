"""F5, Chapter 13, fig:f5-13-boxes (02-mixing-gets-slower-and-slower.md). Sixteen snails in a row of boxes, mixed by a
quarter to each side in every step: at the start, after 2 steps and after 8 steps."""

import math

from _f5_13 import CODE, HERE, both_ways, mixed, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.45
N = 5                          # boxes drawn to each side of the middle
CELL = 0.142
UNIT = 1.45 / 16               # inches for one snail
BASE = 0.55


@figure("f5-13-boxes", size=(W, H), aspect="equal",
        alt="Three panels with bars over a row of boxes. Panel a, start: one bar of 16. Panel b, after 2 steps: bars 1, 4,"
            " 6, 4, 1. Panel c, after 8 steps: a low wide hill with 3.1 in the middle. Under each panel a double arrow"
            " shows the width of the cloud: 0, 1 box and 2 boxes to each side.")
def boxes(c):
    c.view(0, W, 0, H)
    for k, (steps, name) in enumerate(((0, "(a)~start"), (2, "(b)~after 2 steps"), (8, "(c)~after 8 steps"))):
        mid = 0.88 + 1.765 * k
        c.text((mid, 2.32), name)
        row = mixed(12, steps)[12 - N:12 + N + 1]
        for j, n in enumerate(row):
            x = mid + (j - N) * CELL
            c.path([(x - CELL / 2, BASE - 0.09), (x - CELL / 2, BASE), (x + CELL / 2, BASE), (x + CELL / 2, BASE - 0.09)], closed=True,
                   color="muted", width=0.6)
            if n > 0.005:
                c.path([(x - 0.055, BASE), (x - 0.055, BASE + n * UNIT), (x + 0.055, BASE + n * UNIT), (x + 0.055, BASE)], closed=True,
                       color=HERE, width=0.8, fill=tint(HERE, 0.7))
        if steps == 0:
            c.text((mid + 0.1, BASE + 16 * UNIT - 0.08), "16", pos="right")
        elif steps == 2:
            for j, word in ((-2, "1"), (-1, "4"), (0, "6"), (1, "4"), (2, "1")):
                c.text((mid + j * CELL, BASE + row[N + j] * UNIT + 0.1), word)
        else:
            c.text((mid, BASE + row[N] * UNIT + 0.1), "3.1")
        half = math.sqrt(steps / 2) * CELL
        if half:
            both_ways(c, mid, 0.31, half)
        else:
            c.circle((mid, 0.31), 0.025, color=None, fill="ink", n=12)
        c.text((mid, 0.12), ("width 0", "width 1 box", "width 2 boxes")[k])
