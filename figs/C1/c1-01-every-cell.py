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
    # step 2: the same cell, longer and pinched in the middle, with the first of the new wall in the furrow
    cx, waist = 3.5, 0.5
    pts = []
    for deg in range(0, 360, 6):
        t = math.radians(deg)
        x = 1.2 * math.cos(t)
        pts.append((cx + x, 0.95 * math.sin(t) * (1 - waist * math.exp(-(x * x) / 0.12))))
    c.spline(pts, closed=True, color="ink", width=1.4)
    nucleus(c, cx - 0.62, 0)
    nucleus(c, cx + 0.62, 0)
    for s in (-1, 1):
        c.segment((cx, s * 0.47), (cx, s * 0.24), color="accent", width=2.0)
    # step 3: two cells with the new wall between them, in the accent
    dx, r, off = 7.3, R * 0.86, 0.68
    half = math.degrees(math.acos(off / r))
    c.arc((dx - off, 0), r, half, 360 - half, color="ink", width=1.4)
    c.arc((dx + off, 0), r, half - 180, 180 - half, color="ink", width=1.4)
    nucleus(c, dx - off, 0)
    nucleus(c, dx + off, 0)
    wall = math.sqrt(r * r - off * off)
    c.segment((dx, wall), (dx, -wall), color="accent", width=2.0)
    # arrows between the steps
    c.arrow((1.25, 0), (2.05, 0), color="muted")
    c.arrow((4.95, 0), (5.6, 0), color="muted")
    bio.not_to_scale(c, (cx, -1.2))
