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


def onion(c, x, y, h):
    """An onion bulb of height h inches centred at (x, y): a round body drawn up to a neck, with the lines of its skins."""
    half = [(0.0, -0.5), (0.3, -0.42), (0.44, -0.16), (0.36, 0.12), (0.14, 0.3), (0.06, 0.5)]

    def side(k):
        return [(x + k * h * a, y + h * b) for a, b in half]

    c.spline(side(1) + side(-1)[::-1][:-1], closed=True, color="ink", width=1.0, fill=tint("ink", 0.9))
    for k in (-0.62, -0.22, 0.22, 0.62):
        c.spline(side(k)[:-1], color="muted", width=0.6)
    for k in (-0.05, 0.0, 0.05):
        c.segment((x + k * h, y - 0.5 * h), (x + 1.8 * k * h, y - 0.58 * h), color="ink", width=0.6)


def dna_strip(c, x0, x1, y, h=0.22, genes=(), shade=False):
    """A horizontal strip of DNA with an outline. If shade, fill it light; mark gene blocks dark."""
    fill = tint("ink", 0.9) if shade else "white"
    c.rounded_rect(x0, y - h, x1, y + h, 0.06, color="ink", width=0.9, fill=fill)
    for a, b in genes:
        gx0 = x0 + (x1 - x0) * a
        gx1 = x0 + (x1 - x0) * b
        c.rounded_rect(gx0, y - h, gx1, y + h, 0.04, color="ink", width=0.6, fill="ink")
