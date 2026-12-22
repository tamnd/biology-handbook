"""Helpers shared by the figures of G1, Chapter 4, "Genes on chromosomes"."""

import math

from bhb.figlib import tint

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def fly(c, x, y, eye="red", s=1.0):
    """A fruit fly seen from above: an abdomen, a pair of wings and a head with two eyes. A red eye is drawn in the
    accent colour, a white eye is left open."""
    # abdomen and thorax, one soft outline
    c.spline([(x, y - 0.52 * s), (x + 0.17 * s, y - 0.22 * s), (x + 0.15 * s, y + 0.18 * s),
              (x, y + 0.32 * s), (x - 0.15 * s, y + 0.18 * s), (x - 0.17 * s, y - 0.22 * s)],
             color="ink", width=1.0, closed=True, fill=tint("ink", 0.72))
    # wings, one each side
    c.spline([(x + 0.02 * s, y + 0.06 * s), (x + 0.42 * s, y + 0.14 * s), (x + 0.46 * s, y - 0.22 * s),
              (x + 0.1 * s, y - 0.14 * s)], color="muted", width=0.8, closed=True, fill="white")
    c.spline([(x - 0.02 * s, y + 0.06 * s), (x - 0.42 * s, y + 0.14 * s), (x - 0.46 * s, y - 0.22 * s),
              (x - 0.1 * s, y - 0.14 * s)], color="muted", width=0.8, closed=True, fill="white")
    # head
    c.circle((x, y + 0.42 * s), 0.13 * s, color="ink", width=1.0, fill="white")
    # the two eyes
    f = "accent" if eye == "red" else "white"
    c.circle((x - 0.09 * s, y + 0.46 * s), 0.07 * s, color="ink", width=0.8, fill=f)
    c.circle((x + 0.09 * s, y + 0.46 * s), 0.07 * s, color="ink", width=0.8, fill=f)


def female(c, x, y, s=1.0, color="ink"):
    """The glyph for a female: a circle with a cross below it."""
    c.circle((x, y + 0.12 * s), 0.12 * s, color=color, width=1.0)
    c.segment((x, y), (x, y - 0.26 * s), color=color, width=1.0)
    c.segment((x - 0.1 * s, y - 0.13 * s), (x + 0.1 * s, y - 0.13 * s), color=color, width=1.0)


def male(c, x, y, s=1.0, color="ink"):
    """The glyph for a male: a circle with an arrow to the upper right."""
    c.circle((x - 0.04 * s, y - 0.04 * s), 0.12 * s, color=color, width=1.0)
    c.arrow((x + 0.05 * s, y + 0.05 * s), (x + 0.26 * s, y + 0.26 * s), color=color, width=1.0)


def chromo(c, x, y, length=0.7, half_width=0.09, colour="ink", fill=None, label=None, lsize="footnotesize"):
    """A single chromosome, a vertical capsule centred at (x, y). An optional letter stands beside it."""
    half = length / 2
    c.rounded_rect(x - half_width, y - half, x + half_width, y + half, half_width,
                   color=colour, width=1.0, fill=fill)
    if label is not None:
        c.text((x, y + half + 0.12), label, pos="above", size=lsize, color=colour)


def allele_dot(c, x, y, colour="ink", filled=True):
    """A small mark on a chromosome for the allele it carries."""
    c.circle((x, y), 0.05, color="ink", width=0.7, fill=colour if filled else "white")
