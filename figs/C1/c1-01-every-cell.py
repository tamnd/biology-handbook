"""C1, Chapter 1, fig:every-cell. Virchow's point in three steps: one cell, the same cell pinched, two cells. The new

wall, which was not there before, is in the accent colour. Not to scale.
"""

import math

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure

R = 1.0


def nucleus(c, cx, cy):
    c.circle((cx, cy), 0.32, color="muted", width=0.9)


@figure("c1-01-every-cell", size=(w(0.7), 1.7),
        alt="One cell becomes two in three steps. First one round cell with a nucleus. Then the same cell pinched in"
            " the middle, with the forming furrow in the accent colour. Then two cells, with the new wall between them"
            " in the accent colour. Arrows join the steps. Not to scale.")
def every_cell(c):
    # step 1: one cell
    c.circle((0, 0), R, color="ink", width=1.4)
    nucleus(c, 0, 0)
    # step 2: the same cell pinched in the middle, the furrow in the accent
    cx = 3.4
    waist = 0.45
    # a peanut: scale x by a waist function of y
    pts = []
    for deg in range(0, 361, 6):
        t = math.radians(deg)
        y = R * math.sin(t)
        squeeze = 1 - (1 - waist) * math.exp(-(y * y) / 0.14)
        pts.append((cx + R * math.cos(t) * squeeze, y))
    c.spline(pts, closed=True, color="ink", width=1.4)
    nucleus(c, cx - 0.42, 0)
    nucleus(c, cx + 0.42, 0)
    c.spline([(cx, 0.52), (cx + 0.14, 0), (cx, -0.52)], color="accent", width=1.8)
    c.spline([(cx, -0.52), (cx - 0.14, 0), (cx, 0.52)], color="accent", width=1.8)
    # step 3: two cells with the new wall between them, in the accent
    dx = 7.0
    c.circle((dx - 0.62, 0), R * 0.86, color="ink", width=1.4)
    c.circle((dx + 0.62, 0), R * 0.86, color="ink", width=1.4)
    nucleus(c, dx - 0.62, 0)
    nucleus(c, dx + 0.62, 0)
    c.segment((dx, 0.60), (dx, -0.60), color="accent", width=2.0)
    # arrows between the steps
    c.arrow((1.4, 0), (2.1, 0), color="muted")
    c.arrow((4.8, 0), (5.5, 0), color="muted")
    bio.not_to_scale(c, (dx, -1.35))
