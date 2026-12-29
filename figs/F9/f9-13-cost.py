"""F9, Chapter 13, fig:f9-13-cost (02-a-genome-made-by-many-hands.md). The price of one human genome on 78 dates, from the table of the institute."""

import math

from _f9_13 import COST, FAINT, rect, rows, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.2


def when(date):
    y, m, d = (int(t) for t in date.split("-"))
    return y + (m - 1) / 12 + d / 365


@figure("f9-13-cost", size=(W, H), aspect="equal",
        alt="A graph with the years from 2001 to 2022 across and the cost of one human genome in dollars upwards, on a scale where each step is ten times. Dots "
        "start at 95 million dollars in September 2001 and fall slowly to 7 million in October 2007. Then they fall steeply to 47 thousand in January 2010, and"
        " end near 500 dollars in 2022. A dashed line that halves every two years falls much more slowly and ends at about 74 thousand dollars. A shaded band "
        "marks 2007 to 2008, with the words new machines, new way of counting.")
def cost(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (2001, 2023), (2, 8), box=(0.62, 0.42, W - 0.16, 2.88))
    t = [(when(r["date"]), float(r["dollars_per_genome"])) for r in rows(COST)]
    p, q = f(2007.79, 2), f(2008.79, 8)
    rect(c, p[0], p[1], q[0], q[1], fill=FAINT, color=None)
    for k in range(3, 9):
        c.segment(f(2001, k), f(2023, k), color="light", width=0.6)
    f.axes("", "", xticks=range(2002, 2023, 4), xticklabels=[str(k) for k in range(2002, 2023, 4)], yticks=range(2, 9), yticklabels=["10^{%d}" % k for k in range(2, 9)], grid=False, over=(0.10, 0.12))
    say(c, 0.72, H - 0.10, "dollars for one genome", pos="right")
    say(c, (0.62 + W - 0.16) / 2, 0.09, "year")
    a, b = t[0], t[-1]
    c.path([f(a[0], math.log10(a[1])), f(b[0], math.log10(a[1]) - math.log10(2) * (b[0] - a[0]) / 2)], color="ink", width=1.3, dash="dashed")
    for x, y in t:
        c.circle(f(x, math.log10(y)), 0.028, fill="accent", color="ink", width=0.5)
    x, y = f(2016.8, 6.72)
    say(c, x, y, "half every two years")
    x, y = f(2009.1, 7.55)
    say(c, x, y + 0.08, "new machines,", pos="right")
    say(c, x, y - 0.09, "new way of counting", pos="right")
    x, y = f(2013.2, 3.33)
    say(c, x, y, "the table", pos="left", color="accent")
