"""C1, Chapter 7, the nucleus. The shared colours and a few shared shapes for the figures of the chapter.

One colour keeps one meaning across the whole chapter. The DNA thread is always the same colour, from the bare helix
to the packed chromosome, so the reader follows one thread through the packing steps. Colour is never the only sign:
each part also has a shape, a pattern or a label.
"""

import os

import numpy as np
import yaml

from bhb.figlib import tint
from bhb.figlib.bio import shape

CODE = "C1"

# One colour, one meaning (bhb.figlib.style.BIO plus the accent).
DNA = "dna"          # the DNA thread, from the bare helix to the chromosome
HISTONE = "protein"  # histones and the other proteins
SKIN = "membrane"    # the nuclear envelope and the other membranes
CARRIER = "signal"   # a carrier protein and its address tag
READ = "accent"      # the open, read state: the one key thing of the chapter
SHUT = "ink"         # the shut, silent state: packed and dark

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# The one-set genome sizes the chapter names, in base pairs, with their sources, for fig:data-lengths and
# fig:across-scales. Read from numbers.yaml, not typed here, and checked against the value of the entry.
GENOMES = ("ecoli-genome", "yeast-genome", "worm-genome", "rice-genome", "human-genome", "largest-known-genome")
RISE = 0.34e-9       # the rise of the helix for each base pair, in metres (0.34 nm)


def read_genomes():
    """A map from each id of GENOMES to its value in base pairs, read from numbers.yaml."""
    with open(os.path.join(ROOT, "numbers.yaml"), encoding="utf-8") as fh:
        rows = {r["id"]: r for r in yaml.safe_load(fh)}
    return {k: float(rows[k]["value"]) for k in GENOMES}


def thread_length_m(bp):
    """The length in metres of a thread of `bp` base pairs, at 0.34 nm for each pair."""
    return bp * RISE


def bead(c, p, r, angle=0.0):
    """A nucleosome bead: a round spool of histones with the thread twice round it."""
    a = np.radians(angle)
    u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    c.circle(p, r, fill=tint(HISTONE, 0.55), color=HISTONE, width=0.7)
    for h in (-0.34, 0.34):
        half = r * np.sqrt(1 - h * h) + 0.12 * r
        q = np.linspace(-1, 1, 9)
        c.polyline(np.array(p) + np.outer(q * half, u) + np.outer(h * r - 0.16 * r * (1 - q ** 2), v), color=DNA,
                   width=1.1)


def helix(c, p, q, turns=4, amp=0.07, width=1.0):
    """The bare double helix from p to q, with its rungs."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    t = np.linspace(0, 1, 30 * turns)
    s = amp * np.sin(2 * np.pi * turns * t)
    for k in np.arange(turns * 2 * 4) / (turns * 2 * 4) + 1 / (turns * 16):
        h = amp * np.sin(2 * np.pi * turns * k)
        c.segment(p + k * d - h * n, p + k * d + h * n, color=tint(DNA, 0.4), width=0.5)
    for sg in (1, -1):
        c.polyline(p + np.outer(t, d) + np.outer(sg * s, n), color=DNA, width=width)


def tangle(c, at, r, long, seed, color=DNA, width=0.7, step=0.02):
    """A thread of the length `long` that wanders in a circle, the same for the same seed. Gives its points."""
    ring = np.stack([at[0] + r * np.cos(np.linspace(0, 2 * np.pi, 60)[:-1]),
                     at[1] + r * np.sin(np.linspace(0, 2 * np.pi, 60)[:-1])], axis=1)
    pts = shape.thread(ring, np.random.RandomState(seed), long, step, turn=0.6)
    c.polyline(pts, color=color, width=width)
    return pts


def bag(c, x0, x1, y0, y1, width=1.8):
    """The two membranes of the envelope, cut across, from one pore to the next: a flat bag that is closed at each
    pore. Where it runs out of the figure, the window cuts it."""
    c.rounded_rect(x0, y0, x1, y1, (y1 - y0) / 2, fill=tint(SKIN, 0.86), color=SKIN, width=width)


def sieve(c, x0, x1, y0, y1, seed=2, n=9):
    """The tangle of loose protein ends that fills the channel of a pore."""
    rs = np.random.RandomState(seed)
    for k in range(n):
        y = y0 + (k + 0.5) / n * (y1 - y0)
        side = 1 if k % 2 else -1
        a, b = (x0, x1) if side > 0 else (x1, x0)
        xs = np.linspace(a, a + 0.8 * (b - a), 6)
        c.spline(np.stack([xs, y + (y1 - y0) * 0.11 * rs.uniform(-1, 1, 6)], axis=1), color=HISTONE, width=0.6)
