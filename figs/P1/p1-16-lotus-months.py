"""P1, Chapter 16, fig:p1-16-lotus-months (section 6). The records of the lotus from Viet Nam in GBIF by month, with the DNA sequences apart."""

import csv
import os

import numpy as np

from _p1_16 import PALE, say, w
from bhb.figlib import figure

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "P1", "lotus-records", "extract", "months.csv")
W, H = w(1), 3.10
X0, X1, Y0, UP = 0.52, W - 0.05, 0.42, 2.45 / 240
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def read():
    with open(DATA, newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["month"].isdigit()]
    total = [int(r["records"]) for r in rows]
    seq = [int(r["insdc_sequences"]) for r in rows]
    assert len(rows) == 12 and sum(total) == 480 and total[5] == 230 and seq[5] == 202 and seq[2] == 2 and sum(seq) == 204
    assert min(total) == 12 and max(t for k, t in enumerate(total) if k != 5) == 34
    return total, seq


@figure("p1-16-lotus-months", size=(W, H), aspect="equal",
        alt="A bar chart of the twelve months. The bars of eleven months are between 12 and 34 records high. The bar of June reaches 230. In June a hatched part of 202 stands "
            "for DNA sequences, and a plain part of 28 for all other records. March has 2 sequences.")
def months(c):
    c.view(0, W, 0, H)
    total, seq = read()
    for v in (0, 50, 100, 150, 200):
        y = Y0 + v * UP
        if v:
            c.path([(X0, y), (X1, y)], color="muted", width=0.4, dash="dotted")
        say(c, X0 - 0.06, y, str(v), pos="left")
    step = (X1 - X0) / 12
    for k, (t, s) in enumerate(zip(total, seq, strict=True)):
        x = X0 + step * (k + 0.5)
        a, b = x - 0.32 * step, x + 0.32 * step
        y1, y2 = Y0 + (t - s) * UP, Y0 + t * UP
        c.polygon([(a, Y0), (b, Y0), (b, y1), (a, y1)], fill=PALE, color="ink", width=0.8)
        if s:
            c.polygon([(a, y1), (b, y1), (b, y2), (a, y2)], fill="white", color="accent", width=1.0)
            for h in np.arange(y1 - (b - a), y2, 0.06):
                p, q = max(0.0, y1 - h), min(b - a, y2 - h)
                if q > p:
                    c.path([(a + p, h + p), (a + q, h + q)], color="accent", width=0.8)
        if s < 10:
            say(c, x, y2 + 0.10, str(t))
        say(c, x, Y0 - 0.13, MONTHS[k])
    c.path([(X0, Y0), (X1, Y0)], color="ink", width=1.0)
    x = X0 + step * 5.5
    say(c, x, Y0 + 230 * UP + 0.10, "230")
    say(c, x + 0.32, Y0 + 150 * UP + 0.12, "202 DNA sequences", pos="right")
    say(c, x + 0.32, Y0 + 28 * UP + 0.36, "28 other records", pos="right")
    c.path([(x + 0.32, Y0 + 28 * UP + 0.30), (x + 0.14, Y0 + 20 * UP)], color="ink", width=0.6)
    say(c, X0 + 0.02, H - 0.12, "number of records", pos="right")
    say(c, (X0 + X1) / 2, 0.09, "month")
