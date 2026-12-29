"""Helpers of the figures of G2, Chapter 9, "Mutation in molecules". One unit of a drawing is one inch on the page.

The four bases have one colour each and always their letter. The three fates of a codon are greys, so that they go with
every colour: silent is white, missense is grey, a stop is black. The sequences come from data/G2, not from the figures."""

import os
import csv
import math
from pathlib import Path

import numpy as np
from bhb.figlib import BACK, tint  # noqa: F401

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
ROOT = Path(__file__).resolve().parents[2] / "data" / "G2"
RNA, RNA_PALE, EXON = "rna", tint("rna", 0.72), tint("rna", 0.45)
DNA1, DNA2 = tint("dna", 0.15), tint("dna", 0.5)
PLUM = tint("protein", 0.55)
PALE, GREY = tint("muted", 0.86), tint("muted", 0.6)
BASE = {
    "A": tint("series1", 0.5),
    "T": tint("series2", 0.5),
    "U": tint("series2", 0.5),
    "G": tint("series3", 0.5),
    "C": tint("series4", 0.5),
}
PAIR = dict(zip("ACGT", "TGCA", strict=True))
FATE = {"silent": "white", "missense": GREY, "stop": "ink"}
FIVE, THREE = r"$5'$", r"$3'$"
B = "TCAG"
CODON = dict(
    zip(
        [a + b + c for a in B for b in B for c in B],
        "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG",
        strict=True,
    )
)
THREE_LETTERS = dict(
    zip(
        "ARNDCQEGHILKMFPSTWYV*",
        "Ala Arg Asn Asp Cys Gln Glu Gly His Ile Leu Lys Met Phe Pro Ser Thr Trp Tyr Val stop".split(),
        strict=True,
    )
)
EXONS = ((1, 142), (273, 495), (1346, 1608))
START, STOP = 51, 1474


def gene():
    """The bases of the gene: gene()(p, n) gives n bases from the place p on (there is no place 0)."""
    text = (ROOT / "beta-globin" / "extract" / "gene.fa").read_text(encoding="ascii")
    s = "".join(row.strip() for row in text.splitlines() if not row.startswith(">"))
    return lambda p, n=1: s[500 + (p - 1 if p > 0 else p) :][:n]


def coding():
    at = gene()
    return at(51, 92) + at(273, 223) + at(1346, 129)


def variants():
    with (ROOT / "beta-globin-variants" / "extract" / "variants.csv").open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fate(old, new):
    a, b = CODON[old], CODON[new]
    return "silent" if a == b else "stop" if b == "*" else "missense"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def bar(c, x0, x1, y, h=0.2, fill=EXON, color="ink", width=0.8, **kw):
    """A box with sharp corners and its middle at the height y."""
    a, b = y - h / 2, y + h / 2
    c.path([(x0, a), (x1, a), (x1, b), (x0, b)], closed=True, fill=fill, color=color, width=width, **kw)


def exon(c, place, a, b, y, h=0.22, **kw):
    """The bases a to b of an exon; the parts outside the codons are lower and paler."""
    for u, v, pale in ((a, min(b, START - 1), True), (max(a, START), min(b, STOP), False), (max(a, STOP + 1), b, True)):
        if v >= u:
            bar(c, place(u - 1), place(v), y, h * 0.58 if pale else h, fill=RNA_PALE if pale else EXON, **kw)


def letters(c, x, y, seq, step=0.165, long=0.17, fill=None, edge="ink", width=0.6):
    """A row of bases as boxes with their letters, on the line y. A purine is longer than a pyrimidine."""
    r = step * 0.47
    for k, b in enumerate(seq):
        h = long + (0.045 if b in "AG" else 0)
        c.rounded_rect(
            x + k * step - r, y, x + k * step + r, y + h, 0.015, fill=fill or BASE[b], color=edge, width=width
        )
        c.text((x + k * step, y + long / 2), r"\smash{" + b + r"}\vphantom{H}")


def blob(c, x, y, a, b, fill=PLUM, color="ink", seed=0, bump=0.07, width=0.9, **kw):
    """A folded protein as a lumpy round shape with the half axes a and b."""
    ph = np.random.default_rng(seed).uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = 1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2]))
    ring = np.stack([x + a * rr * np.cos(t), y + b * rr * np.sin(t)], axis=1)
    c.spline(ring, closed=True, fill=fill, color=color, width=width, **kw)


def hop(p, q, h, n=20):
    """An arc from p to q with the height h: the join that a splice makes."""
    s = np.linspace(0, math.pi, n)
    return [((p[0] + q[0]) / 2 - (q[0] - p[0]) / 2 * math.cos(t), p[1] + (q[1] - p[1]) * (1 - math.cos(t)) / 2 + h * math.sin(t)) for t in s]


def cross(c, x, y, r=0.05, **kw):
    for s in (1, -1):
        c.path([(x - r, y - s * r), (x + r, y + s * r)], color="ink", width=1.6, **kw)
