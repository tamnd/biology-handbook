"""Helpers shared by the figures of F2, Chapter 7, "The mole"."""

import numpy as np

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def beaker(c, x, wide, high, n, base=0.0):
    """An open beaker with its left edge at x, in inches: water `high` deep, and n round particles that keep apart."""
    c.polygon([(x, base), (x + wide, base), (x + wide, base + high), (x, base + high)], color=None,
              fill=tint("water", 0.8))
    c.segment((x, base + high), (x + wide, base + high), color="water", width=1.0)
    top = base + high + 0.1
    c.polyline([(x, top), (x, base), (x + wide, base), (x + wide, top)], width=1.2)
    rng, dots, near = np.random.default_rng(4), [], 0.72 * (wide * high / n) ** 0.5
    while len(dots) < n:
        p = np.array([x + rng.uniform(0.1, wide - 0.1), base + rng.uniform(0.1, high - 0.1)])
        near *= 0.9995
        if all(np.hypot(*(p - q)) > max(near, 0.12) for q in dots):
            c.circle(p, 0.05, color="ink", width=0.5, fill=tint("signal", 0.3))
            dots.append(p)
