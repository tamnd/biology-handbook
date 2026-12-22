"""C1, Chapter 7, the nucleus. The shared colours and a few shared shapes for the figures of the chapter.

One colour keeps one meaning across the whole chapter. The DNA thread is always the same colour, from the bare helix
to the packed chromosome, so the reader follows one thread through the packing steps. Colour is never the only sign:
each part also has a shape, a pattern or a label.
"""

import os

import numpy as np
import yaml

from bhb.figlib import tint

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


def wavy(x0, x1, y, amp=0.12, waves=3, n=80):
    """A gently waving line from x0 to x1 at height y: the DNA thread drawn loose."""
    x = np.linspace(x0, x1, n)
    return np.stack([x, y + amp * np.sin(np.linspace(0, waves * np.pi, n))], axis=1)


def spool(c, p, r, angle=0.0, color=HISTONE):
    """A histone spool: a squat protein cylinder seen a little from the side."""
    cx, cy = p
    t = np.linspace(0, 2 * np.pi, 48)
    c.polygon(np.stack([cx + r * np.cos(t), cy + 0.78 * r * np.sin(t)], axis=1),
              fill=tint(color, 0.45), color=color, width=0.8)


def bead(c, p, r):
    """A nucleosome bead: a histone spool with a hint of the wrapped thread round its rim."""
    spool(c, p, r)
    cx, cy = p
    t = np.linspace(0, 2 * np.pi, 48)
    c.polyline(np.stack([cx + r * np.cos(t), cy + 0.78 * r * np.sin(t)], axis=1), color=DNA, width=0.8)
