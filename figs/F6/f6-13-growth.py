"""F6, Chapter 13, fig:f6-13-growth (03-a-better-place-to-look.md). The steps for one word in genomes of four lengths.

The numbers are the output of examples/F6/c13grow (seed 13): letters, letters compared by the walk, looks in the list."""

import pathlib
import re

from _f6_13 import say, w
from bhb.figlib import figure

GROW = [(1000, 1311, 10), (10000, 13294, 14), (100000, 133286, 17), (1000000, 1333320, 20)]
W, H = w(1), 3.20


@figure("f6-13-growth", size=(W, H), aspect="equal",
        alt="A graph with logarithmic axes. Across: letters of the genome, 1,000 to 1,000,000. Up: steps for one word. The "
            "line for the walk rises from 1,311 to 1,333,320. The line for the sorted list goes from 10 to 20 and looks "
            "almost flat. The line for the map stays at 1.")
def growth(c):
    from math import log10
    c.view(0, W, 0, H)
    x0, y0, dx, dy = 1.02, 0.60, 0.95, 0.355            # inches for one factor of ten

    def at(n, steps):
        return x0 + 0.22 + dx * (log10(n) - 3), y0 + dy * log10(steps)

    right, top = x0 + 3.42, y0 + 6.45 * dy
    c.arrow((x0, y0 - 0.10), (x0, top), width=0.9)
    c.arrow((x0, y0 - 0.10), (right, y0 - 0.10), width=0.9)
    for k in range(7):
        y = y0 + k * dy
        c.segment((x0 - 0.05, y), (x0, y), width=0.8)
        c.segment((x0, y), (x0 + 0.22 + 3 * dx, y), color="light", width=0.5)
        say(c, x0 - 0.07, y, f"{10 ** k:,}", pos="left")
    for k in range(3, 7):
        x = x0 + 0.22 + dx * (k - 3)
        c.segment((x, y0 - 0.15), (x, y0 - 0.10), width=0.8)
        say(c, x, y0 - 0.26, f"{10 ** k:,}")
    say(c, (x0 + right) / 2, 0.12, "letters of the genome")
    say(c, x0 - 0.90, top + 0.16, "steps for one word", pos="right")
    for column, color, name in ((1, "series1", "walk"), (2, "series2", "sorted list"), (0, "series3", "map")):
        pts = [at(row[0], row[column] if column else 1) for row in GROW]
        c.path(pts, color=color, width=1.8)
        for p in pts:
            c.circle(p, 0.045, fill=color, color="white", width=0.6, n=24)
        say(c, pts[-1][0] + 0.12, pts[-1][1], name, pos="right")
