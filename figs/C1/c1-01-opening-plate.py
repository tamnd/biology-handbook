"""C1, Chapter 1, fig:opening-plate. Cork as Hooke drew it in 1665 beside cork under a light microscope today.

Both pictures are our own drawings of cork cells, a honeycomb of empty boxes. Lengths in micrometres.
"""

import math

from _c1_01 import CODE, honeycomb, w  # noqa: F401
from bhb.figlib import bio, figure

R = 50 / math.sqrt(3)              # circumradius so one cork cell is 50 micrometres across
assert abs(math.sqrt(3) * R - 50) < 1e-9
COLS, ROWS = 5, 6
GAP = 150                          # the space in micrometres between the two pictures


@figure("c1-01-opening-plate", size=(w(1), 2.5),
        alt="Two pictures side by side, joined by a bracket marked 350 years. On the left, a drawing after Robert"
            " Hooke's engraving of cork from 1665: rows of empty boxes with heavy walls, like a honeycomb seen"
            " from the end. On the right, a drawing of cork under a light microscope today, at the same"
            " magnification: the same rows of empty boxes. A scale bar of 100 micrometres stands under the right"
            " picture.")
def opening_plate(c):
    dx = math.sqrt(3) * R
    dy = 1.5 * R
    right_x = COLS * dx + GAP
    honeycomb(c, 0, 0, COLS, ROWS, R, mark=(2, 3), thick=True)
    honeycomb(c, right_x, 0, COLS, ROWS, R, mark=(2, 3))
    top = (ROWS - 1) * dy + R + 18
    left_mid = (COLS - 1) * dx / 2
    right_mid = right_x + (COLS - 1) * dx / 2
    c.brace((left_mid, top), (right_mid, top), "350 years", math=False)
    bar_y = -R - 20
    bio.scale_bar(c, (right_x, bar_y), 100)
