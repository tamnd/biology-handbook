"""F2, Chapter 9, fig:gas-in-a-box. A gas as a crowd of molecules flying in a box, each on a straight path, with the
strikes on one wall adding up to the pressure."""

import math

from _f2_09 import CODE, scatter, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-09-gas-in-a-box", size=(w(0.8), 2.7), aspect="auto",
        alt="A square box with about twenty small dots inside, each with a short arrow showing its direction of"
            " travel. The dots are far apart with empty space between them. A few are near the walls, bouncing off."
            " The right wall is marked with many small outward arrows, the strikes of molecules that make the"
            " pressure on that wall.")
def gas_in_a_box(c):
    x0, y0, x1, y1 = 0.0, 0.0, 4.0, 4.0
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink", width=1.1)
    dots = scatter((x0 + 0.4, y0 + 0.4, x1 - 0.4, y1 - 0.4), 20, seed=11)
    for i, (x, y) in enumerate(dots):
        a = (i * 57) % 360
        dx, dy = 0.35 * math.cos(math.radians(a)), 0.35 * math.sin(math.radians(a))
        c.point((x, y), color="muted", r=1.8)
        c.segment((x, y), (x + dx, y + dy), color="muted", width=0.6, arrow="->")
    # strikes on the right wall
    for yy in (0.6, 1.3, 2.0, 2.7, 3.4):
        c.segment((x1, yy), (x1 + 0.35, yy), color="accent", width=0.8, arrow="->")
    c.text((x1 + 0.45, 2.0), "pressure", pos="right", size="footnotesize", color="accent")
    c.text((2.0, y1 + 0.2), "a gas is mostly empty space", pos="above", size="footnotesize", color="mutedtext")
