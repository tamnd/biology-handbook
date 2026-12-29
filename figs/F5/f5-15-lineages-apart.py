"""F5, Chapter 15, fig:f5-15-lineages-apart (03-data-the-fit-has-not-seen.md). The length at birth of 160 lineages in one
generation out of four, and the band that holds two thirds of them if the timer is right."""

import math

from _f5_15 import BIRTH, CODE, axes, cells, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 2.95)


@figure("f5-15-lineages-apart", size=SIZE,
        alt="Two curved lines spread like a trumpet from 2.1 micrometres to 0.58 and 7.7 over 69 generations. Columns of"
            " dots for 160 lineages stay between about 1.5 and 4 on a logarithmic axis.")
def apart(c):
    sheet(c, *SIZE)
    f = axes(c, (0, 72), (0.5, 10), (0.45, 0.48, 4.95, 2.42), [(1, "1")] + [(t, str(t)) for t in range(10, 71, 10)],
             [(0.5, "0.5"), (1, "1"), (2, "2"), (5, "5"), (10, "10")], "generation", "length at birth (µm)", fy=math.log)
    for r in cells():
        if (r["cell"] - 1) % 4 == 0 and r["cell"] <= 69:
            c.point(f(r["cell"], r["birth"]), r=0.75, color=tint("ink", 0.35))
    for sign in (1, -1):
        c.path([f(1 + 68 * (k / 100) ** 2, BIRTH * math.exp(sign * 0.157 * math.sqrt(68) * k / 100)) for k in range(101)], color="accent",
               width=1.4)
    words(c, *f(24, 7.4), "timer: times 3.6", pos="center", color="accent")
    words(c, *f(24, 0.66), "timer: divided by 3.6", pos="center", color="accent")
