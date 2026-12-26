"""Helpers shared by the figures of F4, Chapter 12, "Counts"."""

from bhb.figlib import tint

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def dots(c, x0, y0, cols, total, n_filled, dx=0.26, dy=0.26, color="ink"):
    """A grid of `total` dots, filled for the first `n_filled` and hollow after, laid left to right and bottom to
    top in rows of `cols`. The bottom-left dot sits at (x0, y0)."""
    for k in range(total):
        row = k // cols
        col = k % cols
        c.point((x0 + col * dx, y0 + row * dy), r=1.7, color=color, hollow=(k >= n_filled))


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
