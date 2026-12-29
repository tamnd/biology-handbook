"""B1, Chapter 8, fig:b1-08-survival (section 1). Living E. coli in warm strawberry nectar, from data/B1/heat-ecoli."""

import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

from _b1_08 import say, w
from bhb.figlib import figure

W, H = w(1), 3.3
X0, X1, Y0, Y1 = 0.85, 4.85, 0.52, 3.02
DATA = Path(__file__).resolve().parents[2] / "data/B1/heat-ecoli/extract/heat-ecoli.csv"


def means():
    d = defaultdict(list)
    for r in csv.DictReader(open(DATA)):
        if r["log10_per_ml"] not in ("", "NA"):
            d[int(float(r["temperature_c"])), float(r["t_min"])].append(float(r["log10_per_ml"]))
    return {k: sum(v) / len(v) for k, v in d.items()}


def X(t):
    return X0 + (X1 - X0) * t / 2.1


def Y(lg):
    return Y0 + (Y1 - Y0) * (lg - 0.5) / 7.5


def mark(c, kind, x, y):
    if kind == 60:
        c.circle((x, y), 0.052, fill="white", color="ink", width=1.4)
    elif kind == 65:
        c.polygon([(x - 0.05, y - 0.05), (x + 0.05, y - 0.05), (x + 0.05, y + 0.05), (x - 0.05, y + 0.05)], fill="accent", color="accent", width=1.0)
    else:
        c.polygon([(x - 0.06, y - 0.045), (x + 0.06, y - 0.045), (x, y + 0.065)], fill="ink", color="ink", width=1.0)


@figure("b1-08-survival", size=(W, H), aspect="equal",
        alt="A plot of living cells in a millilitre on a log scale against the time from 0 to 2 minutes. All three lines start near 30 million. Round points for 60 degrees fall to 3.1 million at one minute and 200,000 at two. Squares for 65 degrees fall to 103,000 and 2,600. Triangles for 70 degrees fall to 1,800 at half a minute and 10 at one minute.")
def survival(c):
    c.view(0, W, 0, H)
    m = means()
    for k, lab in ((1, "10"), (2, "100"), (3, r"1,000"), (4, "10,000"), (5, "100,000"), (6, "1 million"), (7, "10 million"), (8, "100 million")):
        c.segment((X0, Y(k)), (X1, Y(k)), color="light", width=0.6)
        say(c, X0 - 0.05, Y(k), lab, pos="left", size="footnotesize")
    for t, lab in ((0, "0"), (0.5, "0.5"), (1, "1"), (1.5, "1.5"), (2, "2")):
        c.segment((X(t), Y0), (X(t), Y0 - 0.05), color="ink", width=0.8)
        say(c, X(t), Y0 - 0.16, lab, size="footnotesize")
    c.segment((X0, Y0), (X1 + 0.1, Y0), color="ink", width=0.9)
    c.segment((X0, Y0), (X0, Y1 + 0.02), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.12, "time at this temperature (min)")
    say(c, 0.02, H - 0.10, "living cells in 1 ml", pos="right")
    for T, col, at in ((60, "ink", 2.0), (65, "accent", 2.0), (70, "ink", 1.0)):
        ts = [t for (q, t) in sorted(m) if q == T]
        ys = [m[T, t] for t in ts]
        s, b = np.polyfit(ts, ys, 1)
        c.segment((X(0), Y(b)), (X(ts[-1]), Y(b + s * ts[-1])), color=col, width=1.4)
        for t, y in zip(ts, ys, strict=True):
            mark(c, T, X(t), Y(y))
    say(c, X(1.72), Y(6.25), r"60\,\textdegree C")
    say(c, X(1.72), Y(4.45), r"65\,\textdegree C", color="accent")
    say(c, X(0.92), Y(2.5), r"70\,\textdegree C", pos="right")
    assert math.isclose(10 ** m[65, 1.0], 103000, rel_tol=0.02)
