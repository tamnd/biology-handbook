"""B1, Chapter 9, fig:b1-09-skew (section 1). The running sum of G minus C along the genome of E. coli K-12, from the 465 windows of the data set."""

import numpy as np

from _b1_09 import GENOME, rows, say, w
from bhb.figlib import figure

W, H = w(1), 2.75


@figure("b1-09-skew", size=(W, H), aspect="auto",
        alt="A line chart. The horizontal axis is the place on the genome in millions of base pairs, from 0 to 4.64. The vertical axis is the running sum of G minus C in "
            "thousands of letters. The line starts at 0, climbs with small steps to about 25 at 1.55 million, falls to about minus 14 at 3.92 million, and climbs "
            "again to about minus 3 at the end. A dot marks the highest point, and a second dot marks the lowest point, where copying starts.")
def skew(c):
    d = rows("windows")
    x = np.array([int(r["end"]) for r in d]) / 1e6
    y = np.cumsum([int(r["G"]) - int(r["C"]) for r in d]) / 1e3
    c.view(-0.42, 5.0, -20, 33)
    c.axes(0, 4.75, -18, 28, xlabel="", ylabel="", xticks=[1, 2, 3, 4], yticks=[-10, 10, 20], over=0.0)
    c.curve(np.stack([np.r_[0, x], np.r_[0, y]], axis=1), color="accent", width=1.3)
    hi, lo = int(np.argmax(y)), int(np.argmin(y))
    c.point((x[hi], y[hi]))
    c.point((x[lo], y[lo]))
    say(c, x[hi] + 0.08, y[hi] + 0.6, "highest", pos="right")
    say(c, x[lo], y[lo] - 3.6, "lowest: copying starts")
    say(c, 0.08, 30.2, "running sum of G minus C, in thousands", pos="right")
    say(c, 4.98, 3.6, "millions of base pairs", pos="left")
