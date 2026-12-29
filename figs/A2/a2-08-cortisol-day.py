"""A2, Chapter 8, fig:a2-08-cortisol-day (section 5). Two measured points of a day of cortisol in 33 people and a line of ours between them."""

import numpy as np

from _a2_08 import FAINT, Plot, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
LOW, HIGH = 24 + 18 / 60, 32 + 32 / 60                      # 00:18 and 08:32, in hours from the midnight before the evening
SKETCH = [(18, 135), (20, 105), (22, 75), (LOW, 55), (26.5, 85), (28.5, 190), (30.5, 345), (HIGH, 428), (34.5, 350), (37, 260), (39.5, 190), (42, 135)]


@figure("a2-08-cortisol-day", size=(W, H), aspect="equal",
        alt="A plot of cortisol in nanomoles per litre, from 0 to 600, against the time of day from 18 in the evening to 18 the next day. A dot at 0.18 at night "
            "stands at 55 with an arrow down. A dot at 8.32 in the morning stands at 428 with a bar from 323 to 569. A dashed line falls through the evening, is "
            "lowest at midnight, climbs to the morning and falls again. A pale field marks the night from 23 to 7.")
def day(c):
    c.view(0, W, 0, H)
    f = Plot(c, (18, 42), (0, 600), (0.50, 0.50, W - 0.20, H - 0.45))
    c.polygon([f(23, 0), f(31, 0), f(31, 600), f(23, 600)], fill=FAINT, color=None)
    say(c, *f(27, 550), "night")
    f.axes((18, 21, 24, 27, 30, 33, 36, 39, 42), (0, 200, 400, 600), "time of day", "cortisol, nmol/L", xname=lambda v: f"{v % 24}")
    p = sh.spline([f(*q) for q in SKETCH], 14)
    c.path(p, color="muted", width=1.6, dash="dashed")
    c.segment(f(HIGH, 323), f(HIGH, 569), color="accent", width=1.6)
    for v in (323, 569):
        x, y = f(HIGH, v)
        c.segment((x - 0.05, y), (x + 0.05, y), color="accent", width=1.6)
    c.circle(f(HIGH, 428), 0.05, fill="accent", color=None, n=24)
    x, y = f(LOW, 55)
    c.arrow((x, y), (x, y - 0.14), color="accent", width=1.4)
    c.circle((x, y), 0.05, fill="accent", color=None, n=24)
    say(c, f(HIGH, 0)[0] + 0.12, f(0, 470)[1], "430 at 08:32", pos="right")
    say(c, x, y + 0.20, "below 55 at 00:18", pos="center")
    assert np.isclose(LOW, 24.3)
