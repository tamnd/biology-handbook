"""C1, Chapter 13, fig:opening-division. The opening plate of index.md. One round animal cell filmed through a
division, in eight frames left to right, with a clock reading above each. A drawing of our own, schematic, not to
scale. We cannot embed a film, so this is a drawn schematic of a time-lapse of a dividing animal cell."""

import math

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure
from _c1_13 import nucleus, stage


CODE = "C1"

TIMES = (0, 10, 20, 30, 40, 50, 60, 80)
DX = 1.2        # the gap between two frames
R = 0.42        # the radius of the cell


@figure("c1-13-opening-division", size=(5.35, 2.75),
        alt="Eight drawings of one animal cell in two rows, as a film down a microscope would show it. In the"
            " first the cell is round with a clear nucleus. In the next the nucleus fades and a dark band of"
            " chromosomes lines up across the middle. Then the band splits into two groups that move to the ends."
            " In the last frames the cell pinches in the middle and parts into two round cells, each with a new"
            " nucleus. A clock above each frame reads from 0 to 80 minutes.")
def opening_division(c):
    inches(c, 5.35, 2.75)
    names = ("inter", "pro", "prometa", "meta", "ana", "late", "telo", "two")
    for k, (minutes, name) in enumerate(zip(TIMES, names)):
        x, y = 0.55 + 1.31 * (k % 4), (1.85, 0.5)[k // 4]
        stage(c, (x, y), 0.48, name)
        q = (x - 0.2, y + 0.65)
        c.circle(q, 0.1, color="ink", width=0.8)
        a = math.radians(90 - minutes % 60 * 6)
        c.segment(q, (q[0] + 0.08 * math.cos(a), q[1] + 0.08 * math.sin(a)), color="ink", width=1.0)
        c.text((q[0] + 0.13, q[1]), f"{minutes} min", pos="right", gap=0)
