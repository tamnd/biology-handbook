"""G2, Chapter 10, fig:g2-10-message-level (section 5). Two messages with one steady level, from the formula of prop:g2-10-steady-message."""

import math

import numpy as np

from _g2_10 import Plot, inch, say
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.1
LEVEL, SHUT = 10.0, 20.0


def copies(t, half):
    k = math.log(2) / half
    if t <= SHUT:
        return LEVEL * (1 - math.exp(-k * t))
    return copies(SHUT, half) * math.exp(-k * (t - SHUT))


@figure("g2-10-message-level", size=(W, H),
        alt="Two curves of message copies, from 0 to 10, against minutes, from 0 to 40. The genes open at 0 and close at 20. The curve with a half-life of 2 minutes reaches 10 "
            "within ten minutes and falls to almost nothing by 30. The curve with a half-life of 6 minutes rises slowly to 9, and falls slowly, with 1 copy left at 40.")
def message_level(c):
    inch(c, W, H)
    assert round(copies(20, 6), 1) == 9.0 and round(copies(40, 6), 1) == 0.9
    f = Plot(c, (0.50, 0.60, 5.02, 2.62), (0, 40), (0, 12))
    a, b = f(0, 0), f(SHUT, 12)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, fill=tint("wall", 0.80), color=None, layer=BACK)
    f.axes([0, 10, 20, 30, 40], [0, 2, 4, 6, 8, 10], "minutes", "copies of the message in a cell")
    t = np.concatenate([np.linspace(0, 20, 120), np.linspace(20.01, 40, 120)])
    for half, color, dash in ((2, "series1", "solid"), (6, "series2", "dashed")):
        c.path([f(u, copies(u, half)) for u in t], color=color, width=1.9, dash=dash)
    say(c, *f(10, 11.2), "genes open")
    say(c, *f(30, 11.2), "genes closed")
    say(c, *f(9.0, 4.2), "half-life 2 min", pos="right", gap=0, color="series1")
    c.arrow(f(8.7, 4.2), f(2.0, 4.6), color="series1", width=0.8)
    say(c, *f(26.6, 6.4), "half-life 6 min", pos="right", gap=0, color="series2")
