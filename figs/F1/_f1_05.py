"""Helpers shared by the figures of F1, Chapter 5, "Counting molecules"."""

import math

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def ladder_y(value: float, lo: float, hi: float, y0: float, y1: float) -> float:
    """The position on a vertical logarithmic axis for a value, with lo at y0 and hi at y1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return y0 + f * (y1 - y0)
