"""Helpers of the figures of F7, Chapter 11, "Reading". One unit of a drawing is one inch on the page.

The old strand of DNA is blue (series1) and the new strand is orange (series2). The four letters have the first four series colours,
and each coloured mark also carries its letter. Reads and counts come from data/F7/yeast-two-reads/extract."""

import csv
import math  # noqa: F401
from pathlib import Path

import numpy as np  # noqa: F401
from bhb.figlib import BACK, tint

CODE = "F7"
DATA = Path(__file__).resolve().parents[2] / "data/F7/yeast-two-reads/extract"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.6)
GLASS = "#DCE9F2"
COLOUR = {"A": "series3", "C": "series1", "G": "series4", "T": "series2"}
# the first letters of the yeast gene PGK1, chromosome III from place 137,746, genome R64-1-1
PGK1 = "ATGTCTTTATCTTCAAAGTTGTCT"
PAIR = dict(zip("ACGT", "TGCA"))


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law"."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\bfseries " + words, pos=pos, **kw)


def letter(c, x, y, a, color="ink"):
    """One letter of DNA."""
    c.text((x, y), r"\texttt{" + a + "}", color=color)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def table(name):
    """The rows of a file of the data set."""
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fastq(name):
    rows = (DATA / name).read_text(encoding="utf-8").split("\n")
    return [(rows[k][1:], rows[k + 1], rows[k + 3]) for k in range(0, len(rows) - 1, 4)]


def spot(c, x, y, r, a, words=True):
    """The picture of a cluster: a round spot of light with its letter."""
    c.circle((x, y), r, fill=tint(COLOUR[a], 0.45), color=COLOUR[a], width=1.0)
    if words:
        letter(c, x, y, a)


def current(seq, seed=3):
    """The current for each window of five letters: a table of 4^5 levels drawn by lot, the same level for the same window."""
    rng = np.random.default_rng(seed)
    code = {a: k for k, a in enumerate("ACGT")}
    level = rng.uniform(0.12, 0.95, 4 ** 5)
    return [level[sum(code[a] * 4 ** k for k, a in enumerate(seq[i:i + 5]))] for i in range(len(seq) - 4)]


def pore(c, x, y, s=1.0):
    """A pore in a membrane, cut open; (x, y) is the narrowest place."""
    for side in (-1, 1):
        c.polygon([(x + side * 0.04 * s, y), (x + side * 0.19 * s, y + 0.34 * s), (x + side * 0.42 * s, y + 0.34 * s), (x + side * 0.42 * s, y + 0.12 * s),
                   (x + side * 0.2 * s, y - 0.06 * s), (x + side * 0.16 * s, y - 0.3 * s), (x + side * 0.08 * s, y - 0.3 * s)],
                  fill=SHADE, color="ink", width=0.8)
