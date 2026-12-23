"""F2, Chapter 3, fig:salt-dissolves. Water pulls single ions off the lattice and wraps each one, turned by charge."""

import math

from _f2_03 import CODE, ion_ball, water_glyph, w  # noqa: F401
from bhb.figlib import figure

A = 0.52


def wrap(c, centre, r_ion, face_in):
    """Four water molecules around an ion. face_in turns their hydrogen ends towards the ion (for a negative ion)."""
    cx, cy = centre
    for a in (45, 135, 225, 315):
        d = r_ion + 0.26
        x = cx + d * math.cos(math.radians(a))
        y = cy + d * math.sin(math.radians(a))
        facing = a if face_in else a + 180
        water_glyph(c, (x, y), facing=facing, s=0.13)


@figure("f2-03-salt-dissolves", size=(w(0.85), 2.6), aspect="auto",
        alt="On the left, a corner of the salt lattice at the edge of a block. On the right, free ions drifting in"
            " water: each positive sodium ion has several small water molecules turned so their negative side faces"
            " it, and each negative chlorine ion has water molecules turned so their positive side faces it. Arrows"
            " show single ions leaving the block and moving into the water.")
def salt_dissolves(c):
    # the corner of the lattice, lower left
    for i in range(3):
        for j in range(3):
            plus = (i + j) % 2 == 0
            p = (i * A - 1.0, j * A - 0.5)
            ion_ball(c, p, 0.13 if plus else 0.18, "+" if plus else r"-", color="ink")
    c.text((0.05, -0.9), "the lattice", pos="center", size="footnotesize", color="mutedtext")
    # an ion leaving
    c.arrow((0.6, 0.3), (1.7, 0.6), color="accent", width=0.8)
    c.arrow((0.6, -0.1), (1.9, -0.6), color="accent", width=0.8)
    # free, water-wrapped ions on the right
    na = (2.7, 0.55)
    cl = (3.2, -0.55)
    wrap(c, na, 0.13, face_in=False)
    ion_ball(c, na, 0.13, "+", color="ink")
    wrap(c, cl, 0.18, face_in=True)
    ion_ball(c, cl, 0.18, r"-", color="ink")
    c.text((3.0, -1.25), "loose ions, each wrapped in water", pos="center", size="footnotesize", color="mutedtext")
