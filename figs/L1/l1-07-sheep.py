"""L1, Chapter 7, fig:l1-07-sheep (05-sheep-and-winters.md). The counts of the Soay sheep of Hirta from 2002 to 2023 and
the change to the next year, from data/L1/soay-sheep."""

import math
import os

import numpy as np

from _l1_07 import CODE, DATA, frame, rows, w  # noqa: F401
from bhb.figlib import figure

FOLDER = os.path.join(DATA, "soay-sheep", "extract")


@figure("l1-07-sheep", size=(w(1), 2.9), panels=2, cols=2, aspect="auto",
        alt="Two graphs. Panel a, sheep counted in August from 2002 to 2023: the line zigzags between 902 in 2002 and 2,208 in 2009. A"
            " hollow square at 911 in 2009 is labelled predicted. Panel b, change to the next year against the number of sheep: 21 dots,"
            " with the factor from 0.5 to 2 up the side and a level line at 1. The dots with few sheep lie above the line, and most dots"
            " with many sheep lie below it. A straight falling line crosses the level line near 1,770 sheep. Two dots with a ring, near"
            " 2,150 and 2,200 sheep, stand at 0.60 and 0.93.")
def sheep_counts(p1, p2):
    count = {int(r["year"]): int(r["sheep"]) for r in rows(FOLDER, "counts.csv")}
    years = sorted(count)
    frame(p1, (2001, 2024), (0, 2500), "year", "sheep in August", xticks=(2005, 2010, 2015, 2020),
          yticks=(0, 1000, 2000), xticklabels=("2005", "2010", "2015", "2020"), yticklabels=("0", "1{,}000", "2{,}000"))
    p1.path([(y, count[y]) for y in years], color="ink", width=0.8)
    for y in years:
        p1.point((y, count[y]), color="ink", r=2.1)
    a, b = 0.42, 52
    p1.polygon([(2009 - a, 911 - b), (2009 + a, 911 - b), (2009 + a, 911 + b), (2009 - a, 911 + b)], fill="white", color="accent", width=1.2)
    p1.text((2009.6, 880), "predicted", pos="right", color="accent", size="footnotesize")
    p1.caption = "the counts"
    x = np.array([count[y] for y in years[:-1]], float)
    f = np.array([math.log(count[y + 1] / count[y]) for y in years[:-1]])
    slope, height = np.polyfit(x, f, 1)
    ticks = (0.5, 0.7, 1.0, 1.4, 2.0)
    frame(p2, (800, 2300), (math.log(0.5), math.log(2)), "sheep in August", "factor to next year", xticks=(1000, 1500, 2000),
          yticks=[math.log(t) for t in ticks], xticklabels=("1{,}000", "1{,}500", "2{,}000"), yticklabels=("0.5", "0.7", "1", "1.4", "2"))
    p2.segment((800, 0), (2300, 0), color="muted", width=0.8, dash="dashed")
    p2.path([(q, height + slope * q) for q in (880, 2280)], color="accent", width=1.5)
    for q, v, y in zip(x, f, years):
        p2.point((q, v), color="ink", r=2.1)
        if y in (2009, 2011):
            p2.path([(q + 48 * math.cos(t), v + 0.060 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], color="accent", width=1.1)
    p2.caption = "the change after each count"
