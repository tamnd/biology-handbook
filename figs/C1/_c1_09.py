"""Shared helpers for the figures of C1, chapter 9, "Power stations". The drawings are our own schematics, built from
the shapes in alberts2023 and from electron tomograms in the open literature. No figure of a paper is copied, and no
photograph or micrograph is embedded.

One colour keeps one meaning across the whole chapter, and no part is ever told by its colour alone: each one also has
a shape, a label or a mark.

    OUTER    the outer membrane, the host skin           (membrane brown)
    INNER    the inner membrane, the old bacterial skin   (energy dark red)
    FLUID    the matrix of a mitochondrion or the stroma  (a pale living fluid)
    DNA      the ring of DNA                              (DNA blue)
    RIBO     a ribosome grain                             (RNA orange)
    GREEN    a thylakoid and its chlorophyll              (plastid green)
    STARCH   a starch grain                               (wall olive)
    ATP      the one key thing of the chapter, ATP        (the rust-red accent)

A flow of matter or of protons is a long smooth arrow (flow). A split or a swallowing is a row of frames, left to
right. One unit of the canvas is one micrometre in a figure that carries a micrometre scale bar; the program asserts
each printed number.
"""

import os

import numpy as np
import yaml

from bhb.figlib import tint
from bhb.figlib import physics as ph

CODE = "C1"

OUTER = "membrane"    # the outer membrane, from the host
INNER = "energy"      # the inner membrane, the old bacterial skin
DNA = "dna"           # the ring of DNA
RIBO = "rna"          # a ribosome grain
GREEN = "plastid"     # a thylakoid, loaded with chlorophyll
STARCH = "wall"       # a starch grain
ATP = "accent"        # the one key thing: ATP
FLOW = "ink"          # a flow of matter or of protons

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def numbers(*ids):
    """A map from each id to its entry in numbers.yaml, read from the branch, not typed here."""
    with open(os.path.join(ROOT, "numbers.yaml"), encoding="utf-8") as fh:
        rows = {r["id"]: r for r in yaml.safe_load(fh)}
    return {i: rows[i] for i in ids}


def scalebar(c, at, length, text, pos="below", color="ink"):
    """A scale bar: a thick line `length` units (micrometres) wide, with its length in words below it."""
    p = np.asarray(at, float)
    q = p + (length, 0)
    c.segment(p, q, color=color, width=1.8)
    c.tick(p, (0, 1), length=3.0, color=color)
    c.tick(q, (0, 1), length=3.0, color=color)
    c.label((p + q) / 2, text, pos=pos, gap=2.6, color=color)


def dna_ring(c, center, r, color=DNA, width=1.4, double=True):
    """A small loop of DNA, drawn as a bacterium keeps it: a ring, not a thread."""
    c.circle(center, r, color=color, width=width)
    if double:
        c.circle(center, r * 0.8, color=color, width=width * 0.65)


def ribosomes(c, center, spread, n, r, seed=0):
    """A scatter of `n` small ribosome grains about `center`, within `spread` (half-width, half-height)."""
    rng = np.random.default_rng(seed)
    sx, sy = spread
    for _ in range(n):
        p = (center[0] + rng.uniform(-sx, sx), center[1] + rng.uniform(-sy, sy))
        c.circle(p, r, fill=RIBO, color=RIBO, width=0.4)


def mito(c, cx, cy, length, width, cristae=6, dna=False, ribos=0, seed=1, machines=False):
    """A mitochondrion cut lengthwise: a smooth outer membrane, an inner membrane folded into thin shelves (cristae),
    and a matrix that can hold a ring of DNA and ribosome grains. With machines=True a small row of ATP machines sits
    on one crista. Shapes from the tomograms in alberts2023; our own drawing."""
    x0, y0, x1, y1 = cx - length / 2, cy - width / 2, cx + length / 2, cy + width / 2
    r = width / 2
    c.rounded_rect(x0, y0, x1, y1, r, color=OUTER, width=2.2, fill=tint("muted", 0.9))
    g = min(0.05 * length, 0.14 * width)
    ri = (width - 2 * g) / 2
    c.rounded_rect(x0 + g, y0 + g, x1 - g, y1 - g, ri, color=INNER, width=1.4)
    top, bot = y1 - g, y0 + g
    height = top - bot
    xs = np.linspace(x0 + 0.22 * length, x1 - 0.22 * length, cristae)
    cw = 0.016 * length + 0.02 * width
    for k, xc in enumerate(xs):
        reach = 0.70 * height
        ya, yb = (top - reach, top) if k % 2 == 0 else (bot, bot + reach)
        c.rounded_rect(xc - cw, ya, xc + cw, yb, cw, color=INNER, width=1.0, fill=tint(INNER, 0.82))
        if machines and k == cristae // 2:
            for s in (-1, 1):
                c.circle((xc + s * (cw + 0.03 * length), cy), 0.028 * length + 0.02 * width,
                         fill=tint(ATP, 0.35), color=ATP, width=0.9)
    if dna:
        dna_ring(c, (cx - 0.30 * length, cy + 0.02 * width), 0.07 * length + 0.03 * width)
    if ribos:
        ribosomes(c, (cx + 0.26 * length, cy), (0.14 * length, 0.26 * width),
                  ribos, 0.012 * length + 0.012 * width, seed=seed)


def bacterium(c, cx, cy, length, width, color=INNER, dna=True, green=False):
    """A small free rod-shaped bacterium: one skin and, if asked, a ring of DNA inside. green draws it as a
    cyanobacterium, with a few green bands of thylakoid membrane."""
    x0, y0, x1, y1 = cx - length / 2, cy - width / 2, cx + length / 2, cy + width / 2
    c.rounded_rect(x0, y0, x1, y1, width / 2, color=color, width=1.8,
                   fill=tint(GREEN if green else "muted", 0.82 if green else 0.9))
    if green:
        for fx in np.linspace(x0 + 0.22 * length, x1 - 0.22 * length, 3):
            c.segment((fx, y0 + 0.2 * width), (fx, y1 - 0.2 * width), color=GREEN, width=1.2)
    if dna:
        dna_ring(c, (cx, cy), 0.12 * length + 0.05 * width, width=1.1)


def granum(c, x, y, n, half_w, disc_h, gap):
    """A granum: a pile of `n` flat thylakoid discs, stacked like coins."""
    for i in range(n):
        yy = y + (i - (n - 1) / 2) * gap
        ph.ellipse(c, (x, yy), half_w, disc_h, fill=tint(GREEN, 0.45), color=GREEN, width=0.8)


def smooth_flow(c, p, q, color=FLOW, width=1.6, label=None, pos="auto", at=0.5, both=False):
    """A long smooth arrow: an ordered flow of matter or of protons."""
    return c.arrow(p, q, color=color, width=width, label=label, pos=pos, at=at, both=both)


def sunbeam(c, p, q, color="wall"):
    """A thin beam of sunlight: three fine parallel rays with small ticks for the light."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    nrm = np.array([-d[1], d[0]])
    nrm = nrm / np.hypot(*nrm)
    for s in (-1, 0, 1):
        c.arrow(p + s * 0.18 * nrm, q + s * 0.18 * nrm, color=color, width=0.8)
