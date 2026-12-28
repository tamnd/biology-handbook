"""Helpers shared by the figures of F4, Chapter 12, "Counts"."""

import math

from bhb.figlib import tint

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def vbar(c, x, ybase, height, half, color="ink", fill=None):
    """A single upright bar centred at x, standing on y = ybase."""
    c.rounded_rect(x - half, ybase, x + half, ybase + height, 0.02, color=color, width=0.9, fill=fill)


def cell(c, x0, y0, x1, y1, text, color="ink", fill=None, size="footnotesize"):
    """A table cell, a rectangle from (x0, y0) to (x1, y1) with centred text."""
    c.rounded_rect(x0, y0, x1, y1, 0.02, color=color, width=0.9, fill=fill)
    c.text(((x0 + x1) / 2, (y0 + y1) / 2), text, pos="center", size=size)


def shade(level=0.9):
    """A pale ink fill for a panel background."""
    return tint("ink", level)


def chi2_pdf(x):
    """The density of the chi-square distribution with one degree of freedom, for x > 0."""
    return math.exp(-x / 2) / math.sqrt(2 * math.pi * x)


def chi2_tail(x):
    """The area under the chi-square curve with one degree of freedom to the right of x: the p value."""
    return math.erfc(math.sqrt(x / 2))
