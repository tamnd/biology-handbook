"""L1, Chapter 15, fig:l1-15-opening-plate. A rice field in the evening with 48 grasshoppers, 6 frogs and one hawk. The
numbers are made up, and the animals are drawn too large for the field."""

import random

from _l1_15 import CODE, LEAF, WATER, bend, frog, hawk, hopper, sun, w  # noqa: F401
from bhb.figlib import figure, tint

HOPPERS, FROGS = 48, 6


@figure("l1-15-opening-plate", size=(w(1), 3.5), aspect="equal",
        alt="A drawing of a rice field in the evening, seen from the side. Along the bottom stands a band of green "
            "rice. Forty-eight small brown grasshoppers sit on the leaves. Below them, at the edge of the water, sit "
            "six green frogs. High above the field, in an open pale sky, flies one dark hawk.")
def opening_plate(c):
    c.view(0, 11, 0, 7.2)
    c.polygon([(0, 0.9), (11, 0.9), (11, 7.2), (0, 7.2)], fill=tint("rna", 0.93), color=None)
    c.polygon([(0, 0), (11, 0), (11, 0.95), (0, 0.95)], fill=WATER, color=None)
    r = random.Random(15)
    for k in range(150):
        x, h = 11 * (k + 0.5) / 150 + r.uniform(-0.05, 0.05), r.uniform(1.8, 2.9)
        d = r.choice((-1, 1)) * r.uniform(0.15, 0.55)
        c.spline(bend((x, 0.85), (x + 0.1 * d, 0.85 + 0.9 * h), (x + d, 0.85 + 0.92 * h), 6),
                 color=tint("plastid", r.choice((0.15, 0.35, 0.5))), width=1.3)
    c.path([(0, 0.95), (11, 0.95)], color=tint("water", 0.2), width=0.7)
    for k in range(HOPPERS):
        row, col = divmod(k, 12)
        hopper(c, 0.5 + 0.9 * col + 0.22 * (row % 2) + r.uniform(-0.08, 0.08), 1.62 + 0.52 * row + r.uniform(-0.06, 0.06),
               0.24, 1 if r.random() < 0.5 else -1, width=0.6)
    for k in range(FROGS):
        frog(c, 1.0 + 1.8 * k + (0.2, -0.15, 0.1, -0.1, 0.15, -0.1)[k], 0.42, 0.44, 1 if k % 2 else -1)
    hawk(c, 7.4, 5.9, 1.25, 14)
