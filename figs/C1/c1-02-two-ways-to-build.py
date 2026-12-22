"""C1, Chapter 2, fig:two-ways-to-build. Two ways to make a body eight times as large. Not to scale."""

import numpy as np

from bhb.figlib import WIDE, figure
from bhb.figlib import bio

from _c1_02 import CODE  # noqa: F401

DEPTH = np.array([0.42, 0.42])     # the oblique depth of one unit of the edge


def cube(c, origin, edge, n):
    """A cube of the edge `edge`, drawn in an oblique view and cut into n by n by n small cubes."""
    o = np.asarray(origin, float)
    d = DEPTH * edge
    step = edge / n
    # the three visible faces
    for face, u, v in (((0, 0), (edge, 0), (0, edge)),        # front
                       ((0, edge), (edge, 0), d),             # top
                       ((edge, 0), d, (0, edge))):            # right
        p = o + np.asarray(face, float)
        a, b = np.asarray(u, float) / n, np.asarray(v, float) / n
        c.polygon([p, p + a * n, p + a * n + b * n, p + b * n], color="muted", width=0.5,
                  fill="white")
        for i in range(1, n):
            c.segment(p + a * i, p + a * i + b * n, color="light", width=0.4)
            c.segment(p + b * i, p + a * n + b * i, color="light", width=0.4)


@figure("c1-02-two-ways-to-build", size=(WIDE, 2.0),
        alt="A small block of 8 cells stands on the left. Two arrows lead to two large blocks of the same "
            "size. The upper block has 8 large cells. The lower block has 64 cells of the first size, and a "
            "tick mark stands beside it.")
def two_ways_to_build(c):
    cube(c, (0, 1.4), 1.0, 2)
    c.text((0.75, 1.3), "8 cells", pos="below")
    c.arrow((2.2, 2.4), (3.4, 3.1), color="muted", width=0.8)
    c.arrow((2.2, 1.6), (3.4, 0.7), color="muted", width=0.8)
    cube(c, (3.8, 3.0), 2.0, 2)             # twice the edge, 8 big cells
    c.text((5.0, 2.9), "8 cells", pos="below")
    cube(c, (3.8, 0.0), 2.0, 4)             # 64 cells of the first size
    c.text((5.0, -0.1), "64 cells", pos="below")
    tick = np.array([(6.9, 0.9), (7.15, 0.6), (7.7, 1.4)])
    c.path(tick, color="accent", width=1.6)      # the way that keeps the cells small
    bio.not_to_scale(c, (4.0, 3.9))
