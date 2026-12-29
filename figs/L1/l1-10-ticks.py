"""L1, Chapter 10, fig:l1-10-ticks (section 2). Ticks on 365 great tits in 2019 as bars, and the Poisson expectation as a line.
Data: data/L1/tit-ticks/extract/birds-by-ticks.csv."""

import math

from _l1_10 import CODE, birds_by_ticks, frame, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-10-ticks", size=(w(1), 2.75), aspect="auto",
        alt="Bars for the number of birds with 0 to 18 ticks: 145, 75, 52, 36, 20 and then a long low tail to one bird at 18. A line with open dots for random throws: 56 birds with none, 105 with one, 98 with two,"
            " almost none beyond seven.")
def ticks(c):
    n = birds_by_ticks(2019)
    birds = sum(n.values())
    mean = sum(k * v for k, v in n.items()) / birds
    frame(c, (-0.7, 18.7), (0, 150), "number of ticks on the bird", "number of birds", xticks=tuple(range(0, 19, 2)), yticks=(0, 50, 100, 150))
    for k, v in n.items():
        c.polygon([(k - 0.36, 0), (k + 0.36, 0), (k + 0.36, v), (k - 0.36, v)], fill=tint("accent", 0.35), color="accent", width=0.8)
    pts = [(k, birds * math.exp(-mean) * mean ** k / math.factorial(k)) for k in range(0, 19)]
    c.path(pts, color="ink", width=1.1, dash="dashed")
    for p in pts[:9]:
        c.point(p, color="ink", r=2.0, hollow=True)
    c.text((0.55, 140), "counted on 365 birds", pos="right", color="accent")
    c.text((3.05, 88), "expected if the ticks fell at random", pos="right")
    c.text((13.2, 22), "one bird with 18", pos="right", color="accent")
    c.path([(17.9, 15), (18, 5)], color="accent", width=0.7, arrow="->")
