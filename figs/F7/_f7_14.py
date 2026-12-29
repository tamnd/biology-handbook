"""Helpers of the figures of F7, Chapter 14, "Weighing". One unit of a drawing is one inch on the page.

The spectra come from data/F7/tryptic-peptides, and every mass is calculated from the atoms or from the amino acids.
Hsp104 is dark blue and Pgk1 grey, as in the whole volume. In a spectrum the y fragments are blue and the b fragments
brown red."""

import os
import csv
import math
import pathlib
import random

import numpy as np
from bhb.figlib import BACK, tint

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
BLUE, RED, GREEN, GREY = "series1", "series2", "series3", "muted"
PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
WET = tint("water", 0.80)
DATA = pathlib.Path(__file__).parents[2] / "data" / "F7" / "tryptic-peptides" / "extract"

MASS = dict(  # an amino acid in a chain; cysteine as it was changed before the cut
    G=57.02146, A=71.03711, S=87.03203, P=97.05276, V=99.06841, T=101.04768, C=160.03065, L=113.08406, I=113.08406,
    N=114.04293, D=115.02694, Q=128.05858, K=128.09496, E=129.04259, M=131.04048, H=137.05891, F=147.06841,
    R=156.10111, Y=163.06333, W=186.07931,
)
WATER, PROTON = 18.01056, 1.00728
STAR = "NTDGSTDYGILQINSR"  # the peptide of the milestone figure, scan 10226


def mass(piece):
    """The mass of a neutral peptide."""
    return sum(MASS[a] for a in piece) + WATER


def fragments(piece):
    """The m/z of the fragments with one charge: {("y", 1): 175.119, ("b", 2): ...}."""
    out = {}
    for k in range(1, len(piece)):
        out["b", k] = mass(piece[:k]) - WATER + PROTON
        out["y", len(piece) - k] = mass(piece[k:]) + PROTON
    return out


def spectrum(scan):
    with open(DATA / "spectra.csv", encoding="utf-8") as f:
        return [(float(r["mz"]), float(r["height"])) for r in csv.DictReader(f) if r["scan"] == str(scan)]


def sequence():
    with open(DATA / "sequence.csv", encoding="utf-8") as f:
        return next(csv.DictReader(f))["sequence"]


def cut(chain):
    """The pieces of a chain that is cut after each K and each R (no P follows one in these chains)."""
    out, start = [], 0
    for i, a in enumerate(chain, 1):
        if a in "KR" or i == len(chain):
            out.append(chain[start:i])
            start = i
    return out


# atoms of an amino acid in a chain: C, H, N, O, S
ATOMS = dict(
    G=(2, 3, 1, 1, 0), S=(3, 5, 1, 2, 0), T=(4, 7, 1, 2, 0), L=(6, 11, 1, 1, 0), I=(6, 11, 1, 1, 0), N=(4, 6, 2, 2, 0),
    D=(4, 5, 1, 3, 0), Q=(5, 8, 2, 2, 0), R=(6, 12, 4, 1, 0), Y=(9, 9, 1, 2, 0),
)


def isotopes(piece, n=6):
    """The share of the molecules with 0, 1, 2 ... extra neutrons, from the natural share of heavy atoms."""
    c, h, nn, o, _ = (sum(ATOMS[a][k] for a in piece) + (0, 2, 0, 1, 0)[k] for k in range(5))
    dist = np.array([1.0])
    for count, share in ((c, [0.9893, 0.0107]), (h, [0.999885, 0.000115]), (nn, [0.99636, 0.00364]), (o, [0.99757, 0.00038, 0.00205])):
        for _ in range(count):
            dist = np.convolve(dist, share)
    return dist[:n]


