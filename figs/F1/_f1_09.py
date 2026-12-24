"""Helpers shared by the figures of F1, Chapter 9, "The speed of making"."""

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


def machine(c, cx, cy, s=0.9, color="ink", fill="white"):
    """A rounded block, the body of an assembly-line machine, sitting on a track."""
    c.rounded_rect(cx - s, cy - s * 0.7, cx + s, cy + s * 0.7, s * 0.35, color=color, width=1.2, fill=fill)


def ribosome(c, cx, cy, r, color="ink", fill="white"):
    """Two stacked subunits, a large one below and a small one above."""
    c.circle((cx, cy - 0.25 * r), r, color=color, width=1.1, fill=fill)
    c.circle((cx, cy + 0.85 * r), 0.62 * r, color=color, width=1.1, fill=fill)


def bead_chain(c, x0, y, n, step, r, color="ink", fill="white"):
    """A row of n round beads, a growing polymer, from x0 to the right."""
    for i in range(n):
        c.circle((x0 + i * step, y), r, color=color, width=0.9, fill=fill)


def square_chain(c, x0, y, n, step, s, color="ink", fill="white"):
    """A row of n small squares, a growing chain of monomers, from x0 to the right."""
    for i in range(n):
        x = x0 + i * step
        c.rounded_rect(x - s, y - s, x + s, y + s, s * 0.3, color=color, width=0.9, fill=fill)


def clock(c, cx, cy, r, label, color="ink"):
    """A small clock face with one hand, and a label below."""
    c.circle((cx, cy), r, color=color, width=1.1, fill="white")
    c.segment((cx, cy), (cx, cy + r * 0.7), color=color, width=1.0)
    c.segment((cx, cy), (cx + r * 0.5, cy), color=color, width=1.0)
    c.text((cx, cy - r - 0.1), label, pos="below", size="footnotesize")
