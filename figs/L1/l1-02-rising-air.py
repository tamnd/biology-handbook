"""L1, Chapter 2, fig:l1-02-rising-air. One turn of the air between the equator and about 30 degrees north, in four steps.
A section from the ground to about 16 km; the height is drawn about 100 times too large."""

import numpy as np

from _l1_02 import AIR, CODE, LEAF, SAND, WATER, cloud, rect, sun, tree, tuft, w  # noqa: F401
from bhb.figlib import figure, tint

RED = "accent"


def ground(c, forest=True):
    c.view(0, 2.55, 0, 1.42)
    rect(c, 0.03, 0.28, 2.52, 1.40, fill=AIR, color=None)
    x = np.linspace(0.03, 2.52, 40)
    c.polygon([(0.03, 0.18)] + [(q, 0.28) for q in x] + [(2.52, 0.18)], fill=SAND, color=None)
    rect(c, 0.03, 0.18, 0.80, 0.28, fill=tint("water", 0.45), color=None)
    c.segment((0.03, 0.28), (2.52, 0.28), color="ink", width=0.9)
    for q, h in ((0.12, 0.17), (0.22, 0.20), (0.66, 0.19), (0.76, 0.16)):
        tree(c, q, 0.28, h, crown=0.05, width=0.4)
    c.label((0.12, 0.18), r"0^\circ", pos="below", gap=2, size="footnotesize")
    c.label((2.36, 0.18), r"30^\circ", pos="below", gap=2, size="footnotesize")


PANELS = 4


@figure("l1-02-rising-air", size=(w(1), 3.55), panels=4, cols=2, aspect="equal", share=True,
        alt="Four sections of the air from the equator, at the left, to 30 degrees, at the right. Panel 1: the"
            " sun warms wet ground at the equator, and warm air rises. Panel 2: a tall cloud forms, and rain falls"
            " on forest. Panel 3: dry air flows away high up. Panel 4: the dry air sinks at 30 degrees over a"
            " desert, and wind flows back along the ground.")
def rising(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        ground(p)
    sun(p1, 0.44, 1.22, r=0.08)
    for q in (0.32, 0.44, 0.56):
        p1.path([(q, 0.40), (q, 0.92)], color=RED, width=1.4, arrow="->")
    p1.text((0.70, 0.66), "warm air with vapour", pos="right", gap=0)
    p1.caption = "warm air rises"
    cloud(p2, 0.44, 0.88, s=0.27, rain=6, fall=0.30)
    p2.path([(0.92, 0.45), (0.92, 1.20)], color=RED, width=1.4, arrow="->")
    p2.text((1.02, 1.14), "colder", pos="right", gap=0)
    p2.text((1.02, 0.52), "warmer", pos="right", gap=0)
    p2.caption = "it cools, and rain falls"
    cloud(p3, 0.44, 0.80, s=0.27, rain=6, fall=0.24)
    p3.spline([(0.44, 1.10), (0.52, 1.23), (0.72, 1.30), (1.4, 1.31), (2.20, 1.31)], color=RED, width=1.6, arrow="->")
    p3.text((1.46, 1.26), "dry air", pos="below", gap=2)
    p3.caption = "dry air flows away"
    cloud(p4, 0.44, 0.80, s=0.27, rain=6, fall=0.24)
    p4.spline([(0.44, 1.10), (0.52, 1.23), (0.72, 1.30), (1.3, 1.31), (1.95, 1.30), (2.17, 1.23), (2.24, 1.04), (2.24, 0.80),
               (2.24, 0.52)], color=RED, width=1.6, arrow="->")
    p4.path([(2.05, 0.40), (0.98, 0.40)], color=RED, width=1.6, arrow="->")
    p4.text((2.14, 0.86), "air sinks", pos="left", gap=2)
    p4.text((1.52, 0.42), "wind", pos="above", gap=3)
    tuft(p4, 2.42, 0.28, s=0.10)
    p4.caption = "it sinks and returns"
