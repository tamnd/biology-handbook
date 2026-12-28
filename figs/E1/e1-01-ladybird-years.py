"""E1, Chapter 1, fig:e1-01-ladybird-years. The share of black two-spot ladybirds at three Dutch towns from 1980 to
2004. The shares and the sample sizes are those of Table 1 of Brakefield and de Jong 2011. A bar is one standard error on
each side, sqrt(p(1 - p)/n), computed here."""

import math

from _e1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph  # noqa: F401

YEARS = [1980, 1991, 1995, 1998, 2004]
DATA = [  # name, colour, dash, hollow, [(per cent black, number of beetles)]
    ("Tilburg", "series1", "solid", False, [(56.2, 8092), (45.4, 196), (44.3, 226), (35.9, 103), (22.2, 72)]),
    ("Etten-Leur", "series2", "dashed", True, [(56.4, 3995), (48.2, 193), (34.5, 232), (34.9, 169), (24.3, 107)]),
    ("Ouddorp", "series3", "dotted", False, [(17.8, 107), (18.0, 139), (19.4, 129), (14.5, 152), (21.7, 83)]),
]
NAMES = {"Tilburg": (1987.2, 54.5, "Tilburg, inland"), "Etten-Leur": (1981.2, 38.5, "Etten-Leur, inland"),
         "Ouddorp": (1981.2, 9.5, "Ouddorp, near the coast")}


@figure("e1-01-ladybird-years", size=(w(0.9), 3.1), aspect="auto",
        alt="A graph of the share of black beetles, from 0 to 60 per cent, against the year, from 1980 to 2004, for"
            " three places. The two inland lines, Tilburg and Etten-Leur, start near 56 per cent and fall to 22 and 24"
            " per cent. The line of Ouddorp, near the coast, stays between 14 and 22 per cent. Small bars at the points"
            " show one standard error, and they are longest in 2004.")
def ladybird_years(c):
    c.axes(1978, 2006, 0, 60, xlabel="", ylabel="", xticks=YEARS, xticklabels=[str(y) for y in YEARS],
           yticks=[0, 20, 40, 60], origin=(1978, 0), over=0.01)
    for name, colour, dash, hollow, rows in DATA:
        shift = {"Tilburg": 0.12, "Etten-Leur": -0.12, "Ouddorp": 0}[name]
        pts = [(y + shift, v) for y, (v, _) in zip(YEARS, rows)]
        c.polyline(pts, color=colour, width=1.2, dash=dash)
        for (x, v), (_, n) in zip(pts, rows):
            e = 100 * math.sqrt(v / 100 * (1 - v / 100) / n)
            c.segment((x, v - e), (x, v + e), color=colour, width=0.8)
            c.point((x, v), color=colour, hollow=hollow, r=2.0)
        x, y, t = NAMES[name]
        c.text((x, y), t, pos="right", color=colour)
    c.text((1978, 65), "black beetles in each 100", pos="right")
    c.text((1992, -9), "year of the sample", pos="center")
