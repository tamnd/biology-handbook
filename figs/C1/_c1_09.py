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
right. The canvases are in inches (_c1_kit); a scale
bar is worked out from the length of the body, and the program asserts each printed number.
"""

import os

import numpy as np
import yaml

from bhb.figlib import tint
from bhb.figlib.bio import shape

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


def scalebar(c, at, long, text, pos="below", color="ink"):
    """A scale bar: a thick line `long` inches wide with its middle at `at`, and its length in words."""
    x, y = at
    c.segment((x - long / 2, y), (x + long / 2, y), color=color, width=1.8)
    c.label((x, y), text, pos=pos, gap=2.6, color=color)


def lead(c, p, q):
    """A thin grey line from the words at `p` to the part at `q`."""
    c.segment(p, q, color="muted", width=0.5)


def dna_ring(c, at, r, color=DNA, width=1.2):
    """A small loop of DNA, as a bacterium keeps it: a ring of two strands, not a thread."""
    t = np.linspace(0, 2 * np.pi, 72, endpoint=False)
    for k in (0.10, -0.10):
        q = r * (1 + k * np.sin(9 * t))
        c.polygon(np.stack([at[0] + q * np.cos(t), at[1] + q * np.sin(t)], axis=1), fill=None, color=color, width=width)


def ribosomes(c, spots, r=0.03):
    """Ribosome grains at the given places."""
    for p in spots:
        c.circle(tuple(p), r, fill=tint(RIBO, 0.25), color=RIBO, width=0.4)


def turns_in(n, deep=0.72):
    """n folds at equal distances for a small mitochondrion, from the top and from the bottom in turn."""
    return [(x, 1 if k % 2 == 0 else -1, deep) for k, x in enumerate(np.linspace(-0.55, 0.55, n))]


def mito(c, at, long, wide, folds=(), angle=0.0, gap=0.0, lumen=0.0, bend=0.0, width=1.0, inner=INNER, outer=OUTER):
    """A mitochondrion cut lengthwise. The outer membrane is smooth; the inner membrane is one closed line that lies
    under it and runs into the matrix at each fold, so that the inside of a crista is open to the gap between the two
    membranes. folds: (place, side, depth), the place from -1 to 1 along the length, the side 1 (top) or -1, the
    depth as a share of the height. Gives a function that takes a place (x, y), each from -1 to 1, to the canvas."""
    gap, lumen = gap or 0.07 * wide, lumen or 0.075 * wide
    a, r = long / 2, wide / 2

    def put(q):
        q = np.array(q, float).reshape(-1, 2)
        q[:, 1] += bend * (0.5 - (q[:, 0] / a) ** 2)
        return shape.place(q, at, angle)

    def edge(half, rad, x):
        d = max(abs(x) - (half - rad), 0.0)
        return float(np.sqrt(max(rad ** 2 - d ** 2, 0.0)))

    def side(half, rad, s, cuts=()):
        t = np.linspace(0, np.pi / 2, 14)
        left = -(half - rad) - rad * np.cos(t)
        xs = np.concatenate([left, np.linspace(-(half - rad), half - rad, 60)[1:-1], -left[::-1]])
        cuts = sorted((x * half, deep) for x, u, deep in cuts if u == s)
        out = []
        w = lumen / 2
        k = 0
        for x in xs:
            while k < len(cuts) and x > cuts[k][0] - 2.4 * w:
                x0, deep = cuts[k]
                top = edge(half, rad, x0)
                foot = top * (1 - 2 * deep)
                arc = np.linspace(np.pi, 0, 9)
                q = [(x0 - 2.4 * w, edge(half, rad, x0 - 2.4 * w)), (x0 - 1.5 * w, top - 0.5 * w), (x0 - w, top - 2.2 * w)]
                q += [(x0 - w, y) for y in np.linspace(top - 2.2 * w, foot + w, 8)[1:-1]]
                q += [(x0 + w * np.cos(v), foot + w - w * np.sin(v)) for v in arc]
                q += [(x0 + w, y) for y in np.linspace(foot + w, top - 2.2 * w, 8)[1:-1]]
                q += [(x0 + w, top - 2.2 * w), (x0 + 1.5 * w, top - 0.5 * w), (x0 + 2.4 * w, edge(half, rad, x0 + 2.4 * w))]
                out += [(u, s * v) for u, v in q]
                k += 1
            if all(abs(x - x0) > 2.4 * w for x0, _ in cuts):
                out.append((x, s * edge(half, rad, x)))
        return out

    skin = side(a, r, 1) + side(a, r, -1)[::-1]
    fold = side(a - gap, r - gap, 1, folds) + side(a - gap, r - gap, -1, folds)[::-1]
    c.polygon(put(skin), fill=tint(outer, 0.82), color=outer, width=1.7 * width)
    c.polygon(put(fold), fill=tint(inner, 0.93), color=inner, width=1.1 * width)
    return lambda x, y: put([(x * (a - gap), y * (r - gap))])[0]


def rod(c, at, long, wide, angle=0.0, color=INNER, fill=None, width=0.9):
    """A plain rod with round ends: a small mitochondrion from far away, or a bacterium with one skin."""
    c.polygon(shape.place(shape.capsule(long, wide), at, angle), fill=fill or tint(color, 0.6), color=color, width=width)


def green_rod(c, at, long, wide, angle=0.0, color=GREEN, width=1.2):
    """A cyanobacterium: a green rod with sheets of thylakoid along its skin."""
    rod(c, at, long, wide, angle, color=color, fill=tint(GREEN, 0.8), width=width)
    for k in (0.62, 0.34):
        c.polygon(shape.place(shape.capsule(long - (1 - k) * wide, k * wide), at, angle), fill=None, color=GREEN, width=0.6)


def disc(c, at, wide, high, width=0.6):
    """One thylakoid: a flat green bag."""
    c.polygon(shape.place(shape.capsule(wide, high, 120), at), fill=tint(GREEN, 0.45), color=GREEN, width=width)


def granum(c, at, n, wide, step, width=0.6):
    """A granum: a pile of n flat thylakoid bags. Gives the heights of the bags."""
    ys = [at[1] + (k - (n - 1) / 2) * step for k in range(n)]
    for y in ys:
        disc(c, (at[0], y), wide, 0.78 * step, width)
    return ys


def chloroplast(c, at, long, wide, piles=(), n=5, links=(), step=0.0, gap=0.0, width=1.0):
    """A chloroplast cut open: two smooth membranes, the stroma, and piles of thylakoids, joined by single long bags.
    piles: (x, y, width) in inches from the middle; links: (pile, pile, number of the bag)."""
    step, gap = step or 0.05 * long, gap or 0.02 * long
    out = shape.blob(long / 2, wide / 2, 0.0, n=72, power=2.3)
    c.polygon(shape.place(out, at), fill=tint("membrane", 0.82), color="membrane", width=1.7 * width)
    c.polygon(shape.place(shape.offset(out, -gap), at), fill=tint(GREEN, 0.93), color="membrane", width=1.0 * width)
    for i, j, k in links:
        (x0, y0, w0), (x1, y1, w1) = piles[i], piles[j]
        y = at[1] + y0 + (k - (n - 1) / 2) * step
        a, b = at[0] + x0 + 0.4 * w0, at[0] + x1 - 0.4 * w1
        disc(c, ((a + b) / 2, y), b - a, 0.6 * step, 0.6 * width)
    for x, y, w in piles:
        granum(c, (at[0] + x, at[1] + y), n, w, step, 0.6 * width)


def starch(c, at, long):
    """A pale starch grain."""
    c.polygon(shape.place(shape.blob(long / 2, long / 3.2, 0.05, shape.rng("starch", int(100 * at[0])), n=30), at, 12),
              fill=tint(STARCH, 0.75), color=STARCH, width=0.8)


def sunbeam(c, p, q, apart=0.07, color="wall"):
    """Sunlight: three thin straight arrows side by side, from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    for s in (-1, 0, 1):
        c.arrow(p + s * apart * n, q + s * apart * n, color=color, width=0.8)


def atp_token(c, at, r=0.2):
    """The coin of the chapter: a round pale token with the name ATP."""
    c.circle(at, r, fill=tint(ATP, 0.8), color=ATP, width=1.2)
    c.text(at, "ATP", pos="center", color=ATP)
