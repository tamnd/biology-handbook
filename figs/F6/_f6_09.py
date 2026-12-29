"""Helpers shared by the figures of F6, Chapter 9, "Quality". One unit of a drawing is one inch on the page.

The accent colour is doubt: the chance that a letter is wrong, or a letter that is wrong. The four letters have the series
colours only in the figures without the accent, because the library does not mix the two.
"""

import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import FILL

GLASS = tint("ink", 0.93)
CASE = tint("ink", 0.72)
DARK = tint("ink", 0.25)
DOUBT = tint("accent", 0.35)
FAINT = tint("accent", 0.80)
LETTER = {"A": "series1", "C": "series2", "G": "series3", "T": "series4"}
SETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "lambda-reads", "extract")
ADAPTER = "CTGTCTCTTATA"
FLIP = str.maketrans("ACGT", "TGCA")


def reads():
    """The 1,000 reads of the chapter: pairs of the letters and the scores."""
    with open(os.path.join(SETS, "lambda-reads.fastq"), encoding="ascii") as f:
        lines = f.read().split("\n")
    return [(lines[i + 1], [ord(s) - 33 for s in lines[i + 3]]) for i in range(0, len(lines) - 3, 4)]


def genome():
    folder = os.path.join(SETS, "..", "..", "lambda-genome", "extract")
    with open(os.path.join(folder, "lambda.fasta"), encoding="ascii") as f:
        return "".join(line.strip() for line in f if line[0] != ">").upper()


def chance(score):
    return 10 ** (-score / 10)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def code(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s)


def lead(c, *pts):
    c.path(list(pts), color="muted", width=0.6)


def bent(c, *pts, color="ink", width=1.2, **kw):
    """A smooth arrow through the points."""
    c.path(sh.spline(list(pts), 14), color=color, width=width, arrow="->", **kw)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=0.8, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)


def cell(c, x, y, size, letter="", fill="white", color="ink", width=0.8, dash="solid", text="ink"):
    """One letter of DNA in its box; (x, y) is the middle."""
    h = size / 2
    rect(c, x - h, y - h, x + h, y + h, fill=fill, color=color, width=width, dash=dash)
    if letter:
        code(c, x, y, letter, color=text)


def phage(c, x, y, s, k=1.0, angle=0.0):
    """Phage lambda: a head with six corners and a long tail that bends; (x, y) is the middle of the head."""
    q = put(x, y, s, angle)
    tail = q(sh.spline([(0, -0.25), (0.02, -0.55), (-0.05, -0.85), (0.04, -1.15)], 10))
    c.path(tail, color="ink", width=2.6 * k)
    c.path(tail, color=CASE, width=1.4 * k)
    c.polygon(q([(0, 0.30), (0.26, 0.15), (0.26, -0.15), (0, -0.30), (-0.26, -0.15), (-0.26, 0.15)]), fill=tint("dna", 0.75), color="ink", width=1.0 * k)
    c.path(q([(0, 0.30), (0, 0.02), (0.26, -0.15)]), color="ink", width=0.5 * k)
    c.path(q([(0, 0.02), (-0.26, -0.15)]), color="ink", width=0.5 * k)


def machine(c, x, y, wide, tall, k=1.0):
    """A machine that reads DNA: a case with a screen and a flap; (x, y) is the lower left corner."""
    c.rounded_rect(x, y, x + wide, y + tall, 0.10 * tall, fill=GLASS, color="ink", width=1.1 * k)
    c.rounded_rect(x + 0.10 * wide, y + 0.42 * tall, x + 0.48 * wide, y + 0.86 * tall, 0.03 * tall, fill=tint("water", 0.70), color="ink", width=0.8 * k)
    c.rounded_rect(x + 0.58 * wide, y + 0.30 * tall, x + 0.90 * wide, y + 0.86 * tall, 0.03 * tall, fill=CASE, color="ink", width=0.8 * k)
    c.segment((x + 0.66 * wide, y + 0.40 * tall), (x + 0.82 * wide, y + 0.40 * tall), color="ink", width=1.2 * k)
    c.segment((x + 0.10 * wide, y + 0.18 * tall), (x + 0.48 * wide, y + 0.18 * tall), color="ink", width=0.8 * k)


def cup(c, x, y, wide, tall, share, k=1.0, most=1.0):
    """A cup that holds doubt up to `share` of one wrong letter; (x, y) is the middle of its foot."""
    a, b = wide / 2, 0.36 * wide

    def half(t):
        return b + (a - b) * t
    top = min(share / most, 1.0)
    if top > 0:
        c.polygon([(x - b, y), (x + b, y), (x + half(top), y + top * tall), (x - half(top), y + top * tall)], fill=DOUBT, color=None)
    c.path([(x - half(1.12), y + 1.12 * tall), (x - b, y), (x + b, y), (x + half(1.12), y + 1.12 * tall)], color="ink", width=1.3 * k)


def cut_adapter(r):
    """The read without its adapter, as cutAdapter does it in the program c09keep."""
    k = r[0].find(ADAPTER)
    return r if k < 0 else (r[0][:k], r[1][:k])


def good(r):
    return len(r[0]) >= 25 and sum(chance(s) for s in r[1]) < 1


def fits(letters, dna):
    """The middle 25 letters stand in the genome on one strand or the other, as in the program c09fit."""
    if len(letters) < 25:
        return False
    a = (len(letters) - 25) // 2
    piece = letters[a:a + 25]
    return piece in dna or piece[::-1].translate(FLIP) in dna
