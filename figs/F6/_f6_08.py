"""Helpers shared by the figures of F6, Chapter 8, "Sequences". One unit of a drawing is one inch on the page.

DNA is a row of letter boxes from 5' to 3', and the four letters have the series colours as light tints. The figures with
the genome read the letters and the genes from the data sets of the book. A protein is a chain of beads with letters.
"""

import csv
import functools
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import FILL

GLASS = tint("ink", 0.93)
CASE = tint("ink", 0.70)
DARK = tint("ink", 0.25)
LETTER = {"A": "series1", "C": "series2", "G": "series3", "T": "series4"}
PARTNER = dict(zip("ACGT", "TGCA"))
MEANINGS = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
TABLE = {a + b + c: MEANINGS[16 * i + 4 * j + k] for i, a in enumerate("TCAG") for j, b in enumerate("TCAG") for k, c in enumerate("TCAG")}
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


@functools.cache
def genome():
    with open(os.path.join(DATA, "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "lambda-genome", "extract", "lambda.fasta"), encoding="ascii") as f:
        dna = "".join(line.strip() for line in f if not line.startswith(">"))
    assert len(dna) == 48502
    return dna


@functools.cache
def genes():
    """The genes of the record: strand, first and last letter, name."""
    with open(os.path.join(DATA, "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "lambda-genes", "extract", "genes.csv"), encoding="utf-8", newline="") as f:
        rows = [(r["strand"], int(r["first"]), int(r["last"]), r["name"]) for r in csv.DictReader(f)]
    assert len(rows) == 66
    return rows


def other(dna):
    return "".join(PARTNER[letter] for letter in reversed(dna))


def open_frames(dna, shift, least):
    """The open frames of one strand in one frame, as index of the start and number of codons, by the rule of the chapter."""
    found, start = [], -1
    for i in range(shift, len(dna) - 2, 3):
        codon = dna[i:i + 3]
        if codon == "ATG" and start < 0:
            start = i
        elif TABLE[codon] == "*":
            if start >= 0 and (i - start) // 3 >= least:
                found.append((start, (i - start) // 3))
            start = -1
    return found


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\bfseries " + words, pos=pos, color=color)


def code(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s)


def lead(c, *pts):
    c.path(list(pts), color="muted", width=0.6)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def box(c, x, y, size, value="", fill="white", width=0.8):
    """One box of a row with its value; (x, y) is its middle."""
    h = size / 2
    rect(c, x - h, y - h, x + h, y + h, fill=fill, color="ink", width=width)
    if value:
        code(c, x, y, value)


def row(c, x, y, letters, size, ends=None, thread=True):
    """A strand as a row of letter boxes; x is the left edge, y the middle. ends gives the names at the two ends.
    Gives back the middles of the boxes."""
    xs = [x + (i + 0.5) * size for i in range(len(letters))]
    if thread:
        c.segment((x - 0.09, y), (x + len(letters) * size + 0.09, y), color="ink", width=1.6, layer=FILL)
    for v, letter in zip(xs, letters):
        box(c, v, y, size, letter, tint(LETTER[letter], 0.72))
    if ends:
        say(c, x - 0.11, y, ends[0], pos="left")
        say(c, x + len(letters) * size + 0.11, y, ends[1], pos="right")
    return xs


def bracket(c, x0, x1, y, drop, width=1.1, color="ink"):
    """A bracket under the letters from x0 to x1; drop is its depth and is negative for one above them."""
    c.path([(x0 + 0.03, y), (x0 + 0.03, y - drop), (x1 - 0.03, y - drop), (x1 - 0.03, y)], color=color, width=width)


def bead(c, x, y, r, letter="", width=0.9, fill=None):
    c.circle((x, y), r, n=48, fill=fill or tint("protein", 0.68), color="ink", width=width)
    if letter:
        head(c, x, y, letter)


def stop(c, x, y, r, words="", k=1.0):
    """A sign with eight sides."""
    a = np.radians(22.5 + 45 * np.arange(8))
    c.polygon(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), fill=CASE, color="ink", width=1.1 * k)
    if words:
        head(c, x, y, words)


def phage(c, x, y, s, angle=0.0, k=1.0, cut=True):
    """Phage lambda with a head of flat faces and a long tail; (x, y) is the end of the tail, and s its whole height.
    The head is about 60 nm wide and the tail about 150 nm long. cut opens the head and shows the DNA."""
    q = put(x, y, s, angle)
    m, r = 0.86, 0.145                       # the middle and the radius of the head
    a = np.radians(30 + 60 * np.arange(6))
    shell = np.stack([r * np.cos(a), m + r * np.sin(a)], axis=1)
    t = np.linspace(0.05, m - r, 60)
    bend = lambda v: 0.016 * np.sin(2 * np.pi * v / 0.7)
    left = np.stack([bend(t) - 0.017, t], axis=1)
    right = np.stack([bend(t) + 0.017, t], axis=1)
    c.polygon(q(np.vstack([left, right[::-1]])), fill=tint("ink", 0.80), color="ink", width=0.9 * k)
    if s > 1.2:
        for v in np.linspace(0.08, m - r - 0.02, 30):
            c.path(q([(bend(v) - 0.017, v), (bend(v) + 0.017, v)]), color="ink", width=0.4 * k)
    c.polygon(q([(bend(0.05) - 0.017, 0.05), (bend(0.05) + 0.017, 0.05), (0.006, 0.0), (-0.006, 0.0)]), fill=DARK, color="ink", width=0.7 * k)
    c.polygon(q([(-0.035, m - r - 0.012), (0.035, m - r - 0.012), (0.035, m - r + 0.02), (-0.035, m - r + 0.02)]), fill=DARK, color="ink", width=0.7 * k)
    c.polygon(q(shell), fill=tint("ink", 0.80), color="ink", width=1.2 * k)
    if cut:
        inner = np.stack([0.84 * r * np.cos(a), m + 0.84 * r * np.sin(a)], axis=1)
        c.polygon(q(inner), fill="white", color="ink", width=0.7 * k)
        for f in np.arange(0.16, 0.80, 0.11 if s > 1.2 else 0.21):
            b = np.linspace(0, 2 * np.pi, 7) + np.radians(30)
            ring = sh.soften(sh.resample(np.stack([f * r * np.cos(b), m + f * r * np.sin(b)], axis=1), n=60, closed=True), 2)
            c.path(q(ring), color="dna", width=1.5 * k, closed=True)
    else:
        for i in range(0, 6, 2):
            c.path(q([(0, m), shell[i]]), color="ink", width=0.6 * k)
    return q


def paper(c, x, y, wide, tall, k=1.0):
    """A sheet with a folded corner; (x, y) is its lower left corner."""
    f = min(0.16 * wide, 0.24)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + tall - f), (x + wide - f, y + tall), (x, y + tall)], fill="white", color="ink", width=1.0 * k)
    c.polygon([(x + wide - f, y + tall), (x + wide - f, y + tall - f), (x + wide, y + tall - f)], fill=CASE, color="ink", width=0.8 * k)


def text_sheet(c, x, y, wide, tall, rows, k=1.0):
    """A small sheet with a name line and rows of letters drawn as short marks, one mark for each letter."""
    paper(c, x, y, wide, tall, k)
    c.segment((x + 0.12 * wide, y + 0.80 * tall), (x + 0.62 * wide, y + 0.80 * tall), color="ink", width=1.8 * k)
    dna = genome()
    n = 9
    for j in range(rows):
        yy = y + tall * (0.64 - 0.54 * j / max(rows - 1, 1))
        for i in range(n):
            u = x + wide * (0.12 + 0.76 * i / n)
            c.segment((u, yy), (u + 0.76 * wide / n * 0.72, yy), color=tint(LETTER[dna[n * j + i]], 0.15), width=2.6 * k)


def die(c, x, y, s, k=1.0):
    """A die seen from the front with two more faces; (x, y) is the middle of its front face and s its side."""
    h, d = s / 2, 0.30 * s
    c.polygon([(x - h, y + h), (x + h, y + h), (x + h + d, y + h + d), (x - h + d, y + h + d)], fill=GLASS, color="ink", width=0.9 * k)
    c.polygon([(x + h, y - h), (x + h + d, y - h + d), (x + h + d, y + h + d), (x + h, y + h)], fill=CASE, color="ink", width=0.9 * k)
    c.rounded_rect(x - h, y - h, x + h, y + h, 0.06 * s, fill="white", color="ink", width=1.0 * k)
    for a, b in ((-1, 1), (0, 0), (1, -1), (-1, -1), (1, 1)):
        c.circle((x + 0.26 * s * a, y + 0.26 * s * b), 0.075 * s, n=24, fill="ink", color="ink", width=0.3 * k)
    c.polygon(sh.blob(0.10 * s, 0.05 * s, 0.0, n=20) + (x + d / 2, y + h + d / 2), fill="ink", color="ink", width=0.3 * k)
