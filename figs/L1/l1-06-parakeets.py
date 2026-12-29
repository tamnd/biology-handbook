"""L1, Chapter 6, fig:l1-06-parakeets. A rose-ringed parakeet, and the numbers of two kinds of parakeet in Seville that the
paper prints in its text. Data: data/L1/seville-parakeets."""

import math

from _l1_06 import CODE, PARAKEETS, frame, parakeet, rows, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-06-parakeets", size=(w(1), 2.9), panels=2, cols=2, ratios=(1, 2.1), aspect="auto", share=False,
        alt="Panel a: a drawing of a green parakeet with a red beak, a long tail and a dark ring with a red edge round its"
            " neck, on a branch. Panel b: a graph on an axis with equal steps for 1, 10, 100, 1,000 and 10,000 birds"
            " against the year from 2000 to 2021. Six filled dots for the rose-ringed parakeet stand at 10, 50, 1,000,"
            " 1,200, 1,367 and 6,300. Four rings for the monk parakeet stand at 8, 70, 96 and 1,487.")
def parakeets(a, b):
    a.view(-2.0, 1.75, -2.6, 2.6)
    a.segment((-1.7, -0.12), (1.55, 0.0), color=tint("membrane", 0.2), width=4.5)
    parakeet(a, 0, -0.02, s=1.0, width=0.9)
    frame(b, (1999, 2022), (0, 4), "year", "birds in the city", xticks=(2000, 2005, 2010, 2015, 2020), yticks=range(5),
          yticklabels=["1", "10", "100", "1{,}000", "10{,}000"])
    for r in rows(PARAKEETS, "counts.csv"):
        b.point((r["year"], math.log10(r["ringnecked"])), color="ink", r=2.4)
        if r["monk"]:
            b.point((r["year"], math.log10(r["monk"])), color="ink", hollow=True, r=2.4)
    b.text((2009.8, 3.12), "rose-ringed", pos="left", gap=0, size="footnotesize")
    b.text((2012.2, 1.5), "monk", pos="center", gap=0, size="footnotesize")
    a.caption = "a rose-ringed parakeet"
    b.caption = "two kinds"