def matches(seed=14):
    """An example with made-up numbers: 10,000 spectra, each with the score of its best match. 4,000 matches are right,
    with scores around 62 (normal, spread 12). 6,000 are wrong, with scores around 18 and a long tail (Gumbel, 6), and
    a coin puts each of them on the real or on the reversed half. Gives back (right, wrong and real, reversed)."""
    r = random.Random(seed)
    right = [r.gauss(62, 12) for _ in range(4000)]
    wrong, decoy = [], []
    for _ in range(6000):
        s = 18 - 6 * math.log(-math.log(r.random()))
        (wrong if r.random() < 0.5 else decoy).append(s)
    return right, wrong, decoy


# three peptides of Hsp104 in six cultures: height of the peak divided by Pgk1 (made up, in agreement with the table of the volume)
HSP = (
    ("ILDSALVTAAQLAK", (60, 48, 72), (165, 206, 175)),
    ("VIGATTNNEYR", (24, 19, 29), (66, 84, 72)),
    ("EASLQEELEPLR", (9, 7, 11), (23, 29, 24)),
)


def inch(c, w=None, h=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    if w:
        c.view(0, w, 0, h)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """Words at a place; a strut keeps the words of a row at one height."""
    kw.setdefault("gap", 0 if pos in ("left", "right") else 2.2)
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def letter(c, x, y, a, bold=False, color="ink", **kw):
    c.text((x, y), r"\strut " + (r"\textbf{" + a + "}" if bold else a), pos="center", color=color, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def plus(c, x, y, r=0.03, color="ink", width=0.8):
    c.segment((x - r, y), (x + r, y), color=color, width=width)
    c.segment((x, y - r), (x, y + r), color=color, width=width)


def chain(c, pts, r=0.045, fill=None, color="ink", width=0.8):
    """A piece of protein as a string of beads."""
    c.path(pts, color=color, width=width)
    for p in pts:
        c.circle(p, r, fill=fill or "white", color=color, width=width)


def wave(x, y, n, step=0.1, amp=0.035, turn=0.0):
    """The places of n beads in a gentle zigzag."""
    pts = [(step * k, amp * (-1) ** k) for k in range(n)]
    s, t = math.sin(turn), math.cos(turn)
    return [(x + t * a - s * b, y + s * a + t * b) for a, b in pts]


class Plot:
    """Axes in a box of the page, in inches; the data stay in their own units."""

    def __init__(self, c, box, xr, yr, logy=False):
        self.c, self.box, self.xr, self.yr, self.logy = c, box, xr, yr, logy

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        a, b = self.yr
        s = math.log(y / a) / math.log(b / a) if self.logy else (y - a) / (b - a)
        return x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (x1 - x0), y0 + s * (y1 - y0)

    def axes(self, xticks, yticks, xlabel="", ylabel="", xnames=None, ynames=None, drop=0.40, tip=0.08):
        c, (x0, y0, x1, y1) = self.c, self.box
        c.arrow((x0, y0), (x1 + tip, y0), width=0.8)
        if yticks is not None:
            c.arrow((x0, y0), (x0, y1 + 0.1), width=0.8)
        for k, t in enumerate(xticks):
            x = self(t, self.yr[0])[0]
            c.segment((x, y0), (x, y0 - 0.04), width=0.7)
            c.label((x, y0 - 0.05), xnames[k] if xnames else f"{t:g}", pos="below", tick=True)
        for k, t in enumerate(yticks or ()):
            y = self(self.xr[0], t)[1]
            c.segment((x0, y), (x0 - 0.04, y), width=0.7)
            c.label((x0 - 0.05, y), ynames[k] if ynames else f"{t:g}", pos="left", tick=True)
        if xlabel:
            say(c, (x0 + x1) / 2, y0 - drop, xlabel)
        if ylabel:
            say(c, x0 - 0.30, y1 + 0.25, ylabel, pos="right")

    def stick(self, x, y, base=None, **kw):
        kw.setdefault("width", 1.0)
        self.c.segment(self(x, self.yr[0] if base is None else base), self(x, y), **kw)
