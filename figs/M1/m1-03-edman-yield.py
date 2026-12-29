"""M1, Chapter 3, fig:m1-03-edman-yield. The share of chains in step after n cycles."""

import math

import numpy as np
from _m1_03 import CODE, inch  # noqa: F401
from bhb.figlib import figure


@figure(
    "m1-03-edman-yield",
    size=(5.29, 3.0),
    alt=(
        "A chart with the number of cycles from 0 to 120 on the horizontal axis and the share of chains in "
        "step from 0 to 1 on the vertical axis. Three curves fall from 1. The one for a yield of 0.97 is "
        "lowest, the one for 0.98 is in the middle and the one for 0.99 is highest. A dashed horizontal line "
        "stands at 0.3. The three curves cross it at about 40, 60 and 120 cycles."
    ))
def edman_yield(c):
    inch(c)
    wide, high = 4.1, 2.3

    def at(n, s):
        return wide * n / 120, high * s

    c.arrow((0, 0), (wide + 0.2, 0), width=0.7)
    c.arrow((0, 0), (0, high + 0.2), width=0.7)
    for n in range(0, 121, 20):
        c.tick(at(n, 0), (0, 1))
        c.label(at(n, 0), f"{n}", pos="below", gap=3, size="footnotesize", tick=True)
    for s in (0, 0.2, 0.4, 0.6, 0.8, 1):
        c.tick(at(0, s), (1, 0))
        c.label(at(0, s), f"{s:g}", pos="left", gap=3, size="footnotesize", tick=True)
    c.segment(at(0, 0.3), at(122, 0.3), color="muted", width=1.0, dash="dashed")
    for k, y in enumerate((0.99, 0.98, 0.97)):
        n = np.linspace(0, 120, 121)
        c.curve([at(u, y**u) for u in n], color=f"series{k + 1}", width=1.4, dash=("solid", "dashed", "dash dot")[k])
        cross = math.log(0.3) / math.log(y)
        c.point(at(cross, 0.3), color=f"series{k + 1}", r=2.4)
        spot = {0.99: (62, 0.61), 0.98: (71, 0.36), 0.97: (76, 0.17)}[y]
        c.label(at(*spot), f"{y}", pos="center" if y != 0.99 else "above right", color=f"series{k + 1}")
    c.text((0.06, high + 0.12), "share of chains in step", pos="right")
    c.text((wide / 2, -0.22), "cycles", pos="below")
