"""C1, Chapter 2, fig:two-ways-to-build. Two ways to make a body eight times as large. Not to scale."""

import numpy as np

from _c1_kit import inches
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


@figure("c1-02-two-ways-to-build", size=(4.0, 2.55),
        alt="A small block of 8 cells stands on the left. Two arrows lead to two large blocks of the same "
            "size. The upper block has 8 large cells. The lower block has 64 cells of the first size, and a "
            "tick mark stands beside it.")
def two_ways_to_build(c):
    inches(c, 4.0, 2.55)
    e = 0.4
    cube(c, (0.25, 0.95), e, 2)
    c.text((0.53, 0.93), "8 cells", pos="below")
    cube(c, (1.75, 1.3), 2 * e, 2)             # twice the edge, 8 big cells
    cube(c, (1.75, 0.04), 2 * e, 4)            # 64 cells of the first size
    c.arrow((1.0, 1.35), (1.62, 1.65), color="muted", width=1.0)
    c.arrow((1.0, 1.0), (1.62, 0.7), color="muted", width=1.0)
    c.text((2.98, 1.82), "8 cells", pos="right")
    c.text((2.98, 0.56), "64 cells", pos="right")
    c.path([(3.62, 0.55), (3.68, 0.48), (3.82, 0.7)], color="accent", width=1.6)      # the way of mammals
    bio.not_to_scale(c, (0.53, 0.28))
