"""Helpers shared by the figures of G1, Chapter 3, "Chance and evidence"."""

import math

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """A vertical bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.8)


def seed(c, x, y, r=0.16, colour="ink", filled=False):
    """A small seed, a filled or open circle. A filled seed stands for one form, an open one for the other."""
    c.circle((x, y), r, color=colour, width=1.0, fill=(colour if filled else "white"))


def coin(c, x, y, r=0.24, face="H", colour="ink"):
    """A coin seen face on, with a single letter for the face."""
    c.circle((x, y), r, color=colour, width=1.1, fill="white")
    c.text((x, y), face, pos="center", size="footnotesize", color=colour)


def chisq_pdf(x, k):
    """The chi-square probability density at x for k degrees of freedom."""
    if x <= 0:
        return 0.0
    return x ** (k / 2 - 1) * math.exp(-x / 2) / (2 ** (k / 2) * math.gamma(k / 2))
