"""F5, Chapter 12, fig:f5-12-islands. The chance to die out against the number at the start, eq:f5-12-extinction, and the
bird populations lost on the Channel Islands, from data/F5/channel-island-birds."""

import csv
import math
import os

from _f5_12 import BIRTH, CODE, DEATH, HERE, plot, w  # noqa: F401
from bhb.figlib import figure

TABLE = os.path.join(HERE, "..", "..", "data", "F5", "channel-island-birds", "extract", "channel-island-birds.csv")


@figure("f5-12-islands", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Panel a, the formula: the chance to die out falls from 0.83 for one female to 0.56 for three, 0.15 for ten and near 0 for thirty. Panel b, birds of the Channel Islands: the percentage of populations lost against the breeding pairs, on a scale of powers of ten. Eight dots: 45, 30, 8, 13, 0, 5, 0 and 0, from 1 to 3 pairs up to thousands of pairs.")
def islands(a, b):
    a.view(0, 2.5, 0, 2.3)
    f = plot(a, (0, 30), (0, 1), (0.36, 0.42, 2.36, 1.98), (0, 10, 20, 30), (0, 0.2, 0.4, 0.6, 0.8, 1),
             "females at the start", "chance to die out")
    for n in range(1, 31):
        a.point(f(n, (DEATH / BIRTH) ** n), color="accent", r=1.7)
    a.caption = "the formula"
    b.view(0, 2.5, 0, 2.3)
    f = plot(b, (0, 4), (0, 50), (0.32, 0.42, 2.2, 1.98), (0, 1, 2, 3, 4), (0, 10, 20, 30, 40, 50),
             "breeding pairs", "percent of populations lost", xlabels=("1", "10", "100", "1,000", "10,000"))
    with open(TABLE, encoding="utf-8") as h:
        for row in csv.DictReader(h):
            mid = math.sqrt(float(row["pairs_low"]) * float(row["pairs_high"]))
            b.point(f(math.log10(mid), float(row["percent_lost"])), color="ink", r=2.2)
    b.caption = "birds of the Channel Islands"
