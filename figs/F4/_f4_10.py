"""Helpers shared by the figures of F4, Chapter 10, "The p value"."""

import math

from _f4_07 import stop_path  # noqa: F401
from _f4_08 import bell, tick_cross  # noqa: F401
from bhb.figlib import tint

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


# The null distribution of the chapter: ten thousand shuffled gaps in beats a minute, a mound round 0 with bars of one
# beat from -12 to 12. The spread is chosen so that 320 in 10,000 gaps lie at least GAP from 0, as the text says.
GAP, VMAX, SIGMA = 8, 12, 3.765


def phi(z):
    """The share of a normal population below z."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


SHARES = [phi((v + 1) / SIGMA) - phi(v / SIGMA) for v in range(-VMAX, VMAX)]
TAIL = 2 * sum(SHARES[VMAX + GAP:]) / sum(SHARES)
assert abs(TAIL - 0.032) < 0.0005


def null_hist(c, x0, ybase, binw, peak):
    """Draw the null distribution on y = ybase with bars `binw` wide and the tallest `peak` high, its left edge at
    x0, and shade the bars that lie at least GAP from 0 in either tail. Returns the map from a gap to its x."""
    def xof(v):
        return x0 + (v + VMAX) * binw

    for v, share in zip(range(-VMAX, VMAX), SHARES):
        tail = v >= GAP or v + 1 <= -GAP
        c.rounded_rect(xof(v) + 0.008, ybase, xof(v + 1) - 0.008, ybase + peak * share / max(SHARES), 0.002,
                       color="accent" if tail else "ink", width=0.7,
                       fill=tint("accent", 0.55) if tail else tint("ink", 0.88))
    c.segment((x0 - 0.06, ybase), (xof(VMAX) + 0.06, ybase), color="mutedtext", width=1.0)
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
