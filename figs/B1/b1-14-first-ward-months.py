"""B1, Chapter 14, fig:b1-14-first-ward-months (01-two-wards-in-vienna.md). Deaths of mothers per 100 births in the first ward, month by month."""

import csv
from pathlib import Path

from _b1_14 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.75
DATA = Path(__file__).resolve().parents[2] / "data" / "B1" / "vienna-wards" / "extract" / "months.csv"
BASIN = 1847 + 4.5 / 12


@figure("b1-14-first-ward-months", size=(W, H), aspect="equal",
        alt="A plot of deaths of mothers per 100 births in the first ward for 98 months, from January 1841 to March 1849. Each month is a dot. Until May 1847 the dots jump between "
            "0.5 and 31. The highest is December 1842. From June 1847 all dots lie below 5, and two lie at zero. An upright dashed line marks the basin in May 1847. A flat line "
            "at 10.5 marks the mean before, and one at 2.2 the mean after.")
def months(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (1840.85, 1849.5), (0, 33), box=(0.42, 0.50, W - 0.20, H - 0.36))
    f.axes("", "", xticks=range(1841, 1850), yticks=(0, 10, 20, 30), xticklabels=[str(y) for y in range(1841, 1850)],
           yticklabels=("0", "10", "20", "30"), grid=False, over=(0.08, 0.08))
    with DATA.open() as h:
        rows = [(int(r["year"]) + (int(r["month"]) - 0.5) / 12, float(r["percent_ward1"])) for r in csv.DictReader(h)]
    assert len(rows) == 98
    c.segment(f(BASIN, 0), f(BASIN, 33), color="muted", width=1.1, dash="dashed")
    say(c, f(BASIN, 0)[0], H - 0.27, "the basin")
    c.segment(f(1841, 10.5), f(BASIN, 10.5), color="accent", width=1.6)
    c.segment(f(BASIN, 2.2), f(1849.25, 2.2), color="accent", width=1.6)
    for x, y in rows:
        c.circle(f(x, y), 0.028, fill="ink", color=None)
    say(c, f(1849.3, 0)[0], f(0, 7.8)[1], "mean 2.2", pos="left", color="accent")
    say(c, f(1845.1, 0)[0], f(0, 21.5)[1], "mean 10.5", color="accent")
    c.path([(f(1845.1, 0)[0], f(0, 19.6)[1]), f(1845.1, 10.9)], color="accent", width=0.7)
    say(c, f(1845.1, 0)[0], 0.17, "start of the year")
    say(c, 0.02, H - 0.10, "deaths per 100 births", pos="right")
