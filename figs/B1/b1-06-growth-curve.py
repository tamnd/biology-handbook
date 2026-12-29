"""B1, Chapter 6, fig:b1-06-growth-curve (section 2). Six hours of a real culture at 41 degrees, on a plain and on a doubling axis."""

import numpy as np

from _b1_06 import CODE, runs, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.1
HOURS, DENSITY = runs([41])[41]
KEEP = HOURS < 6.02
HOURS, DENSITY = HOURS[KEEP], DENSITY[KEEP]
STEPS = [0.025, 0.05, 0.1, 0.2, 0.4]


@figure("b1-06-growth-curve", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two charts of the same readings, one every five minutes for six hours, as small points. Panel a, a plain axis: the cloudiness stays near 0.03 for "
            "about 25 minutes, rises steeply to about 0.28 at two and a half hours, and then levels off near 0.4. Panel b, the same points on an axis where each "
            "step is a doubling. Three parts are marked with brackets: lag from 0 to 0.4 hours, flat; exponential from 0.6 to 1.6 hours, where the points lie on a "
            "straight line; and stationary from 4 hours on, flat. Between exponential and stationary the points bend.")
def growth(a, b):
    box = (0.42, 0.52, 2.38, 2.38)
    for c in (a, b):
        c.view(0, 2.55, 0, 2.70)
        say(c, 2.46, 0.13, "hours", pos="left")
        say(c, 0.02, 2.60, "cloudiness", pos="right")
    f = ph.Frame(a, (0, 6), (0, 0.5), box=box)
    f.axes(x="", y="", xticks=range(0, 7, 2), yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], over=0.08)
    g = ph.Frame(b, (0, 6), (np.log2(0.025), np.log2(0.4) + 0.75), box=box)
    g.axes(x="", y="", xticks=range(0, 7, 2), yticks=[np.log2(s) for s in STEPS], yticklabels=[str(s) for s in STEPS], over=0.08, grid=False)
    for s in STEPS[1:]:
        b.segment(g(0, np.log2(s)), g(6, np.log2(s)), color="light", width=0.6)
    slope = (np.log2(0.160) - np.log2(0.041)) / (1.57 - 0.66)
    b.path([g(0.42, np.log2(0.041) - slope * 0.24), g(1.86, np.log2(0.160) + slope * 0.29)], color="accent", width=1.6)
    for h, d in zip(HOURS, DENSITY, strict=True):
        a.point(f(h, d), color="ink", r=1.1)
        b.point(g(h, np.log2(d)), color="ink", r=1.1)
    top = np.log2(0.4) + 0.42
    for x0, x1 in ((0.02, 0.42), (0.6, 1.6), (4.0, 6.0)):
        b.path([g(x0, top - 0.10), g(x0, top), g(x1, top), g(x1, top - 0.10)], color="muted", width=1.0)
    for x, name in ((0.24, "1"), (1.1, "2"), (5.0, "3")):
        b.text((g(x, 0)[0], g(0, top)[1] + 0.10), name)
    say(b, g(2.05, 0)[0], g(0, np.log2(0.060))[1], "1  lag", pos="right")
    say(b, g(2.05, 0)[0], g(0, np.log2(0.060))[1] - 0.20, "2  exponential", pos="right")
    say(b, g(2.05, 0)[0], g(0, np.log2(0.060))[1] - 0.40, "3  stationary", pos="right")
    a.caption = "plain axis"
    b.caption = "doubling axis"
