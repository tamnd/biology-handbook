"""Helpers of the figures of G2, Chapter 7, "The genetic code". One unit of a drawing is one inch on the page.

RNA is orange, a protein is plum. A base is a box with its letter, and a purine is longer than a pyrimidine. A ribosome
is two grey rounded bodies with the small one below. A transfer RNA is an L with its three letters down."""

import math

import numpy as np
from bhb.figlib import BACK, Canvas, tint  # noqa: F401

CODE = "G2"
RNA = "rna"
PLUM = tint("protein", 0.55)
PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
RED = tint("series5", 0.45)
GO = "plastid"  # the green of a start
BASE = {"A": tint("series1", 0.5), "U": tint("series2", 0.5), "G": tint("series3", 0.5), "C": tint("series4", 0.5)}
FIVE, THREE = r"$5'$", r"$3'$"
TABLE = dict(zip((a + b + c for a in "UCAG" for b in "UCAG" for c in "UCAG"),
                 "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG", strict=True))
NAME = dict(zip("ACDEFGHIKLMNPQRSTVWY*",
                "Ala Cys Asp Glu Phe Gly His Ile Lys Leu Met Asn Pro Gln Arg Ser Thr Val Trp Tyr stop".split(), strict=True))


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def ends(c, p, q, left=FIVE, right=THREE, gap=2.5, **kw):
    """The names of the two ends of a strand that runs from p (left) to q (right)."""
    c.text(p, left, pos="left", gap=gap, **kw)
    c.text(q, right, pos="right", gap=gap, **kw)


def letters(c, x, y, seq, step=0.165, r=0.078, long=0.17, up=True, edge="ink", tall=True):
    """A row of bases as boxes with their letters. A purine is longer than a pyrimidine. up=True: the boxes grow
    upward from the line y. Gives back the middle of each foot."""
    out = []
    for k, b in enumerate(seq):
        h = (long + 0.045 if b in "AG" else long - 0.0) if tall else long
        a, z = (y, y + h) if up else (y - h, y)
        c.rounded_rect(x + k * step - r, a, x + k * step + r, z, 0.015, fill=BASE[b], color=edge, width=0.6)
        c.text((x + k * step, (a + z) / 2), r"\smash{" + b + r"}\vphantom{H}")
        out.append((x + k * step, y))
    return out


def blob(c, x, y, a, b, fill=PLUM, color="ink", seed=0, bump=0.07, width=0.9, **kw):
    """A folded protein as a lumpy round shape with the half axes a and b."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = 1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2]))
    c.spline(np.stack([x + a * rr * np.cos(t), y + b * rr * np.sin(t)], axis=1), closed=True, fill=fill, color=color,
             width=width, **kw)


def codon(c, x, y, word, step=0.165, **kw):
    """Three letters side by side with the middle one at x."""
    return letters(c, x - step, y, word, step, **kw)


def bead(c, x, y, words="", r=0.17, fill=PLUM, color="ink", width=0.8, **kw):
    """An amino acid with its short name."""
    c.circle((x, y), r, fill=fill, color=color, width=width, **kw)
    if words:
        c.text((x, y), r"\smash{" + words + r"}\vphantom{H}")


def ribosome(c, x, y, s=1.0):
    """Two rounded bodies. The message lies at the height y, between the small one (below) and the large one."""
    c.rounded_rect(x - 0.36 * s, y - 0.23 * s, x + 0.36 * s, y - 0.0 * s, 0.1 * s, fill=SHADE, color="ink", width=0.9)
    c.rounded_rect(x - 0.43 * s, y + 0.03 * s, x + 0.43 * s, y + 0.55 * s, 0.22 * s, fill=PALE, color="ink", width=0.9)


def trna(c, x, y, s=1.0, fill=PLUM, star=False, color=RNA, r=0.09):
    """A transfer RNA: an L with the three letters at (x, y), and its amino acid at the end of the other arm."""
    p = [(x, y), (x, y + 0.36 * s), (x + 0.27 * s, y + 0.36 * s)]
    c.path(p, color="ink", width=5.4)
    c.path(p, color=tint(color, 0.35), width=4.0)
    for dx in (-0.045, 0, 0.045):
        c.segment((x + dx, y - 0.05), (x + dx, y + 0.02), color="ink", width=1.0)
    end = (x + 0.27 * s + r, y + 0.36 * s)
    c.circle(end, r, fill=fill, color="ink", width=0.8)
    if star:
        c.text(end, r"$\star$")
    return end


def tick(c, x, y, s=0.09, color=GO, width=1.8):
    c.path([(x - s, y), (x - 0.25 * s, y - 0.8 * s), (x + s, y + 0.9 * s)], color=color, width=width)


def cross(c, x, y, s=0.075, color="series5", width=1.8):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=width)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=width)


def stop_sign(c, x, y, r=0.09):
    """A red sign with eight sides."""
    t = np.arange(8) * math.pi / 4 + math.pi / 8
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), color="series5", width=1.2, closed=True, fill=RED)
