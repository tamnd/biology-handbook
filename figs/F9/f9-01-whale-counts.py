"""F9, Chapter 1, fig:f9-01-whale-counts. The estimates of the time and the corrected counts (data set F9/bowhead-estimates)."""

from _f9_01 import CODE, frame, table, w  # noqa: F401
from bhb.figlib import figure

THEN = [(int(r["year"]), int(r["estimate"])) for r in table("printed-then.csv")]
CORRECTED = [(int(r["year"]), int(r["estimate"]), int(r["low95"]), int(r["high95"]))
             for r in table("corrected.csv") if r["method"] == "ice"]


@figure("f9-01-whale-counts", size=(w(1), 3.0), aspect="auto",
        alt="Number of bowhead whales from 1975 to 2020. Open squares, printed at the time: 1,300 in 1977, 2,264 for 1978,"
            " 4,417 in 1985, 7,200 in 1987, 7,800 in 1988, 8,200 in 1996. Points with bars, corrected later: 4,765 for"
            " 1978, 8,167 in 1993, 16,820 in 2011, 14,025 in 2019.")
def counts(c):
    frame(c, 1975, 2021, 0, 22000, x="year", y="number of whales", xticks=[1980, 1990, 2000, 2010, 2020],
          xticklabels=["1980", "1990", "2000", "2010", "2020"], yticks=[0, 5000, 10000, 15000, 20000],
          yticklabels=["0", "$5{,}000$", "$10{,}000$", "$15{,}000$", "$20{,}000$"], grid=False, drop=0.2, lift=0.12)
    for x, n, lo, hi in CORRECTED:
        c.segment((x, lo), (x, hi), color="accent", width=1.0)
        for v in (lo, hi):
            c.segment((x - 0.25, v), (x + 0.25, v), color="accent", width=1.0)
        c.point((x, n), color="accent", r=2.5)
    for x, n in THEN:
        c.polygon([(x - 0.42, n - 330), (x + 0.42, n - 330), (x + 0.42, n + 330), (x - 0.42, n + 330)], fill="white", color="ink",
                  width=1.2)
    c.text((1996.9, 7300), "\\strut printed at the time", pos="right", size="footnotesize", color="ink")
    c.text((2010.2, 16900), "\\strut corrected later", pos="left", size="footnotesize", color="accent")
