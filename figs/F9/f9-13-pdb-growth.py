"""F9, Chapter 13, fig:f9-13-pdb-growth (05-dayhoffs-book-and-the-protein-bank.md). New entries in the Protein Data Bank per year, from the statistics of the bank."""

import math

from _f9_13 import ENTRIES, rows, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.95), 2.9


@figure("f9-13-pdb-growth", size=(W, H), aspect="equal",
        alt="A chart with the years 1976 to 2026 across and new entries per year on a scale that goes up by tens, from 1 to 100,000. Points lie between 6 and"
        " 36 until 1987, then climb to 74 in 1989, 696 in 1993 and 1,289 in 1994, and more slowly to 17,959 in 2026. A dashed vertical line at 1989 is marked "
        "guidelines for deposit.")
def pdb_growth(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (1975, 2028), (0, 5), box=(0.72, 0.42, W - 0.16, 2.58))
    for k in range(1, 6):
        c.segment(f(1975, k), f(2028, k), color="light", width=0.6)
    f.axes("", "", xticks=range(1980, 2021, 10), xticklabels=[str(k) for k in range(1980, 2021, 10)], yticks=range(6), yticklabels=["1", "10", "100", "1{,}000", "10{,}000", "100{,}000"], grid=False, over=(0.10, 0.12))
    say(c, 0.80, H - 0.10, "new entries in the year", pos="right")
    say(c, (0.72 + W - 0.16) / 2, 0.09, "year")
    c.path([f(1989, 0), f(1989, 4.35)], color="ink", width=1.1, dash="dashed")
    x, y = f(1989, 4.55)
    say(c, x, y, "1989: guidelines for deposit")
    for r in rows(ENTRIES):
        c.circle(f(float(r["year"]), math.log10(float(r["released"]))), 0.030, fill="accent", color="ink", width=0.5)
