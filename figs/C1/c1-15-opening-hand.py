"""C1, Chapter 15, fig:opening-hand. Three frames of a developing hand. Ordered death of the cells between the finger
rays frees the fingers. Our own schematic, drawn from the shape of the idea; it is not a photograph and not to scale."""

from bhb.figlib import FULL, figure

from _c1_15 import CODE, DEATH, KEY, finger_plate  # noqa: F401
from bhb.figlib import bio


@figure("c1-15-opening-hand", size=(FULL, 2.1), panels=3,
        alt="Three frames of a developing hand, left to right. In the first the hand is a flat paddle with no gaps, "
            "and a band of cells between the finger rays is marked in a dark colour. In the second the marked cells "
            "are gone and shallow notches open between the fingers. In the third the fingers stand free.")
def opening_hand(a, b, c):
    finger_plate(a, (0, 0), scale=1.0, free=0.0, mark_band=True, band_color=DEATH)
    a.text((0, -1.6), "webbed paddle", pos="below")
    a.arrow((2.6, 2.6), (0.5, 1.5), color=KEY, width=1.0)
    a.text((2.7, 2.7), "cells die here", pos="right", color=KEY)
    bio.not_to_scale(a, (0, -2.3))
    finger_plate(b, (0, 0), scale=1.0, free=0.45)
    b.text((0, -1.6), "the band is gone", pos="below")
    finger_plate(c, (0, 0), scale=1.0, free=1.0)
    c.text((0, -1.6), "free fingers", pos="below")
