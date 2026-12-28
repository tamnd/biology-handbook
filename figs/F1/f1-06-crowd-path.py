"""F1, Chapter 6, fig:crowd-path. The same random walk in clear water and in the crowd. A large molecule is held up by
the crowd and stays near its start; a small molecule threads the gaps and reaches much further. Both walks have the
same number of steps. The slowing was measured by Elowitz and co-workers [elowitz1999].
"""

import math
import random

from _f1_06 import CODE, blob, pack, w  # noqa: F401
from bhb.figlib import figure


SIDE = 24.0                    # nanometres
STEPS, STEP = 90, 1.5          # the same for every walk
START = (12.0, 12.0)


def walk(radius, blocks, seed):
    """A random walk of STEPS steps for a molecule of this radius. A step into the wall or into one of the blocks
    (x, y, r) is refused and the molecule stays where it is."""
    rng = random.Random(seed)
    x, y = START
    pts = [(x, y)]
    for _ in range(STEPS):
        a = rng.uniform(0, 2 * math.pi)
        for part in range(1, 7):
            u, v = x + STEP * part / 6 * math.cos(a), y + STEP * part / 6 * math.sin(a)
            free = all((u - p) ** 2 + (v - q) ** 2 > (r + radius) ** 2 for p, q, r in blocks)
            if not free or not (radius < u < SIDE - radius and radius < v < SIDE - radius):
                break
        else:
            x, y = u, v
        pts.append((x, y))
    return pts


@figure("f1-06-crowd-path", size=(w(0.9), 2.7), panels=2, cols=2, aspect="equal",
        alt="Two panels at the same scale, each with a crooked random-walk path starting at a dot. The left"
            " panel, marked water, has an open path that wanders far from the start across clear space. The"
            " right panel, marked the inside of a cell, has the same number of steps but the path is boxed in by"
            " many grey protein shapes and stays close to the start. A second path on the right, in another"
            " colour, marked a small molecule, threads through the gaps and reaches much further than the large"
            " one.")
def crowd_path(*ps):
    for c in ps:
        c.rounded_rect(0, 0, SIDE, SIDE, 0.5, color="ink", width=1.2, fill="white")
    # left: a large molecule in clear water
    c = ps[0]
    c.path(walk(1.3, [], 527), color="ink", width=1.0)
    c.point(START, color="ink", r=2.4)
    c.text((0, SIDE + 1.0), "\\strut a large molecule", pos="right", size="footnotesize", gap=0)
    c.caption = "water"
    # right: a large molecule held up by the crowd, and a small one that threads the gaps
    c = ps[1]
    blocks = pack(SIDE, SIDE, 40, (1.5, 2.0), 0.25, 3, [(*START, 2.4)])
    for i, (x, y, r) in enumerate(blocks):
        blob(c, x, y, r, seed=i, color="muted", width=0.7)
    c.path(walk(0.2, blocks, 571), color="accent", width=0.8)
    c.path(walk(1.3, blocks, 431), color="ink", width=1.0)
    c.point(START, color="ink", r=2.4)
    c.text((0, SIDE + 1.0), "\\strut a large molecule", pos="right", size="footnotesize", gap=0)
    c.text((SIDE, SIDE + 1.0), "\\strut a small molecule", pos="left", size="footnotesize", color="accent", gap=0)
    c.caption = "the inside of a cell"
