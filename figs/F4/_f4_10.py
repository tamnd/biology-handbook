"""Helpers shared by the figures of F4, Chapter 10, "The p value"."""

import math

from bhb.figlib import tint

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def mound_heights(n, peak):
    """A list of n bar heights in a single symmetric mound, the tallest `peak` high."""
    mid = (n - 1) / 2
    return [round(peak * math.exp(-((k - mid) ** 2) / (2 * (n / 5) ** 2)), 3) for k in range(n)]


def null_hist(c, x0, ybase, n, binw, peak, vmin, vmax, thresh,
              base="ink", fill_base="ink", fill_tail="accent"):
    """Draw a mound-shaped histogram of n bars from vmin to vmax, sitting on y = ybase, and shade the bars whose
    centre value sits at least `thresh` from zero in either tail. Returns a function mapping a value to its x."""
    heights = mound_heights(n, peak)
    span = vmax - vmin

    def xof(v):
        return x0 + (v - vmin) / span * (n * binw)

    for k, h in enumerate(heights):
        vcentre = vmin + (k + 0.5) / n * span
        left = x0 + k * binw + 0.03
        right = x0 + (k + 1) * binw - 0.03
        tail = abs(vcentre) >= thresh
        c.rounded_rect(left, ybase, right, ybase + h, 0.02, color=base, width=0.7,
                       fill=tint(fill_tail, 0.78) if tail else tint(fill_base, 0.88))
    c.segment((x0 - 0.1, ybase), (x0 + n * binw + 0.1, ybase), color="mutedtext", width=1.0)
    return xof


def cell(c, x0, y0, x1, y1, lines, shade=None):
    """A rectangular table cell with one or more lines of centred text, optionally shaded."""
    c.rounded_rect(x0, y0, x1, y1, 0.04, color="mutedtext", width=0.9,
                   fill=tint(shade, 0.8) if shade else None)
    cx = (x0 + x1) / 2
    cy = (y0 + y1) / 2
    top = cy + 0.22 * (len(lines) - 1)
    for k, (text, sz, col) in enumerate(lines):
        c.text((cx, top - 0.44 * k), text, pos="center", size=sz, color=col)
