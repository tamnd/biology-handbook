"""C1, Chapter 2, fig:lab-scale. How to turn pixels into micrometres: measure a printed scale, then the cell."""

import numpy as np

from bhb.figlib import WIDE, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, MEMBRANE, STORE  # noqa: F401

# 1,450 pixels span 1 mm, so one pixel is 1000 / 1450 micrometres. The onion cell is 450 pixels long.
PER_PIXEL = 1000.0 / 1450.0
CELL_PIXELS = 450


@figure("c1-02-lab-scale", size=(WIDE, 2.4), panels=2,
        alt="Two photographs drawn at the same zoom. Left: two lines of a printed scale, 1 millimetre apart, "
            "with the count of 1,450 pixels between them. Right: an onion cell with the count of 450 pixels from "
            "end to end.")
def lab_scale(a, b):
    assert round(PER_PIXEL, 2) == 0.69 and round(CELL_PIXELS * PER_PIXEL) == 310
    # left: the printed scale, two lines 1 mm = 1450 pixels apart (drawn at 14.5 units)
    gap = 14.5
    for x in (0, gap):
        a.path([(x, -5), (x, 5)], color="ink", width=1.4)
    a.arrow((0, 0), (gap, 0), color="muted", both=True)
    a.text((gap / 2, 1.2), "1,450 pixels", pos="above", size="footnotesize")
    a.text((gap / 2, -6.5), r"1 mm", pos="center", math=False, size="footnotesize")
    a.caption = "a printed scale"
    # right: the onion cell, 450 pixels long (drawn at 4.5 units)
    cell = 4.5
    b.rounded_rect(-cell / 2, -2.2, cell / 2, 2.2, 0.6, color="ink", width=1.0, fill=tint(MEMBRANE, 0.5))
    b.rounded_rect(-cell / 2 + 0.4, -1.7, cell / 2 - 0.4, 1.7, 0.4, color=MEMBRANE, width=0.5, fill=tint(STORE, 0.86))
    b.arrow((-cell / 2, 0), (cell / 2, 0), color="muted", both=True)
    b.text((0, 3.0), "450 pixels", pos="above", size="footnotesize")
    b.caption = "the onion cell"
    b.text((0, -4.4), r"1 pixel = 0.69 µm", pos="center", math=False, size="footnotesize")
    b.text((0, -5.8), r"450 pixels = 310 µm", pos="center", math=False, size="footnotesize")
