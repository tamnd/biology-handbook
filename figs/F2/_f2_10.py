"""Helpers shared by the figures of F2, Chapter 10, "Heat"."""

import math

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def level(c, x0, x1, y, color="muted", width=0.7):
    """A horizontal energy level line from x0 to x1 at height y."""
    c.path([(x0, y), (x1, y)], color=color, width=width)


def heat_wave(c, x0, y0, x1, y1, color="accent", width=0.9, n=3, amp=0.06):
    """A wavy arrow standing for heat flowing from (x0, y0) to (x1, y1)."""
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    pts = []
    steps = 24
    for i in range(steps + 1):
        t = i / steps
        bx, by = x0 + t * dx, y0 + t * dy
        off = amp * math.sin(n * math.tau * t)
        pts.append((bx + px * off, by + py * off))
    c.path(pts, color=color, width=width)
    c.arrow((x0 + (length - 0.14) * ux, y0 + (length - 0.14) * uy), (x1, y1), color=color, width=width)


def flame(c, x, y, s=0.18, color="accent"):
    """A small flame glyph with its base at (x, y)."""
    pts = [(x, y), (x + 0.5 * s, y + 0.5 * s), (x + 0.3 * s, y + 1.2 * s),
           (x, y + 1.7 * s), (x - 0.3 * s, y + 1.2 * s), (x - 0.5 * s, y + 0.5 * s)]
    c.spline(pts, color=color, width=0.9, closed=True, fill=None)
