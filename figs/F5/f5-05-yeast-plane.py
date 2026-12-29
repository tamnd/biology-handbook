"""F5, Chapter 5, fig:f5-05-yeast-plane. Twelve mixed cultures of yeast in the plane of density and share of makers.

The points were read from the vector drawing of Figure S2 of Sanchez and Gore (2013); see data/F5/yeast-phase-plane."""

import csv
from pathlib import Path

from _f5_05 import CODE, Plot, w  # noqa: F401
from bhb.figlib import figure

DATA = Path(__file__).resolve().parents[2].joinpath("data", "F5", "yeast-phase-plane", "extract", "paths.csv")
ALT = ("Two panels with density from 0 to 70,000 cells in a microlitre to the right and the share of makers from 0 to"
       " 0.9 upwards. All paths start near 60,000 cells and 0.07. Panel a: six paths run left and up. Five end at zero"
       " density with a rising share of makers, and one turns at about 13,000 cells and comes back above 40,000. Panel"
       " b: six paths run left, turn and all come back to between 38,000 and 55,000 cells.")


@figure("f5-05-yeast-plane", size=(w(1), 2.8), panels=2, cols=2, alt=ALT)
def yeast(*cs):
    rows = [r for r in csv.DictReader(DATA.open())]
    for c, which, words in zip(cs, ("sudden", "slow"), ("in one step", "in two steps")):
        c.view(0, 2.52, 0, 2.4)
        c.caption = words
        p = Plot(c, (0.38, 2.36, 0.42, 1.98), (0, 70000), (0, 0.9))
        p.frame((0, 30000, 60000), (0, 0.2, 0.4, 0.6, 0.8), "cells per microlitre", "share of makers")
        mine = [r for r in rows if r["set"] == which and r["makers"]]      # a dead culture has no share
        for k in sorted({r["culture"] for r in mine}):
            q = [(float(r["density"]), float(r["makers"])) for r in mine if r["culture"] == k]
            p.line(q, color="muted", width=0.5)
            for s in q:
                c.point(p.at(*s), color="ink", r=1.5)
