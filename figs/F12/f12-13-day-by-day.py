"""F12, Chapter 13, fig:f12-13-day-by-day (section 1). A usual cold in a grown-up as a line, with four bars for the signs."""

import numpy as np

from _f12_13 import COURSE, GREY, SHADE, head, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.05
X0, X1 = 1.22, W - 0.10
TOP, LOW = 2.72, 1.72
BARS = [("sore throat", 1, 4), ("runny nose", 1, 6), ("blocked nose", 2, 8), ("cough", 3, 14)]


def day(d):
    """The middle of day d."""
    return X0 + (X1 - X0) * (d - 0.5) / 14


@figure("f12-13-day-by-day", size=(W, H), aspect="equal",
        alt="A line over the days 1 to 14 of a cold. It starts at well, falls quickly to its lowest point on day 3 and climbs back slowly, reaching well at about day 10. Below the "
            "line, four bars show when each sign is there: sore throat from day 1 to 4, runny nose from day 1 to 6, blocked nose from day 2 to 8, cough from day 3 to 14, fading "
            "at the end.")
def days(c):
    c.view(0, W, 0, H)
    pts = np.array([(day(d), TOP - (TOP - LOW) * v) for d, v in COURSE])
    curve = sh.spline(pts, 10)
    c.polygon(np.vstack([curve, [(day(10), TOP), (day(1), TOP)]]), fill=SHADE, color=None)
    c.segment((X0, TOP), (X1, TOP), color="muted", width=0.8)
    c.path(np.vstack([curve, [(X1, TOP)]]), color="accent", width=2.2)
    head(c, X0 - 0.10, 2.95, "how you feel", pos="left")
    say(c, X0 - 0.10, TOP, "well", pos="left")
    say(c, X0 - 0.10, LOW, "bad", pos="left")
    say(c, day(4) + 0.02, LOW - 0.02, "the worst day", pos="right")
    c.circle((day(3), LOW), 0.045, fill="accent", color="white", width=0.8)
    y = 1.36
    for name, a, b in BARS:
        x, u = day(a) - 0.11, day(b) + 0.11
        say(c, X0 - 0.10, y, name, pos="left")
        if name == "cough":
            # it fades from day 9 on
            m = day(8) + 0.11
            c.polygon([(x, y - 0.075), (m, y - 0.075), (u, y - 0.015), (u, y + 0.015), (m, y + 0.075), (x, y + 0.075)], fill=GREY, color=None)
        else:
            c.polygon([(x, y - 0.075), (u, y - 0.075), (u, y + 0.075), (x, y + 0.075)], fill=GREY, color=None)
        y -= 0.27
    c.segment((X0, 0.36), (X1, 0.36), color="ink", width=0.9)
    for d in range(1, 15):
        c.segment((day(d), 0.36), (day(d), 0.32), color="ink", width=0.8)
        say(c, day(d), 0.20, str(d))
    head(c, X0 - 0.10, 0.20, "day", pos="left")
