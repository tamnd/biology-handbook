"""P1, Chapter 12, fig:p1-12-spore-distance (section 6). The share of pots with new Discelium nudum against the distance from one source of spores.
Counts of pots from Lonnell and co-workers 2012 (refs: lonnell2012); the first point holds the pots at 1 and 5 m."""

import math

from _p1_12 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.75
POTS = [(3, 40, 48), (10, 20, 31), (30, 6, 43), (50, 1, 75), (80, 3, 114), (150, 2, 193), (300, 7, 422), (600, 13, 890)]


@figure("p1-12-spore-distance", size=(W, H), aspect="equal",
        alt="A graph with distance from the source in metres on a scale of powers of ten from 1 to 1,000, and the share of pots with the moss from 0 to 1. Points: "
            "0.83 at about 3 metres, 0.65 at 10, 0.14 at 30, 0.01 at 50, 0.03 at 80, 0.01 at 150, 0.02 at 300 and 0.01 at 600. A thin line joins the points. They fall steeply to 50 "
            "metres and then lie flat near zero.")
def distance(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 3), (0, 1), box=(0.52, 0.52, W - 0.30, H - 0.38))
    minor = [math.log10(k * 10**d) for d in range(3) for k in range(2, 10)]
    for t in minor:
        c.segment(f(t, 0), (f(t, 0)[0], f(t, 0)[1] + 0.035), color="ink", width=0.5)
    f.axes("", "", xticks=(0, 1, 2, 3), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xticklabels=("1", "10", "100", "1{,}000"),
           yticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1"), grid=False, over=(0.12, 0.10))
    pts = [f(math.log10(d), a / n) for d, a, n in POTS]
    c.path(pts, color="muted", width=0.7)
    for p in pts:
        c.point(p, r=2.8)
    say(c, f(1.5, 0)[0], 0.17, "distance from the source in metres")
    say(c, 0.02, H - 0.10, "share of pots with the moss", pos="right")
