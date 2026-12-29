"""A2, Chapter 15, fig:a2-15-four-hormones (section 3). Four hormones of 20 women over one cycle: the band holds the middle nine tenths, the line is the middle
of the band on a scale of ratios. The values come from data/A2/cycle-hormones."""

import csv
import math
from pathlib import Path

from _a2_15 import head, num, say, w
from bhb.figlib import figure, tint

PANELS = 6           # the numbers 1 to 6 on the curves are the six steps
W, H = w(1), 3.60
DATA = Path(__file__).resolve().parents[2] / "data" / "A2" / "cycle-hormones" / "extract" / "cycle-hormones.csv"
DAYS = (-13, 12)
PW, PH = 2.14, 1.10


def series(name):
    with open(DATA, encoding="utf-8", newline="") as f:
        rows = [(int(r["day_from_ovulation"]), float(r["low_5th"]), float(r["high_95th"])) for r in csv.DictReader(f) if r["hormone"] == name]
    return [r for r in rows if DAYS[0] <= r[0] <= DAYS[1]]


def plot(c, x0, y0, name, title, top, ticks, days):
    """One plot with its lower left corner at (x0, y0); returns the map from the data to the canvas."""
    f = lambda d, v: (x0 + PW * (d - DAYS[0] + 0.5) / (DAYS[1] - DAYS[0] + 1), y0 + PH * v / top)
    for v in ticks:
        c.segment((x0, f(0, v)[1]), (x0 + PW, f(0, v)[1]), color="light", width=0.5)
        c.label((x0 - 0.04, f(0, v)[1]), str(v), pos="left", tick=True, gap=1.0)
    rows = series(name)
    c.polygon([f(d, hi) for d, lo, hi in rows] + [f(d, lo) for d, lo, hi in reversed(rows)], fill=tint("accent", 0.80), color=None)
    c.segment(f(0, 0), f(0, top), color="ink", width=0.9, dash="dashed")
    c.path([f(d, math.sqrt(lo * hi)) for d, lo, hi in rows], color="accent", width=1.6)
    c.path([(x0, y0 + PH), (x0, y0), (x0 + PW, y0)], color="ink", width=0.7)
    for d in (-12, -8, -4, 0, 4, 8, 12):
        c.segment(f(d, 0), (f(d, 0)[0], y0 - 0.035), color="ink", width=0.6)
        if days:
            c.label((f(d, 0)[0], y0 - 0.03), str(d), pos="below", tick=True, gap=1.0)
    c.text((x0 - 0.02, y0 + PH + 0.14), title, pos="right")
    return f


@figure("a2-15-four-hormones", size=(W, H), aspect="equal",
        alt="Four plots with the same axis of days, from 13 days before ovulation to 12 days after it. Day 0 has an upright line. Panel a, FSH: a flat hill at first, then a fall, a peak of about 9 units "
            "one day before ovulation, and low values after it. Panel b, LH: about 5 units, then a sharp peak of about 40 one day before ovulation, then low. Panel c, oestradiol: a slow rise to about "
            "860 picomoles per litre two days before ovulation, a fall, and a second flat hill near 460. Panel d, progesterone: below 1 nanomole per litre before ovulation, then a wide hill of about 36 at day 7 "
            "and a fall. Around each line lies a shaded band. The numbers 1 to 6 of the steps stand on the curves: 1 at the first hill of FSH, 2 at its fall, 3 at the peak of oestradiol, 4 at the peak of LH, "
            "5 at the hill of progesterone and 6 at its fall.")
def four(c):
    c.view(0, W, 0, H)
    xs, ys = (0.36, 3.10), (2.16, 0.48)
    f = plot(c, xs[0], ys[0], "FSH", r"\textbf{(a) FSH} (IU/L)", 16, (0, 5, 10, 15), False)
    num(c, *f(-10.6, 13.1), 1)
    num(c, *f(-4.0, 9.6), 2)
    f = plot(c, xs[1], ys[0], "LH", r"\textbf{(b) LH} (IU/L)", 80, (0, 20, 40, 60, 80), False)
    num(c, *f(-3.4, 52), 4)
    f = plot(c, xs[0], ys[1], "oestradiol", r"\textbf{(c) oestradiol} (pmol/L)", 1600, (0, 500, 1000, 1500), True)
    num(c, *f(-5.6, 1180), 3)
    f = plot(c, xs[1], ys[1], "progesterone", r"\textbf{(d) progesterone} (nmol/L)", 60, (0, 20, 40, 60), True)
    num(c, *f(1.4, 49), 5)
    num(c, *f(11.4, 53), 6)
    say(c, W / 2 + 0.06, 0.10, "days from ovulation")
