"""P1, Chapter 11, fig:p1-11-distance (section 6). How far seeds go, on a scale in steps of ten
(Poppinga and others 2019; Nave and others 2021 with the model of section 6; Kurek and others 2019; Kays and others 2011; the estimate of section 7 after Edmondson 1941)."""

import math

from _p1_11 import say, w
from bhb.figlib import figure

W, H = w(1), 2.80
#        label, low, value, high, measured
ROWS = [("witch hazel, bursts", None, 18, None, False),
        ("maple in the wind", None, 18, None, False),
        ("acorn with a jay", 3, 116, 456, True),
        ("seed in a toucan", None, 144, None, False),
        ("coconut at sea", None, 4.8e6, None, False)]
X0, X1 = 2.02, W - 0.22


@figure("p1-11-distance", size=(W, H), aspect="equal",
        alt="Five rows on a scale where each step is ten times the step before, from 1 metre to 10,000 kilometres. Witch hazel that bursts: 18 metres, calculated. Maple in the wind: 18 metres, calculated. "
            "Acorn with a jay: measured, a mean of 116 metres with a bar from 3 to 456 metres. Seed in a toucan: 144 metres, calculated. Coconut at sea: about 4,800 kilometres, calculated.")
def distance(c):
    c.view(0, W, 0, H)
    X = lambda m: X0 + math.log10(m) / 7 * (X1 - X0)
    for k, s in enumerate(("1 m", "", "100 m", "", "10 km", "", "1,000 km", "")):
        x = X(10**k)
        c.path([(x, 0.50), (x, 2.36)], color="light", width=0.6)
        c.path([(x, 0.50), (x, 0.45)], color="ink", width=0.8)
        if s:
            say(c, x, 0.34, s)
    c.path([(X0, 0.50), (X1, 0.50)], color="ink", width=0.9)
    for i, (name, lo, v, hi, true) in enumerate(ROWS):
        y = 2.20 - 0.36 * i
        say(c, X0 - 0.10, y, name, pos="left")
        if lo:
            c.path([(X(lo), y), (X(hi), y)], color="ink", width=1.4)
            for m in (lo, hi):
                c.path([(X(m), y - 0.06), (X(m), y + 0.06)], color="ink", width=1.4)
        c.point((X(v), y), color="accent", r=3.0, hollow=not true)
    c.point((1.62, 2.66), color="accent", r=3.0)
    say(c, 1.74, 2.66, "measured", pos="right")
    c.point((3.06, 2.66), color="accent", r=3.0, hollow=True)
    say(c, 3.18, 2.66, "calculated", pos="right")
