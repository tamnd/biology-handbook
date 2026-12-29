"""F5, Chapter 12, fig:f5-12-twenty-flocks. Twenty runs of births and deaths from 3 and from 30 females, with the rates
of the black robin, and the counted females from data/F5/black-robin-counts."""

import csv
import math
import os

from _f5_12 import BIRTH, CODE, DEATH, HERE, flock, plot, shake, stairs, w  # noqa: F401
from bhb.figlib import figure

YEARS, RUNS, SEED = 26, 20, 12
TABLE = os.path.join(HERE, "..", "..", "data", "F5", "black-robin-counts", "extract", "black-robin-counts.csv")


@figure("f5-12-twenty-flocks", size=(w(1), 2.9), panels=2, cols=2, aspect="equal",
        alt="Two graphs of the number of females over 26 years. Panel a, start with 3 females: of twenty thin stepped lines, eleven end at 0, each at a cross, and three end above 20. A thick curve, the mean, rises from 3 to 11. Panel b, start with 30 females: twenty thin lines spread out like a fan, and none reaches 0. The mean rises from 30 to 109. Dots for the counted females, from 30 in 1989 to 118 in 2015, lie among the lines.")
def twenty_flocks(a, b):
    rnd = shake(SEED)
    for c, n0, lost, top, yt in ((a, 3, 11, 80, (0, 20, 40, 60, 80)), (b, 30, 0, 300, (0, 100, 200, 300))):
        c.view(0, 2.5, 0, 2.45)
        f = plot(c, (0, YEARS), (0, top), (0.38, 0.42, 2.36, 2.13), (0, 5, 10, 15, 20, 25), yt, "years", "females")
        runs = [flock(n0, YEARS, rnd) for _ in range(RUNS)]
        assert sum(r[1][-1] == 0 for r in runs) == lost        # the number in the caption and in the text
        for times, counts in runs:
            c.path([f(t, n) for t, n in stairs(times, counts, YEARS)], color="muted", width=0.5)
        c.path([f(t, n0 * math.exp((BIRTH - DEATH) * t)) for t in range(YEARS + 1)], color="accent", width=1.7)
        for times, counts in runs:
            if counts[-1] == 0:
                x, y = f(times[-1], 0)
                for q in (-0.036, 0.036):
                    c.segment((x - 0.036, y - q), (x + 0.036, y + q), color="ink", width=1.1)
        c.caption = f"start with {n0} females"
    with open(TABLE, encoding="utf-8") as h:
        for row in csv.DictReader(h):
            b.point(f(int(row["year"]) - 1989, int(row["females"])), color="ink", r=1.5)
