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


def block_column(c, x0, x1, ybase, n, shaded=0, step=1.0, gap=0.25, shade=0.45, light=0.9):
    """A vertical column of `n` small blocks from `ybase` up. The lowest `shaded` blocks take the darker fill."""
    for i in range(n):
        y = ybase + i * step
        fill = tint("ink", shade) if i < shaded else tint("ink", light)
        c.rounded_rect(x0, y, x1, y + step - gap, 0.1, color="ink", width=0.6, fill=fill)


def body(c, cx, cy, s=1.0):
    """A simple standing human outline, a round head over a tapered trunk, for a body diagram."""
    c.circle((cx, cy + 2.0 * s), 0.45 * s, color="ink", width=1.0, fill="white")
    c.path([(cx - 0.75 * s, cy - 2.2 * s), (cx - 0.6 * s, cy + 1.4 * s), (cx + 0.6 * s, cy + 1.4 * s),
            (cx + 0.75 * s, cy - 2.2 * s)], color="ink", width=1.0, closed=True, fill="white")
