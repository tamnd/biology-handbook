"""P1, Chapter 10, fig:p1-10-durian-night (03-visitors-that-carry-pollen.md). The hours of a durian flower and five treatments.

Hours and per cents: Bumrungsri and co-workers (2009)."""

import math

import numpy as np

from _p1_10 import CREAM, LEAF, YOUNG, bat, curve, lead, line, loop, oval, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6
X0, HOUR = 0.42, 0.462
T = 2.12


def at(h):
    return X0 + (h - 16) * HOUR


def flower(c, x, y):
    """A durian flower that hangs on its stalk: five petals turned back and a brush of stamens with the style."""
    line(c, (x, y + 0.62), (x, y + 0.30), color="ink", width=3.6)
    line(c, (x, y + 0.62), (x, y + 0.30), color="plastid", width=2.4)
    for k, a in enumerate(np.linspace(-0.27, 0.27, 11)):
        p = curve([(x + a * 0.3, y + 0.12), (x + a * 0.8, y - 0.12), (x + a * 1.15, y - 0.34 + 0.25 * abs(a))], 20)
        c.path(p, color="ink", width=0.6)
        c.polygon(oval(*p[-1], 0.028, 0.038), fill="series2", color="ink", width=0.4)
    for m in (1, -1):
        c.polygon(np.vstack([curve([(x + 0.03 * m, y + 0.20), (x + 0.20 * m, y + 0.12), (x + 0.36 * m, y + 0.28), (x + 0.42 * m, y + 0.44)], 20),
                             curve([(x + 0.42 * m, y + 0.44), (x + 0.24 * m, y + 0.38), (x + 0.10 * m, y + 0.28)], 14)]), fill=CREAM, color="ink", width=0.9)
    c.polygon(loop([(x - 0.13, y + 0.18), (x - 0.07, y + 0.05), (x + 0.07, y + 0.05), (x + 0.13, y + 0.18), (x + 0.08, y + 0.34), (x - 0.08, y + 0.34)]), fill=CREAM, color="ink", width=0.9)
    c.polygon(loop([(x - 0.15, y + 0.30), (x, y + 0.24), (x + 0.15, y + 0.30), (x + 0.08, y + 0.42), (x - 0.08, y + 0.42)]), fill=LEAF, color="ink", width=0.9)
    c.path([(x, y + 0.05), (x + 0.01, y - 0.40)], color="plastid", width=1.8)
    c.circle((x + 0.01, y - 0.43), 0.045, fill=LEAF, color="ink", width=0.7)


@figure("p1-10-durian-night", size=(W, H), aspect="equal",
        alt="Two parts. Above, a time line from 16 to 2 o'clock with a durian flower hanging above it and a bat flying to it. Marks: petals open at 16:30, anthers split at 19:30 "
            "to 20:00, stamens fall at about 1:00. A bar shows that the stigma can take pollen before the anthers split. Below, bars for the share of flowers with a fruit after "
            "two months: crossed by hand 12.2 percent, open without stamens 8.7, open 5.1. Two more lines, insects only and own pollen only, say no ripe fruit.")
def durian_night(c):
    c.view(0, W, 0, H)
    # the night behind the time line
    c.polygon([(at(18.5), T - 0.05), (at(26), T - 0.05), (at(26), T + 0.05), (at(18.5), T + 0.05)], fill="muted", color=None)
    c.polygon([(at(16), T - 0.05), (at(18.5), T - 0.05), (at(18.5), T + 0.05), (at(16), T + 0.05)], fill="white", color=None)
    c.polygon([(at(16), T - 0.05), (at(26), T - 0.05), (at(26), T + 0.05), (at(16), T + 0.05)], color="ink", width=0.8)
    for h in range(16, 27, 2):
        c.path([(at(h), T - 0.05), (at(h), T - 0.11)], color="ink", width=0.7)
        say(c, at(h), T - 0.21, str(h if h < 24 else h - 24))
    for h in (16.5, 19.75, 25):
        c.polygon([(at(h), T + 0.07), (at(h) - 0.05, T + 0.17), (at(h) + 0.05, T + 0.17)], fill="series2", color="ink", width=0.5)
    say(c, at(16.5) - 0.28, T + 0.30, "petals open", pos="right")
    say(c, at(19.75) + 0.05, T + 0.30, "anthers split")
    say(c, at(26) + 0.10, T + 0.30, "stamens fall", pos="left")
    flower(c, 2.72, H - 0.62)
    bat(c, 4.12, H - 0.50, 0.96, angle=70)
    # the stigma is ready before the anthers
    c.polygon([(at(16.5), T + 0.47), (at(19.5), T + 0.47), (at(19.5), T + 0.57), (at(16.5), T + 0.57)], fill=tint("plastid", 0.45), color="ink", width=0.7)
    say(c, 0.33, T + 0.72, "stigma ready", pos="right")
    # the treatments
    bx, per = 2.52, 0.163
    rows = [("crossed by hand", 12.2), ("open, no stamens", 8.7), ("open", 5.1), ("insects only", None), ("own pollen only", None)]
    for k, (words, v) in enumerate(rows):
        y = 1.43 - 0.29 * k
        say(c, bx - 0.10, y, words, pos="left")
        if v is None:
            say(c, bx + 0.06, y, "no ripe fruit", pos="right")
        else:
            c.polygon([(bx, y - 0.09), (bx + v * per, y - 0.09), (bx + v * per, y + 0.09), (bx, y + 0.09)], fill=tint("series2", 0.45), color="ink", width=0.7)
            c.label((bx + v * per + 0.06, y), rf"{v}\,\%", pos="right")
    c.path([(bx, 1.60), (bx, 0.10)], color="ink", width=0.9)
