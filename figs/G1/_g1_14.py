"""Helpers shared by the figures of G1, Chapter 14, "Pedigrees".

A pedigree is drawn from a few primitives: a square for a male, a circle for a female, a filled symbol for an affected
person, a small central dot for a known carrier, a slash for one who has died. Mating lines join partners, and a line
of descent drops to the children. The symbols follow the standard human pedigree nomenclature (Bennett and others).
"""

import math  # noqa: F401

from bhb.figlib import tint  # noqa: F401

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

R = 0.33                   # half the side of a square, and the radius of a circle, in canvas units


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def _fill(affected: bool):
    return "accent" if affected else "white"


def _marks(c, x, y, r, carrier, dead, color):
    if carrier:
        c.circle((x, y), 0.095 * r / R, color=color, width=0.8, fill="ink")
    if dead:
        c.segment((x - 1.35 * r, y + 1.35 * r), (x + 1.35 * r, y - 1.35 * r), color=color, width=1.0)


def male(c, x, y, affected=False, carrier=False, dead=False, s=1.0, color="ink"):
    """A male: a square, filled when affected."""
    r = R * s
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)],
              color=color, width=1.1, fill=_fill(affected))
    _marks(c, x, y, r, carrier, dead, color)


def female(c, x, y, affected=False, carrier=False, dead=False, s=1.0, color="ink"):
    """A female: a circle, filled when affected."""
    r = R * s
    c.circle((x, y), r, color=color, width=1.1, fill=_fill(affected))
    _marks(c, x, y, r, carrier, dead, color)


def person(c, x, y, sex, **kw):
    (male if sex == "male" else female)(c, x, y, **kw)


def label_below(c, x, y, text, s=1.0, dy=0.0):
    """A small label under a symbol, for its number in the pedigree (II-3)."""
    c.text((x, y - R * s - 0.2 - dy), text, pos="below", size="footnotesize", color="mutedtext")


def mate(c, x1, x2, y, consang=False, s=1.0):
    """The mating line between two partners at height y. A double line marks a mating between relatives."""
    r = R * s
    a, b = min(x1, x2) + r, max(x1, x2) - r
    if consang:
        c.segment((a, y + 0.05), (b, y + 0.05), color="ink", width=1.0)
        c.segment((a, y - 0.05), (b, y - 0.05), color="ink", width=1.0)
    else:
        c.segment((a, y), (b, y), color="ink", width=1.0)


def descent(c, parent_mid, parent_y, child_xs, child_y, s=1.0):
    """The line of descent from a mating line down to the children: a trunk, a sibship bar, and a drop to each
    child. child_xs are the x of the children, all at height child_y."""
    r = R * s
    bus = child_y + 0.42
    c.segment((parent_mid, parent_y), (parent_mid, bus), color="ink", width=1.0)
    lo, hi = min(child_xs + [parent_mid]), max(child_xs + [parent_mid])
    c.segment((lo, bus), (hi, bus), color="ink", width=1.0)
    for cx in child_xs:
        c.segment((cx, bus), (cx, child_y + r), color="ink", width=1.0)


def droponly(c, parent_mid, parent_y, child_x, child_y, s=1.0):
    """A single child below a mating line: a trunk straight down to the one child."""
    r = R * s
    c.segment((parent_mid, parent_y), (parent_mid, child_y + r), color="ink", width=1.0)


def gen_label(c, x, y, roman):
    """A generation label (a Roman numeral) at the left of a row."""
    c.text((x, y), roman, pos="center", size="footnotesize", color="mutedtext")


def proband(c, x, y, s=1.0):
    """The arrow that marks the proband, with the letter P, from the lower left of the symbol."""
    r = R * s
    c.arrow((x - r - 0.55, y - r - 0.45), (x - r - 0.12, y - r - 0.08), color="ink", width=0.9)
    c.text((x - r - 0.68, y - r - 0.58), "P", pos="left", size="footnotesize")
