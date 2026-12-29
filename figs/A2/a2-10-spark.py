"""A2, Chapter 10, fig:a2-10-spark (section 4). The way of the spark through the heart in four steps."""

import numpy as np

from _a2_10 import PLAIN, ROOMS, closed, line, say, w
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:a2-10-the-spark
W, H = w(1), 2.05
REST = tint("muted", 0.84)
LIT = tint("series2", 0.45)
SPARK = "series2"

NODE1, NODE2 = (-0.40, 1.385), (-0.015, 0.985)
CABLE = [(-0.015, 0.985), (0.03, 0.80), (0.07, 0.52), (0.15, 0.22)]


@figure("a2-10-spark", size=(W, H), panels=PANELS, cols=4, aspect="equal",
        alt="Four outlines of the heart in a row, each with the part that the spark has reached in colour. 1: the node at the top of the right atrium and the atria, 0.05 "
            "seconds. 2: the wave waits at the second node between atria and ventricles, 0.1 seconds. 3: a line runs down the septum to the tip, 0.025 seconds. 4: both "
            "walls of the ventricles are coloured from the tip up to the top, 0.075 seconds.")
def spark(*axs):
    for k, c in enumerate(axs):
        c.view(-0.64, 0.64, -0.30, 1.62)
        o = closed(PLAIN)
        c.polygon(o, fill=REST, color=None)
        if k == 0:
            c.polygon(o[o[:, 1] >= 0.985], fill=LIT, color=None)
        if k == 3:
            c.polygon(o[o[:, 1] <= 0.955], fill=LIT, color=None)
        for r in ROOMS:
            c.polygon(closed(r), fill="white", color="ink", width=0.7)
        c.segment((-0.545, 0.97), (0.525, 0.97), color="ink", width=2.2)
        c.path(np.vstack([o, o[:1]]), color="ink", width=1.0)
        if k >= 2:
            line(c, *CABLE, color=SPARK, width=2.4)
        c.circle(NODE1, 0.05, fill=SPARK if k == 0 else "white", color="ink", width=0.8)
        c.circle(NODE2, 0.05, fill=SPARK if k >= 1 else "white", color="ink", width=0.8)
        say(c, 0, -0.18, ("0.05 seconds", "0.1 seconds", "0.025 seconds", "0.075 seconds")[k])
        c.caption = ("the atria", "a pause", "down the septum", "up the walls")[k]
