"""Helpers shared by the figures of F1, Chapter 13, "Genomes"."""

import math

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def log_x(value: float, lo: float, hi: float, x0: float, x1: float) -> float:
    """The position on a logarithmic axis for a value, with lo at x0 and hi at x1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return x0 + f * (x1 - x0)


def person(c, cx, cy, s=0.6):
    """A simple standing human figure, a head and a body."""
    c.circle((cx, cy + 1.0 * s), 0.32 * s, color="ink", width=1.0, fill="white")
    c.path([(cx, cy + 0.68 * s), (cx, cy - 0.5 * s)], color="ink", width=1.0)
    c.segment((cx - 0.5 * s, cy + 0.35 * s), (cx + 0.5 * s, cy + 0.35 * s), color="ink", width=1.0)
    c.segment((cx, cy - 0.5 * s), (cx - 0.35 * s, cy - 1.1 * s), color="ink", width=1.0)
    c.segment((cx, cy - 0.5 * s), (cx + 0.35 * s, cy - 1.1 * s), color="ink", width=1.0)


def onion(c, cx, cy, s=0.6):
    """An onion bulb, a rounded body with a pointed top and a few vertical lines."""
    c.path([(cx, cy + 1.25 * s), (cx + 0.9 * s, cy + 0.1 * s), (cx + 0.55 * s, cy - 1.0 * s),
            (cx - 0.55 * s, cy - 1.0 * s), (cx - 0.9 * s, cy + 0.1 * s), (cx, cy + 1.25 * s)],
           color="ink", width=1.1, closed=True, fill=tint("ink", 0.9))
    c.segment((cx, cy + 1.25 * s), (cx, cy + 1.7 * s), color="ink", width=0.8)
    c.segment((cx - 0.12 * s, cy + 1.25 * s), (cx - 0.2 * s, cy + 1.6 * s), color="ink", width=0.7)
    c.segment((cx + 0.12 * s, cy + 1.25 * s), (cx + 0.2 * s, cy + 1.6 * s), color="ink", width=0.7)
    for dx in (-0.35, 0.0, 0.35):
        c.path([(cx + dx * s, cy + 1.0 * s), (cx + dx * 1.7 * s, cy + 0.0 * s), (cx + dx * s, cy - 0.95 * s)],
               color="muted", width=0.5)


def dna_strip(c, x0, x1, y, h=0.22, genes=(), shade=False):
    """A horizontal strip of DNA with an outline. If shade, fill it light; mark gene blocks dark."""
    fill = tint("ink", 0.9) if shade else "white"
    c.rounded_rect(x0, y - h, x1, y + h, 0.06, color="ink", width=0.9, fill=fill)
    for a, b in genes:
        gx0 = x0 + (x1 - x0) * a
        gx1 = x0 + (x1 - x0) * b
        c.rounded_rect(gx0, y - h, gx1, y + h, 0.04, color="ink", width=0.6, fill="ink")
