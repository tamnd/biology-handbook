"""F12, Chapter 16, fig:f12-16-small-large (section 4). Deaths of 100 people after a heart attack, with magnesium and without.

Teo and others 1991; Woods and others 1992; ISIS-4 1995 with the record NCT00000610; the MAGIC trial 2002.
"""

import math

from _f12_16 import SOFT, say, w
from bhb.figlib import figure

W, H = w(1), 2.86
ROWS = [("seven small trials", 1301, "1,301", 3.8, 8.2), ("one trial", 2316, "2,316", 7.8, 10.3), ("one trial", 58050, "58,050", 7.6, 7.2), ("one, at high risk", 6213, "6,213", 15.3, 15.2)]
X0, K = 2.38, 0.158     # the place of 0 deaths, and the inches for one death of 100
SIDE = 0.50 / math.sqrt(58050)


@figure("f12-16-small-large", size=(W, H), aspect="equal",
        alt="A chart with four rows. Each has an open circle for deaths of 100 people with magnesium and a filled one for deaths without. Seven small trials, 1,301 people: 3.8 with, 8.2 without. One "
            "trial of 2,316 people: 7.8 with, 10.3 without. One of 58,050 people: 7.6 with, 7.2 without. One of 6,213 people at high risk: 15.3 with, 15.2 without. Beside each row a square shows the "
            "number of people by its area.")
def chart(c):
    c.view(0, W, 0, H)
    y0, step = 2.18, 0.53
    low = y0 - 3 * step - 0.28
    for d in (0, 5, 10, 15):
        x = X0 + K * d
        c.segment((x, low), (x, y0 + 0.24), color="light", width=0.6)
        say(c, x, low - 0.10, str(d))
    c.segment((X0, low), (X0 + K * 16.4, low), color="ink", width=0.8)
    say(c, X0 + K * 8.2, low - 0.29, "deaths of 100 people")
    for k, (name, n, people, a, b) in enumerate(ROWS):
        y = y0 - step * k
        say(c, 0.02, y + 0.09, name, pos="right")
        say(c, 0.02, y - 0.09, people + " people", pos="right")
        s = SIDE * math.sqrt(n) / 2
        c.polygon([(1.86 - s, y - s), (1.86 + s, y - s), (1.86 + s, y + s), (1.86 - s, y + s)], fill=SOFT, color="ink", width=0.7)
        xa, xb = X0 + K * a, X0 + K * b
        c.segment((xa, y), (xb, y), color="ink", width=1.0)
        c.circle((xb, y), 0.055, fill="ink", color="ink", width=0.9)
        c.circle((xa, y), 0.055, fill="white", color="accent", width=1.6)
        lo, hi = min(xa, xb), max(xa, xb)
        say(c, lo - 0.045, y, f"{min(a, b)}", pos="left", color="accent" if a < b else "ink")
        say(c, hi + 0.045, y, f"{max(a, b)}", pos="right", color="accent" if a > b else "ink")
    y = H - 0.14
    c.circle((X0 + 0.02, y), 0.055, fill="white", color="accent", width=1.6)
    say(c, X0 + 0.11, y, "with magnesium", pos="right", color="accent")
    c.circle((X0 + 1.56, y), 0.055, fill="ink", color="ink", width=0.9)
    say(c, X0 + 1.65, y, "without", pos="right")
