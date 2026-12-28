"""Helpers shared by the figures of F1, Chapter 11, "Cells and passengers"."""

import math

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def ladder_x(value: float, lo: float, hi: float, x0: float, x1: float) -> float:
    """The position on a horizontal logarithmic axis for a value, with lo at x0 and hi at x1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return x0 + f * (x1 - x0)


def trunk(c, x, y, s=1.0):
    """The head and the trunk of a body with the colon shaded dark; (x, y) is the foot of the trunk, s its scale."""
    c.circle((x, y + 1.76 * s), 0.27 * s, color="ink", width=1.0, fill="white")
    c.rounded_rect(x - 0.5 * s, y, x + 0.5 * s, y + 1.42 * s, 0.2 * s, color="ink", width=1.0, fill="white")
    pts = [(-0.27, 0.32), (-0.29, 0.6), (-0.25, 0.8), (0.0, 0.76), (0.25, 0.82), (0.29, 0.6), (0.27, 0.36), (0.1, 0.26),
           (0.02, 0.12)]
    c.spline([(x + a * s, y + b * s) for a, b in pts], color=tint("ink", 0.35), width=8.0 * s)
