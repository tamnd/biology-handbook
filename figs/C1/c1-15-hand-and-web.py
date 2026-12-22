"""C1, Chapter 15, fig:hand-and-web. The same tissue, two fates. In a human hand the cells between the finger rays die
and the fingers come free. In a duck's foot the cells between the toes live and the web stays. Our own schematic, not
to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_15 import CODE, CYTO, DEATH, KEY, finger_plate  # noqa: F401
from bhb.figlib import bio


def web_fill(c, tips_x, tip_y, color):
    """Fill the tissue between the finger rays, from the base up to part way, to show a kept web."""
    base_y = 0.3
    rise = tip_y * 0.62
    for i in range(len(tips_x) - 1):
        x0, x1 = tips_x[i], tips_x[i + 1]
        pts = [(x0, base_y), (x1, base_y), ((x0 + x1) / 2 + 0.0, rise), ]
        c.polygon(np.array(pts), fill=tint(color, 0.55), color=color, width=0.8)


@figure("c1-15-hand-and-web", size=(4.5, 2.5), panels=2,
        alt="Two hands side by side. On the left, a human hand plate: the tissue between the fingers is marked as "
            "dying cells, and the gaps open to give free fingers. On the right, a duck's foot: the same tissue "
            "between the toes is marked as living, and the web stays in place.")
def hand_and_web(a, b):
    finger_plate(a, (0, 0), scale=0.95, free=1.0)
    a.arrow((2.6, 2.4), (0.5, 1.4), color=KEY, width=1.0)
    a.text((2.7, 2.5), "cells died,", pos="right", color=KEY)
    a.text((2.7, 2.0), "fingers free", pos="right", color=KEY)
    a.caption = "human hand"
    tips_x, tip_y = finger_plate(b, (0, 0), scale=0.95, free=0.5)
    web_fill(b, tips_x, tip_y, CYTO)
    b.text((0, -0.5), "web kept,", pos="below")
    b.text((0, -0.95), "cells live", pos="below")
    b.caption = "duck's foot"
    bio.not_to_scale(a, (0, -1.9))
    bio.not_to_scale(b, (0, -1.9))
