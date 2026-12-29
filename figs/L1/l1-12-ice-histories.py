"""L1, Chapter 12, fig:l1-12-ice-histories. (a) One walk from the ice to the sea. (b) Three histories from tree rings
[@fastie1995]. Our own drawing, not to scale."""

import numpy as np

from _l1_12 import CODE, ICE, SEA, STONE, broadleaf, bush, cushion, ground, pebbles, rect, say, spruce, w  # noqa: F401
from bhb.figlib import figure

W = w(1)
HA, HB = 1.18, 1.38


def gravel(c, x0, x1, y, key):
    pebbles(c, x0, x1, y - 0.045, y + 0.015, max(4, int((x1 - x0) * 16)), key)


def thicket(c, x, y, s, n=2):
    for k in range(n):
        bush(c, x + 0.36 * s * (k - (n - 1) / 2) * 1.5, y, 0.26 * s, 0.52 * s, key=f"{x:.2f}{k}")


def wood(c, x, y, s, n=3):
    for k in range(n):
        spruce(c, x + 0.27 * s * (k - (n - 1) / 2), y, s * (0.92 + 0.12 * (k % 2)), half=0.155 * s)


@figure("l1-12-ice-histories", size=(W, 3.6), panels=2, cols=1, aspect="equal",
        alt="Two panels, one above the other. Panel a, one walk from the ice on the left to the sea on the right: bare gravel, low green mats, rounded alder bushes and tall pointed spruces."
            " Panel b, three rows of small pictures along an arrow of time. Free before 1840: gravel, then spruces. Free from 1840 on: gravel, then alder bushes, then spruces. Free from 1900"
            " on: gravel, then cottonwood trees with round crowns.")
def ice_histories(a, b):
    a.view(0, W, 0, HA)
    a.caption = "one walk"
    y = 0.34
    rect(a, 4.80, 0.22, W, y - 0.05, fill=SEA, color=None)
    ground(a, 0, 4.92, y, "white", deep=0.0, key="walk")
    a.polygon([(0, y - 0.02), (0.62, y - 0.02), (0.55, 0.62), (0.40, 0.84), (0.18, 0.95), (0, 0.98)], fill=ICE, color="ink", width=1.0)
    for q in ((0.12, 0.90, 0.10, 0.62), (0.32, 0.82, 0.28, 0.50), (0.48, 0.62, 0.42, 0.40)):
        a.segment(q[:2], q[2:], color="water", width=0.9)
    gravel(a, 0.72, 1.45, y, "a")
    for k, x in enumerate((1.72, 1.98, 2.24)):
        cushion(a, x, y - 0.01, 0.13, 0.075, key=k)
    thicket(a, 3.02, y - 0.02, 0.88, n=3)
    wood(a, 4.30, y - 0.02, 0.76, n=5)
    for x, name in ((0.30, "ice"), (1.08, "gravel"), (1.98, "low mats"), (3.02, "alder"), (4.22, "spruce"), (5.08, "sea")):
        say(a, x, 0.10, name)

    b.view(0, W, 0, HB)
    b.caption = "three histories"
    left = 1.24
    say(b, 0.02, 1.27, "free of ice", pos="right", color="mutedtext")
    for r, (name, steps) in enumerate((("before 1840", (("g", 1.64), ("s", 3.27))),
                                      ("from 1840 on", (("g", 1.64), ("a", 2.66), ("s", 3.72))),
                                      ("from 1900 on", (("g", 1.64), ("c", 3.72))))):
        y = 1.00 - 0.40 * r
        say(b, 0.02, y + 0.08, name, pos="right")
        ground(b, left, 4.34, y, "white", deep=0.0, key=f"row{r}")
        for what, x in steps:
            if what == "g":
                gravel(b, x - 0.36, x + 0.24, y, f"b{r}")
            elif what == "a":
                thicket(b, x, y - 0.01, 0.56, n=3)
            elif what == "s":
                wood(b, x, y - 0.01, 0.35, n=6 if r else 15)
            else:
                for k in range(4):
                    broadleaf(b, x + 0.27 * (k - 1.5), y - 0.01, 0.34, half=0.115, key=k)
        say(b, 4.42, y + 0.12, "spruce" if r < 2 else "cottonwood", pos="right")
    b.path([(left, 0.08), (4.34, 0.08)], color="ink", width=1.2, arrow="->")
    say(b, 4.42, 0.08, "time", pos="right")
