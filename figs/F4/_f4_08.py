"""Helpers shared by the figures of F4, Chapter 8, "How sure are you"."""

import math
import random

from _f4_01 import CODE, w  # noqa: F401
from _f4_07 import stop_path  # noqa: F401

__all__ = ["CODE", "w", "bell", "dot_stack", "interval", "stop_path", "tick_cross", "MEAN", "SD", "SE"]

# the leaves of the chapter, in centimetres: forty leaves, mean 6.2, standard deviation 1.3, standard error 0.21
MEAN, SD, SE = 6.2, 1.3, 0.21


def bell(cx, amp, sigma, base=0.0, x0=0.5, x1=9.5, n=96):
    """Points of a bell curve centred on cx, peak height amp over the baseline, width sigma, on a shared x scale."""
    pts = []
    k = 0
    while k <= n:
        x = x0 + (x1 - x0) * k / n
        y = base + amp * math.exp(-((x - cx) ** 2) / (2.0 * sigma * sigma))
        pts.append((x, y))
        k += 1
    return pts


def tick_cross(c, x, y, s=0.12):
    """A small cross to mark an interval that misses the true mean."""
    c.segment((x - s, y - s), (x + s, y + s), color="accent", width=1.0)
    c.segment((x - s, y + s), (x + s, y - s), color="accent", width=1.0)


def dot_stack(c, xof, ybase, sigma, n, seed, pitch=0.052):
    """n dots drawn from a normal population round MEAN with spread sigma (cm), piled up on the line y = ybase.

    The draw is moved and scaled to have the mean MEAN and the standard deviation sigma exactly.
    """
    rng = random.Random(seed)
    zs = [rng.gauss(0, 1) for _ in range(n)]
    m = sum(zs) / n
    s = math.sqrt(sum((z - m) ** 2 for z in zs) / (n - 1))
    pile = {}
    for z in zs:
        k = round((xof(MEAN + sigma * (z - m) / s) - xof(MEAN)) / pitch)
        pile[k] = pile.get(k, 0) + 1
    for k, many in pile.items():
        for j in range(many):
            c.point((xof(MEAN) + k * pitch, ybase + (j + 0.7) * pitch), color="ink", r=1.5)


def interval(c, x, y, half, cap=0.05, color="ink", width=1.1, r=1.8):
    """An error bar: a dot at (x, y) with a bar that reaches `half` to each side and ends in two caps."""
    c.segment((x - half, y), (x + half, y), color=color, width=width)
    for s in (-1, 1):
        c.segment((x + s * half, y - cap), (x + s * half, y + cap), color=color, width=width)
    if r:
        c.point((x, y), color=color, r=r)
