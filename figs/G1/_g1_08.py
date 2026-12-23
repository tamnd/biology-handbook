"""Helpers shared by the figures of G1, Chapter 8, "Linkage"."""

from bhb.figlib import tint

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def chromo(c, x, y, length=0.9, half_width=0.1, colour="ink", fill=None):
    """A single chromosome, a vertical capsule centred at (x, y)."""
    half = length / 2
    c.rounded_rect(x - half_width, y - half, x + half_width, y + half, half_width,
                   color=colour, width=1.0, fill=fill)


def allele(c, x, y, letter, filled=True, lsize="footnotesize"):
    """A marked allele on a chromosome: a dot and its letter beside it. A dominant allele is a filled dot, a
    recessive one an open dot."""
    c.circle((x, y), 0.07, color="ink", width=0.8, fill="ink" if filled else "white")
    c.text((x + 0.2, y), letter, pos="right", size=lsize)


def knob(c, x, y, r=0.12):
    """A dark round knob at the end of a chromosome."""
    c.circle((x, y), r, color="ink", width=1.0, fill=tint("ink", 0.55))


def block(c, x, y, half_width=0.1, h=0.22):
    """A short solid block for the translocated piece of another chromosome."""
    c.rounded_rect(x - half_width, y - h / 2, x + half_width, y + h / 2, 0.04,
                   color="ink", width=1.0, fill=tint("ink", 0.35))


def bar(c, x, y0, y1, half=0.32, fill="light"):
    """A vertical bar of a chart, from y0 up to y1, centred on x."""
    c.rounded_rect(x - half, y0, x + half, y1, 0.0, color="ink", width=1.0, fill=fill)
