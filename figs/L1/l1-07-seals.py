"""L1, Chapter 7, fig:l1-07-seals (04-the-seals-come-back.md). Harbour seals ashore around the San Juan Islands, from
data/L1/washington-seals, with two curves fitted by least squares."""

import math
import os

from _l1_07 import CODE, DATA, ROCK, Stretch, frame, rows, seal, w  # noqa: F401
from bhb.figlib import figure

FOLDER = os.path.join(DATA, "washington-seals", "extract")
N0, R, K = 840.0, 0.179, 5308.0          # the fit with a limit
M0, S = 1203.0, 0.0740                   # the fit without a limit


@figure("l1-07-seals", size=(w(1), 3.1), aspect="auto",
        alt="A graph with the year from 1978 to 2000 along the bottom and seals ashore from 0 to 6,000 up the side. Eighteen dots show"
            " the counts, from 852 in 1978 to 5,330 in 1996 and 3,588 in 1999. A full line, growth with a limit, passes from 840 in"
            " 1978 through 2,600 in 1987 and bends to 4,700 in 1999. A dashed line, growth without a limit, starts higher, passes below"
            " the dots of the middle years and ends above the last dots. A small drawing shows a seal on a rock.")
def seals(c):
    frame(c, (1977, 2001), (0, 6000), "year", "seals ashore", xticks=(1980, 1985, 1990, 1995, 2000),
          yticks=(0, 2000, 4000, 6000), xticklabels=("1980", "1985", "1990", "1995", "2000"),
          yticklabels=("0", "2{,}000", "4{,}000", "6{,}000"))
    years = [1978 + 0.25 * k for k in range(85)]
    c.path([(t, M0 * math.exp(S * (t - 1978))) for t in years], color="ink", width=1.1, dash="dashed")
    c.path([(t, K / (1 + (K - N0) / N0 * math.exp(-R * (t - 1978)))) for t in years], color="accent", width=1.6)
    for r in rows(FOLDER, "counts.csv"):
        if r["region"] == "San Juan Islands":
            c.point((int(r["year"]), int(r["seals_ashore"])), color="ink", r=2.3)
    c.segment((1991.6, 1500), (1993.0, 1500), color="accent", width=1.6)
    c.text((1993.3, 1500), "growth with a limit", pos="right", size="footnotesize")
    c.segment((1991.6, 900), (1993.0, 900), color="ink", width=1.1, dash="dashed")
    c.text((1993.3, 900), "growth without a limit", pos="right", size="footnotesize")
    d = Stretch(c, 1981.6, 4350, 5.15, 2600)
    d.spline([(-0.62, -0.15), (-0.50, 0.03), (-0.1, 0.07), (0.3, 0.05), (0.55, 0.0), (0.66, -0.15)], closed=True, fill=ROCK, color="ink", width=0.8)
    seal(d, 0, 0.06, 0.95)
