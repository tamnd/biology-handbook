"""F2, Chapter 9, fig:gas-in-a-box. A gas as a crowd of molecules flying in a box, each on a straight path, with the
strikes on one wall adding up to the pressure."""

import math

from _f2_09 import CODE, molecule, spread, w
from bhb.figlib import figure

SIDE = 2.3
ANGLES = [20, 200, 100, 310, 250, 60, 150, 340, 215, 80, 285, 130, 10, 170, 235, 45, 300]


@figure("f2-09-gas-in-a-box", size=(w(0.8), 2.8),
        alt="A square box with about twenty small dots inside, each with a short arrow showing its direction of"
            " travel. The dots are spread far apart with empty space between them. A few dots are near the walls with"
            " arrows bouncing off. One wall is marked with many small outward-pointing arrows, showing the strikes of"
            " molecules that together make the pressure on that wall.")
def gas_in_a_box(c):
    c.rounded_rect(0, 0, SIDE, SIDE, 0.05, width=1.3)
    for p, deg in zip(spread((0.42, 0.42, SIDE - 0.42, SIDE - 0.42), 17, seed=8), ANGLES):
        a = math.radians(deg)
        c.arrow(p, (p[0] + 0.22 * math.cos(a), p[1] + 0.22 * math.sin(a)), color="muted", width=0.9)
        molecule(c, p, 0.04)
    # three molecules that bounce off a wall: the way in dotted, the way out with an arrow
    for start, wall, end in (((0.25, 1.5), (0.02, 1.3), (0.25, 1.1)), ((0.95, 2.05), (1.15, 2.28), (1.35, 2.05)),
                             ((2.03, 0.85), (2.28, 0.65), (2.03, 0.45))):
        c.segment(start, wall, color="accent", width=1.0, dash="dotted")
        c.arrow(wall, end, color="accent", width=1.0)
        molecule(c, start, 0.04)
    for k in range(6):
        y = SIDE * (k + 0.5) / 6
        c.arrow((SIDE + 0.03, y), (SIDE + 0.32, y), color="accent", width=1.1)
    c.text((SIDE + 0.4, SIDE / 2), "pressure", pos="right", color="accent")
    c.text((SIDE / 2, SIDE + 0.06), "a gas is mostly empty space", pos="above")
