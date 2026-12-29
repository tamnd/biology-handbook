"""B1, Chapter 14, fig:b1-14-two-wards (01-two-wards-in-vienna.md). Deaths of mothers per 100 births in both wards, 1833 to 1858, from data/B1/vienna-wards."""

import csv
from pathlib import Path

from _b1_14 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.75
DATA = Path(__file__).resolve().parents[2] / "data" / "B1" / "vienna-wards" / "extract" / "years.csv"


@figure("b1-14-two-wards", size=(W, H), aspect="equal",
        alt="A line plot of deaths of mothers per 100 births, for each year from 1833 to 1858. Until 1840 the lines of the two wards cross several times and lie between 2 and 10. "
            "From 1841 to 1846 the line of the first ward lies far above the other, with a peak near 16 in 1842. Two upright dashed lines mark the order of October 1840 and "
            "the basin of May 1847. In 1848 both lines meet near 1. Later they run close together, and both rise in 1854.")
def two_wards(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (1832.5, 1859), (0, 17), box=(0.42, 0.50, W - 0.20, H - 0.36))
    f.axes("", "", xticks=(1835, 1840, 1845, 1850, 1855), yticks=(0, 5, 10, 15), xticklabels=("1835", "1840", "1845", "1850", "1855"),
           yticklabels=("0", "5", "10", "15"), grid=False, over=(0.10, 0.08))
    with DATA.open() as h:
        rows = list(csv.DictReader(h))
    assert len(rows) == 26
    for x, words in ((1840.3, "the order"), (1846.9, "the basin")):
        c.segment(f(x, 0), f(x, 17), color="muted", width=1.1, dash="dashed")
        say(c, f(x, 0)[0], H - 0.27, words)
    years = [int(r["year"]) for r in rows]
    for col, color in (("percent_ward2", "ink"), ("percent_ward1", "accent")):
        p = f.pts(years, [float(r[col]) for r in rows])
        c.path(p, color=color, width=1.8)
        for q in p:
            c.circle(q, 0.026, fill=color, color=None)
    say(c, f(1842.35, 0)[0], f(0, 15.2)[1], "first ward", pos="right", color="accent")
    say(c, f(1841.0, 0)[0], f(0, 1.1)[1], "second ward", pos="right")
    say(c, f(1845.8, 0)[0], 0.17, "year")
    say(c, 0.02, H - 0.10, "deaths per 100 births", pos="right")
