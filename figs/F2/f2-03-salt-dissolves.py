"""F2, Chapter 3, fig:salt-dissolves. Water pulls single ions off the lattice and wraps each one, turned by charge."""

import math

from _f2_03 import ion_ball, water_glyph, w
from bhb.figlib import figure

A = 0.35                                # inches between neighbours in the lattice
RP, RM = 0.13, 0.2


def wrap(c, centre, r_ion, n, plus):
    """n water molecules round an ion: the oxygen ends towards a positive ion, the hydrogen ends towards a negative."""
    for i in range(n):
        a = 90 + 360 * i / n
        d = r_ion + (0.12 if plus else 0.2)
        p = (centre[0] + d * math.cos(math.radians(a)), centre[1] + d * math.sin(math.radians(a)))
        water_glyph(c, p, facing=a if plus else a + 180, s=0.13)
    ion_ball(c, centre, r_ion, "+" if plus else "-")


@figure("f2-03-salt-dissolves", size=(w(0.85), 2.3),
        alt="On the left, a corner of the salt lattice at the edge of a block. On the right, free ions drifting in"
            " water: each positive sodium ion has several small water molecules turned so their negative side faces"
            " it, and each negative chlorine ion has water molecules turned so their positive side faces it. Arrows"
            " show single ions leaving the block and moving into the water.")
def salt_dissolves(c):
    for i in range(4):                  # the edge of the block: two ions of its corner have left
        for j in range(4):
            if i == 3 and j in (0, 3):
                continue
            plus = (i + j) % 2 == 0
            ion_ball(c, (i * A, j * A), RP if plus else RM, "+" if plus else "-")
    c.text((1.5 * A, -0.3), "the lattice", pos="below")
    c.arrow((1.2, 3.2 * A), (1.95, 1.3), color="accent", width=0.9)
    c.arrow((1.2, -0.02), (2.6, 0.13), color="accent", width=0.9)
    wrap(c, (2.45, 1.15), RP, 6, plus=True)
    wrap(c, (3.2, 0.25), RM, 6, plus=False)
    c.text((2.85, -0.3), "loose ions, each wrapped in water", pos="below")
