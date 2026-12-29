"""A2, Chapter 16, fig:a2-16-people-dots (section 5). Each of 21 people is a dot: the change of the highest oxygen uptake after two kinds of training (data set training-twenty-one)."""

import csv
import os

from _a2_16 import head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45
FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "A2", "training-twenty-one", "extract", "change-in-steps.csv")


@figure("a2-16-people-dots", size=(W, H), aspect="equal",
        alt="Two rows of dots over one axis, the change of the highest oxygen uptake from minus 400 to plus 1,000 millilitres a minute. Each dot is a person and stands "
            "in a step of 100. Upper row, steady cycling, from left to right: 1 dot from minus 300 to minus 200, 3, 3, 2 from 0 to 100, 7 from 100 to 200, 2, 1, 1, "
            "and one far to the right from 900 to 1,000. Lower row, short sprints: 1 dot from minus 400 to minus 300, 1, 2, 4, 3 from 0 to 100, 3, 3, 1, 2, none, "
            "and 1 from 600 to 700. A grey band around zero, 107 to each side, marks the error of the test. A small triangle marks the mean of each row, 120 and 90.")
def dots(c):
    c.view(0, W, 0, H)
    x0, x1 = 0.12, W - 0.12
    at = lambda v: x0 + (v + 400) / 1400 * (x1 - x0)
    with open(FILE, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    top = H - 0.24
    c.polygon([(at(-107), 0.50), (at(107), 0.50), (at(107), top), (at(-107), top)], fill=tint("muted", 0.86), color=None)
    say(c, at(0), top + 0.12, "error of the test")
    for name, y, mean, words in (("steady cycling", 1.80, 120, "steady cycling"), ("short sprints", 0.62, 90, "short sprints")):
        c.segment((x0, y), (x1, y), color="ink", width=0.8)
        for r in rows:
            if r["programme"] != name:
                continue
            x = at((int(r["from_ml_per_min"]) + int(r["below_ml_per_min"])) / 2)
            for k in range(int(r["people"])):
                c.circle((x, y + 0.095 + 0.185 * k), 0.085, fill=tint("accent", 0.35), color="ink", width=0.6)
        m = at(mean)
        c.polygon([(m, y - 0.01), (m - 0.075, y - 0.14), (m + 0.075, y - 0.14)], fill="ink", color=None)
        say(c, m + 0.11, y - 0.12, f"mean {mean}", pos="right")
        head(c, at(330), y + 0.78, words, pos="right")
    y = 0.38
    for v in range(-400, 1001, 200):
        c.segment((at(v), y), (at(v), y + 0.05), width=0.8)
        lab = f"{v:,}".replace("-", "") if v >= 0 else f"$-{-v}$"
        say(c, at(v) + (-0.05 if v == 1000 else 0.04 if v == -400 else 0), y - 0.11, lab)
    c.segment((x0, y + 0.05), (x1, y + 0.05), width=0.8)
    say(c, W / 2, 0.06, "change of the highest oxygen uptake, mL a minute")
