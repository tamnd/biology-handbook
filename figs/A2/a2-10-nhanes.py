"""A2, Chapter 10, fig:a2-10-nhanes (section 8). Mean blood pressure by age and sex, from the table that the data lab makes."""

import csv
import os

from _a2_10 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.75
TABLE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "A2", "nhanes-pressure", "extract", "by-age.csv")


def lines(column):
    out = {"F": [], "M": []}
    with open(TABLE, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            lo, hi = float(r["age_from"]), float(r["age_to"])
            out[r["sex"]].append((83 if lo >= 80 else (lo + hi + 1) / 2, float(r[column])))
    return out


@figure("a2-10-nhanes", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Panel a: mean systolic pressure of women and men by age, with weights. Women start at 101 millimetres of mercury at 8 to 12 years, have 107 at 18 to 29, and "
            "rise to 140 at 80 and over. Men start at 103, have 117 at 18 to 29, and level off at about 129 from 60 years on. The two lines cross at about 70 years. "
            "Panel b: mean diastolic pressure. Both lines rise from about 60 to 77 for women and 79 for men at 40 to 59 years, and fall to about 70 at 80 and over.")
def nhanes(a, b):
    for c, column, lo, hi, ticks, name in ((a, "systolic", 90, 145, [100, 120, 140], "systolic"), (b, "diastolic", 50, 85, [50, 60, 70, 80], "diastolic")):
        c.view(0, 2.58, 0, 2.44)
        f = ph.Frame(c, (0, 90), (lo, hi), box=(0.42, 0.44, 2.46, 2.16))
        f.axes("", "", xticks=[0, 20, 40, 60, 80], yticks=ticks, grid=False, over=0.06)
        say(c, 0.10, 2.36, "mmHg", pos="right")
        say(c, 1.44, 0.10, "age in years")
        for sex, colour, mark in (("F", "series5", "o"), ("M", "series1", "s")):
            pts = [f(*q) for q in lines(column)[sex]]
            c.path(pts, color=colour, width=1.8)
            for x, y in pts:
                if mark == "o":
                    c.circle((x, y), 0.036, fill=colour, color=None)
                else:
                    c.polygon([(x - 0.032, y - 0.032), (x + 0.032, y - 0.032), (x + 0.032, y + 0.032), (x - 0.032, y + 0.032)], fill=colour, color=None)
        c.caption = name
        if c is a:
            say(c, *f(27, 127), "men", color="series1")
            say(c, *f(47, 106), "women", color="series5")
        else:
            say(c, *f(27, 80), "men", color="series1")
            say(c, *f(46, 69), "women", color="series5")
