"""L1, Chapter 16, fig:l1-16-mauna-loa. Carbon dioxide at Mauna Loa: the months since 1958, and the mean wave of a year."""

import os

from _l1_16 import CODE, ROOT, frame, rows, w  # noqa: F401
from bhb.figlib import figure

DATA = os.path.join(ROOT, "data", "L1", "mauna-loa-co2", "extract")
MONTHS = rows(DATA, "monthly.csv")
WAVE = [sum(p - q for y, k, p, q in MONTHS if k == m and 2016 <= y <= 2025) / 10 for m in range(1, 13)]
assert len([1 for y, k, p, q in MONTHS if 2016 <= y <= 2025]) == 120


@figure("l1-16-mauna-loa", size=(w(1), 2.55), panels=2, cols=2, aspect="auto", share=False, ratios=(1.35, 1),
        alt="Panel a, carbon dioxide at Mauna Loa in parts in a million from 1958 to 2026: a wavy line rises from 316 to about 429"
            " and gets steeper. Panel b, the mean wave of one year: dots rise to 3.4 above the trend in May and fall to 3.5 below"
            " it in September.")
def mauna_loa(a, b):
    frame(a, (1955, 2030), (300, 440), xname="year", yname="molecules in each million", xticks=(1960, 1980, 2000, 2020),
          yticks=(300, 340, 380, 420))
    a.path([(y + (m - 0.5) / 12, p) for y, m, p, _ in MONTHS], color="accent", width=0.9)
    a.caption = "since 1958"
    frame(b, (0, 13), (-4, 4), xname="month", yname="difference from the trend", xticks=(1, 3, 5, 7, 9, 11), yticks=(-4, -2, 0, 2, 4),
          xticklabels=[rf"\text{{{m}}}" for m in ("Jan", "Mar", "May", "Jul", "Sep", "Nov")])
    b.segment((0, 0), (13, 0), color="muted", width=0.8)
    b.path([(m + 1, v) for m, v in enumerate(WAVE)], color="muted", width=0.8)
    for m, v in enumerate(WAVE):
        b.point((m + 1, v), color="accent", r=2.0)
    b.caption = "one year"
