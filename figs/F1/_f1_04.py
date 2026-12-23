"""Helpers shared by the figures of F1, Chapter 4, "Rules of thumb"."""

import math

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
