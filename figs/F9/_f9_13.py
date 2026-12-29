"""Helpers shared by the figures of F9, Chapter 13, "Genomes and machines". One unit of a drawing is one inch on the page."""

import csv
import math
import os

from bhb.figlib import tint

GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)

HERE = os.path.dirname(os.path.abspath(__file__))
COST = os.path.join(HERE, "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "sequencing-cost", "extract", "sequencing-cost.csv")
ENTRIES = os.path.join(HERE, "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "pdb-entries", "extract", "pdb-entries.csv")

# The first twelve letters of phiX174 in the record J02482, and the start of cytochrome c in the Atlas of 1965.
PHIX = "GAGTTTTATCGC"
CYTOCHROME = {"human": "GDVEKGKKIFIMKCSQCHTV", "horse": "GDVEKGKKIFVQKCAQCHTV", "hen": "GDIEKGKKIFVQKCSQCHTV"}


def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def film(c, x, y, wide, tall, bar=1.8, letters=None):
    """A film with four lanes; the bars stand from the bottom in the order of phiX174. (x, y) is the lower left corner."""
    rect(c, x, y, x + wide, y + tall, fill=FAINT, color="ink", width=0.9)
    lane = wide / 4.4
    for k, base in enumerate("ACGT"):
        mid = x + wide / 2 + (k - 1.5) * lane
        if letters:
            say(c, mid, y + tall + letters, base)
        for i, b in enumerate(PHIX):
            if b == base:
                v = y + tall * (i + 0.8) / (len(PHIX) + 0.6)
                c.segment((mid - 0.36 * lane, v), (mid + 0.36 * lane, v), color="ink", width=bar)


FOLD = [(-0.45, -0.38), (-0.38, 0.10), (-0.30, 0.42), (-0.12, 0.36), (-0.14, -0.02), (-0.20, -0.32), (0.02, -0.42), (0.12, -0.12), (0.06, 0.26), (0.22, 0.44), (0.38, 0.26), (0.30, -0.06),
        (0.34, -0.34), (0.48, -0.42)]


def fold(c, x, y, s, color="ink", width=1.4, dash="solid", shift=0.0):
    """A folded chain. shift bends it a little, for a prediction that is not quite right."""
    pts = [(x + s * (u + shift * math.sin(5 * v + 1)), y + s * (v + shift * math.cos(4 * u))) for u, v in FOLD]
    c.spline(pts, color=color, width=width, dash=dash, cap="round")


def lock(c, x, y, s, shut=True):
    """A padlock with the middle of its body at (x, y)."""
    lift = 0.0 if shut else 0.22 * s
    top = [(x - 0.28 * s, y + 0.25 * s), (x - 0.28 * s, y + 0.62 * s + lift)]
    top += [(x + 0.28 * s * math.cos(a), y + 0.62 * s + lift + 0.28 * s * math.sin(a)) for a in [math.pi - k * math.pi / 12 for k in range(13)]]
    top += [(x + 0.28 * s, y + (0.25 if shut else 0.72) * s)]
    c.path(top, color="ink", width=1.4)
    c.rounded_rect(x - 0.42 * s, y - 0.35 * s, x + 0.42 * s, y + 0.32 * s, 0.06 * s, fill=GREY, color="ink", width=1.0)
    c.circle((x, y), 0.07 * s, fill="ink", color=None)


def strip(c, x, y, letters, cell=0.13, fill="white"):
    """A strip of paper with letters; (x, y) is the middle."""
    n = len(letters)
    x0 = x - n * cell / 2
    rect(c, x0 - 0.03, y - 0.095, x0 + n * cell + 0.03, y + 0.095, fill=fill, color="ink", width=0.8)
    for k, b in enumerate(letters):
        say(c, x0 + (k + 0.5) * cell, y, r"\texttt{" + b + "}")
