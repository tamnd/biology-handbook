"""F1, Chapter 6, fig:crowd-path. The same random walk in clear water and in the crowd. A large molecule is held up by

the crowd and stays near its start; a small molecule threads the gaps and reaches much further. Both walks have the
same number of steps. The slowing was measured by Elowitz and co-workers [elowitz1999].
"""

import math

from _f1_06 import CODE, blob, crowd, w  # noqa: F401
from bhb.figlib import figure

R = 0.6


def walk(start, n, step, seed, blocked=None):
    """A random walk of n steps from start, turning by a pseudo-random angle each step; if blocked, a step that would
    cross a blocking disc is refused and the walker stays put, so the crowd hems it in."""
    x, y = start
    pts = [(x, y)]
    a = seed
    for k in range(n):
        a += 2.4 * math.sin(3.1 * k + seed) + 1.3
        nx = x + step * math.cos(a)
        ny = y + step * math.sin(a)
        nx = min(9.2, max(0.8, nx))
        ny = min(9.2, max(0.8, ny))
        if blocked is not None and any((nx - bx) ** 2 + (ny - by) ** 2 < br ** 2 for bx, by, br in blocked):
            pts.append((x, y))
            continue
        x, y = nx, ny
        pts.append((x, y))
    return pts


@figure("f1-06-crowd-path", size=(w(0.9), 2.8), panels=2, cols=2, aspect="equal",
        alt="Two panels at the same scale, each with a crooked random-walk path starting at a dot. The left panel,"
            " marked water, has an open path that wanders far from the start across clear space. The right panel,"
            " marked the inside of a cell, has the same number of steps but the path is boxed in by many grey protein"
            " shapes and stays close to the start. A second, finer path on the right, marked a small molecule,"
            " threads through the gaps and reaches much further than the large one.")
def crowd_path(*ps):
    # left: an open walk in clear water
    c = ps[0]
    c.rounded_rect(0.4, 0.4, 9.6, 9.6, 0.4, color="ink", width=1.2, fill="white")
    p = walk((2.0, 2.0), 46, 0.95, seed=0.7)
    c.path(p, color="ink", width=1.0)
    c.point(p[0], color="ink", r=2.2)
    c.caption = "water"

    # right: the same walk hemmed in by the crowd, plus a small molecule threading the gaps
    c = ps[1]
    c.rounded_rect(0.4, 0.4, 9.6, 9.6, 0.4, color="ink", width=1.2, fill="white")
    blocks = [(1.2 + 1.7 * (i % 5), 1.2 + 1.7 * (i // 5), 0.95) for i in range(25)]
    for bx, by, br in blocks:
        blob(c, bx, by, R, seed=bx + by, fill="white", width=0.9)
    big = walk((2.0, 2.0), 46, 0.95, seed=0.7, blocked=blocks)
    c.path(big, color="ink", width=1.1)
    c.point(big[0], color="ink", r=2.2)
    small = walk((2.2, 1.8), 46, 0.9, seed=2.3)
    c.path(small, color="mutedtext", width=0.7, dash="dashed")
    c.caption = "the inside of a cell"
