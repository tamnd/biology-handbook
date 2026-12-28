"""C1, Chapter 4 helpers. The shared palette and parts of the figures of 'What fills a cell'."""

import csv
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape

# One colour keeps one meaning in the whole chapter. A label or a shape tells each kind too, so the colour is never
# the only sign. The names are the families of bhb.figlib.style.BIO.
WATER = "water"        # water, the pale fill
SMALL = "signal"       # small molecules and ions
PROTEIN = "protein"    # proteins
NUCLEIC = "dna"        # nucleic acid: RNA and DNA
LIPID = "membrane"     # lipids and the cell envelope
STORE = "wall"         # the store, glycogen

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONTENTS = os.path.join(ROOT, "data", "C1", "ecoli-contents", "extract", "ecoli-contents.csv")


def read_contents():
    """The rows of the E. coli composition table, each a dict from the column name to its text."""
    with open(CONTENTS, newline="") as f:
        return list(csv.DictReader(f))


def dry_mass_shares():
    """The dry-mass share of each component with a value, as (name, percent), in the order of the table."""
    out = [(r["component"], float(r["dry_mass_pct"])) for r in read_contents() if r["dry_mass_pct"]]
    assert 99 <= sum(p for _, p in out) <= 101     # the shares of the dry mass add to about 100 percent
    return out


def counts():
    """The count in one cell of each component with a count, as (name, count), in the order of the table."""
    return [(r["component"], float(r["count_per_cell"])) for r in read_contents() if r["count_per_cell"]]


def blob_at(c, at, r, colour, seed, rough=0.18):
    """A lumpy ball of radius r (the mean) at the point `at`, filled with a light tint and an ink edge."""
    pts = shape.place(shape.blob(r, rough=rough, rs=shape.rng(seed), n=24), at=at)
    c.polygon(pts, fill=tint(colour, 0.6), color="ink", width=0.5)
    return pts


def ribosome_at(c, at, seed):
    """A ribosome: two lumps, a large one and a small one, about 20 nm across together (nanometre units)."""
    at = np.asarray(at, float)
    rs = shape.rng(seed)
    ang = rs.uniform(0, 6.28)
    d = np.array([np.cos(ang), np.sin(ang)])
    big = shape.place(shape.blob(6.0, rough=0.12, rs=rs, n=24), at=at - 2.5 * d)
    small = shape.place(shape.blob(4.2, rough=0.12, rs=rs, n=22), at=at + 4.5 * d)
    for pts in (big, small):
        c.polygon(pts, fill=tint(NUCLEIC, 0.5), color="ink", width=0.6)


def log_axis(c, x0, x1, y, lo_exp, hi_exp, tall, every=1):
    """A horizontal scale from 10^lo_exp to 10^hi_exp, each power of ten one equal step. The ticks are `tall` long and
    point down; each `every`-th has its number. Gives a map exp -> x."""
    step = (x1 - x0) / (hi_exp - lo_exp)

    def at(exp):
        return x0 + (exp - lo_exp) * step

    c.segment((x0, y), (x1, y), color="muted", width=0.5)
    for e in range(lo_exp, hi_exp + 1):
        c.segment((at(e), y), (at(e), y - tall), color="muted", width=0.4)
        if (e - lo_exp) % every == 0:
            c.label((at(e), y - tall), rf"10^{{{e}}}" if e else "1", pos="below", tick=True, color="mutedtext", gap=1.5)
    return at
