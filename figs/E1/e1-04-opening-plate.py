"""E1, Chapter 4, fig:e1-04-opening-plate. Twenty dishes with the counts of the twenty separate cultures of experiment
16 of Luria and Delbrueck (1943). Each dot is one colony; the places of the dots are drawn at random."""

import math
import random

from _e1_04 import CODE, EXP16, dish, num, sheet, w  # noqa: F401
from bhb.figlib import figure

R = 0.6


def places(n, rng):
    """n places in a disc of radius 1, no two closer than the largest gap that still fits."""
    gap = min(0.5, 1.25 / math.sqrt(max(n, 1)))
    out = []
    while len(out) < n:
        for _ in range(4000):
            a, d = rng.uniform(0, 2 * math.pi), math.sqrt(rng.random())
            p = (d * math.cos(a), d * math.sin(a))
            if all(math.dist(p, q) >= gap for q in out):
                out.append(p)
                break
        else:
            gap *= 0.95
    return out


@figure("e1-04-opening-plate", size=(w(1), 3.5 / 13.4 * 5.29), aspect="equal",
        alt="Twenty round dishes in two rows of ten. Each dish holds as many dots as the number written under it. The"
            " first row reads 1, 0, 3, 0, 0, 5, 0, 5, 0, 6. The second row reads 107, 0, 0, 0, 1, 0, 0, 64, 0, 35."
            " Eleven dishes are empty. The three dishes with 107, 64 and 35 dots are drawn in the accent colour and"
            " are crowded, while no other dish has more than six dots.")
def opening_plate(c):
    sheet(c, 13.4, 3.5)
    rng = random.Random(1943)
    for i, n in enumerate(EXP16):
        x = 0.67 + 1.34 * (i % 10)
        y = 2.8 if i < 10 else 1.05
        dish(c, x, y, R)
        big = n > 30
        for px, py in places(n, rng):
            c.point((x + 0.84 * R * px, y + 0.84 * R * py), color="accent" if big else "ink", r=0.75)
        num(c, x, y - 0.83, n, color="accent" if big else "ink")
