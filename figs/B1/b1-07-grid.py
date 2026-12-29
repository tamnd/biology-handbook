"""B1, Chapter 7, fig:b1-07-grid (section 1). The counting chamber from the side, and one square of the grid with 20 counted yeast cells."""

import numpy as np

from _b1_07 import WATER, head, lead, say, w
from bhb.figlib import figure

W, H = w(1), 2.72
SIDE = 2.0          # the square of 0.2 mm is drawn 2.0 inches wide, so 0.005 mm is 0.05 inches
R = 0.025
INSIDE = [(0.22, 1.78), (0.61, 1.62), (1.13, 1.83), (1.71, 1.72), (0.33, 1.36), (0.86, 1.32), (1.38, 1.44), (1.84, 1.23), (0.12, 0.91),
          (0.68, 0.84), (1.21, 0.96), (1.58, 0.77), (0.41, 0.58), (0.93, 0.44), (1.41, 0.34), (1.79, 0.57), (0.17, 0.21)]
BOTTOM = [(0.72, 0.0), (1.66, 0.0)]
RIGHT = [(2.0, 0.93)]
OUT = [(1.31, 2.0), (0.0, 0.66)]


@figure("b1-07-grid", size=(W, H), aspect="equal",
        alt="Two panels. Panel a, a cut through the counting chamber from the side: a thick glass with two ledges, a cover glass that lies on them, and a "
            "thin layer of water between floor and cover, marked 0.1 millimetres. Dots for cells float in the water. Panel b, one square of the grid from "
            "above, marked 0.2 millimetres wide and divided into 16 small squares. Twenty filled yeast cells are counted: 17 inside, 2 on the bottom line "
            "and 1 on the right line. Two open cells on the top line and the left line are not counted.")
def grid(c):
    c.view(0, W, 0, H)
    # (a) the chamber from the side
    head(c, 0.02, H - 0.12, "(a)", pos="right")
    x0, x1, base, floor, ledge = 0.12, 2.62, 0.72, 1.28, 1.60
    c.polygon([(x0, base), (x1, base), (x1, floor - 0.14), (x1 - 0.30, floor - 0.14), (x1 - 0.30, ledge), (x1 - 0.62, ledge), (x1 - 0.62, floor - 0.14), (x1 - 0.76, floor - 0.14),
               (x1 - 0.76, floor), (x0 + 0.76, floor), (x0 + 0.76, floor - 0.14), (x0 + 0.62, floor - 0.14), (x0 + 0.62, ledge), (x0 + 0.30, ledge), (x0 + 0.30, floor - 0.14), (x0, floor - 0.14)],
              fill="white", color="ink", width=1.0)
    c.polygon([(x0 + 0.76, floor), (x1 - 0.76, floor), (x1 - 0.76, ledge), (x0 + 0.76, ledge)], fill=WATER, color=None)
    c.polygon([(x0 + 0.22, ledge), (x1 - 0.22, ledge), (x1 - 0.22, ledge + 0.12), (x0 + 0.22, ledge + 0.12)], fill="white", color="ink", width=1.0)
    for px, py in ((0.98, 1.36), (1.12, 1.50), (1.30, 1.40), (1.43, 1.53), (1.58, 1.35), (1.74, 1.46)):
        c.circle((px, py), 0.028, fill="accent", color="ink", width=0.5)
    say(c, 1.37, 2.22, "cover glass")
    lead(c, (1.37, 2.10), (1.37, ledge + 0.13))
    say(c, 1.37, 1.00, "floor with the grid")
    c.segment((1.93, floor), (1.93, ledge), color="ink", width=1.0)
    for yy in (floor, ledge):
        c.segment((1.88, yy), (1.98, yy), color="ink", width=1.0)
    lead(c, (1.95, 1.43), (2.12, 0.60))
    say(c, 2.12, 0.46, "0.1 mm")
    say(c, 0.46, 0.46, "water")
    lead(c, (0.52, 0.60), (0.93, 1.33))
    # (b) one square from above
    ox, oy = 3.02, 0.36
    head(c, 2.76, H - 0.12, "(b)", pos="right")
    for k in range(5):
        u = SIDE * k / 4
        edge = k in (0, 4)
        c.segment((ox + u, oy), (ox + u, oy + SIDE), color="ink" if edge else "muted", width=1.3 if edge else 0.6)
        c.segment((ox, oy + u), (ox + SIDE, oy + u), color="ink" if edge else "muted", width=1.3 if edge else 0.6)
    for p in INSIDE + BOTTOM + RIGHT:
        c.circle((ox + p[0], oy + p[1]), R, fill="accent", color="ink", width=0.5)
    for p in OUT:
        c.circle((ox + p[0], oy + p[1]), R, fill="white", color="ink", width=0.8)
    c.segment((ox, 0.23), (ox + SIDE, 0.23), color="ink", width=1.0)
    for u in (0, SIDE):
        c.segment((ox + u, 0.18), (ox + u, 0.28), color="ink", width=1.0)
    say(c, ox + SIDE / 2, 0.10, "0.2 mm")


assert len(INSIDE) + len(BOTTOM) + len(RIGHT) == 20 and np.isclose(SIDE * 0.005 / 0.2, 2 * R)
