"""Helpers shared by the figures of F2, Chapter 8, "Balance"."""

import numpy as np

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


WOOD, SOIL = "#b9895a", "#d9c0a6"
CROWN = [(-0.2, 0.62, 0.15), (0.2, 0.62, 0.15), (-0.12, 0.8, 0.15), (0.12, 0.82, 0.15), (0.0, 0.62, 0.2)]


def tree(c, x, y, high, trunk=0.1):
    """A tree that stands on (x, y), `high` inches high: a wooden trunk and a round leafy crown."""
    t = trunk * high / 2
    c.polygon([(x - t, y), (x + t, y), (x + 0.6 * t, y + 0.6 * high), (x - 0.6 * t, y + 0.6 * high)], fill=WOOD,
              width=0.9)
    for dx, dy, r in CROWN:
        c.circle((x + dx * high, y + dy * high), r * high + 0.012, color=None, fill="ink")
    for dx, dy, r in CROWN:
        c.circle((x + dx * high, y + dy * high), r * high, color=None, fill=tint("plastid", 0.5))


def pot(c, x, y, wide=0.6, high=0.42):
    """A pot of soil that stands on (x, y)."""
    a, b = wide / 2, 0.75 * wide / 2
    c.polygon([(x - b, y), (x + b, y), (x + a, y + high), (x - a, y + high)], fill=SOIL, width=1.0)


def wood_bar(c, x, y, wide, high):
    """The dry mass of wood by element, from the bottom: carbon, oxygen, hydrogen. It gives the middle of each band."""
    mid = []
    for part, col in ((0.50, tint("ink", 0.5)), (0.44, tint("energy", 0.4)), (0.06, tint("water", 0.3))):
        c.polygon([(x, y), (x + wide, y), (x + wide, y + part * high), (x, y + part * high)], fill=col, width=0.9)
        mid.append(y + part * high / 2)
        y += part * high
    return np.array(mid)
