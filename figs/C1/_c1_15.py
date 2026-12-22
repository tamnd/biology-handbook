"""Shared helpers for the figures of C1, chapter 15, Cells that die, and cells that do not stop. The drawings are
schematic and our own; no figure of a paper is copied. One colour keeps one meaning across the whole chapter, and no
part is told by its colour alone: each one carries a shape and a label too.

Colours (from the bio families of the figure library):
    MEMBRANE   the skin of the cell
    CYTO       living cytoplasm, a cell that is alive
    DNA        the DNA inside the cell
    DEATH      the death signal, the order to die
    CLEAR      a clearing cell, the neighbour that swallows the parcels
The rust-red accent marks the one key thing in each figure, and never sits on a chapter colour.

Two looks stay apart in every figure. Ordered death is a cell that shrinks and breaks into rounded sealed parcels.
Death by injury is a cell that swells and bursts with a ragged edge. Birth is a long smooth arrow; death is a short
blunt arrow that ends in a filled dot.
"""

import os

import numpy as np
import yaml

from bhb.figlib import tint

CODE = "C1"

# One colour, one meaning, through the whole chapter.
MEMBRANE = "membrane"   # the skin of the cell
CYTO = "plastid"        # living cytoplasm, a cell that is alive
DNA = "dna"             # the DNA inside the cell
DEATH = "signal"        # the death signal, the order to die
CLEAR = "rna"           # a clearing cell, the neighbour that eats the parcels
KEY = "accent"          # the one key thing of a figure

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def read_numbers(ids):
    """A map from each id to its row of numbers.yaml, read and not typed here, so a printed number is checked against
    the registry."""
    with open(os.path.join(ROOT, "numbers.yaml"), encoding="utf-8") as fh:
        rows = {r["id"]: r for r in yaml.safe_load(fh)}
    return {k: rows[k] for k in ids}


def _blob(at, r, lobes=0, amp=0.0, n=120, seed=0, squash=1.0):
    """A closed outline near a circle of radius r at `at`. With lobes and amp it gains rounded bumps (blebs); with a
    seed and amp but no lobes it gains a ragged, torn edge."""
    cx, cy = at
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rng = np.random.default_rng(seed)
    rr = np.full(n, float(r))
    if lobes:
        rr = rr + amp * r * np.abs(np.sin(lobes * t / 2.0))
    if amp and not lobes:
        rr = rr * (1.0 + amp * rng.uniform(-1.0, 1.0, n))
    return np.stack([cx + rr * np.cos(t), cy + squash * rr * np.sin(t)], axis=1)


def living_cell(c, at, r, nucleus=True, color=CYTO, seed=1, width=1.1):
    """A living round cell: a tinted cytoplasm disc with a membrane skin and an optional nucleus."""
    c.circle(at, r, fill=tint(color, 0.80), color=MEMBRANE, width=width)
    if nucleus:
        c.circle(at, 0.40 * r, fill=tint(DNA, 0.55), color=DNA, width=0.9)
    return at


def blebbed_cell(c, at, r, nucleus=True, seed=3):
    """A cell part way through ordered death: shrunk, with rounded blebs on its surface. Still sealed and quiet."""
    pts = _blob(at, r, lobes=10, amp=0.16, seed=seed)
    c.spline(pts, color=MEMBRANE, width=1.1, closed=True, fill=tint(CYTO, 0.80))
    if nucleus:
        c.circle(at, 0.34 * r, fill=tint(DNA, 0.45), color=DNA, width=0.9)


def parcels(c, at, r, n=5, seed=7, nucleus=True):
    """Ordered death done: the cell broken into several small rounded sealed parcels in a loose cluster."""
    cx, cy = at
    rng = np.random.default_rng(seed)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False) + rng.uniform(0, 1.0)
    spread = 0.62 * r
    for i, a in enumerate(ang):
        pr = 0.30 * r * (0.85 + 0.3 * rng.uniform())
        px, py = cx + spread * np.cos(a), cy + spread * np.sin(a)
        c.circle((px, py), pr, fill=tint(CYTO, 0.80), color=MEMBRANE, width=1.0)
        if nucleus and i % 2 == 0:
            c.circle((px, py), 0.4 * pr, fill=tint(DNA, 0.45), color=DNA, width=0.7)


def bursting_cell(c, at, r, seed=11, spill=True):
    """Death by injury: a swollen cell with a ragged, torn membrane that spills its contents."""
    pts = _blob(at, r, amp=0.12, seed=seed)
    c.spline(pts, color=MEMBRANE, width=1.1, closed=True, fill=tint(CYTO, 0.86))
    cx, cy = at
    if spill:
        rng = np.random.default_rng(seed + 1)
        out = rng.uniform(-1, 1, (14, 2))
        out = out[np.hypot(out[:, 0], out[:, 1]) > 0.3][:10]
        for dx, dy in out:
            d = np.hypot(dx, dy)
            p = (cx + dx / d * r * (1.25 + 0.5 * d), cy + dy / d * r * (1.25 + 0.5 * d))
            c.point(p, color=MEMBRANE, r=1.3)


def swollen_cell(c, at, r, nucleus=True, seed=9):
    """Death by injury, part way: the cell swollen but not yet torn."""
    c.circle(at, r, fill=tint(CYTO, 0.86), color=MEMBRANE, width=1.1)
    if nucleus:
        c.circle(at, 0.34 * r, fill=tint(DNA, 0.45), color=DNA, width=0.9)


def clearing_cell(c, at, r, seed=5):
    """A larger neighbour or clearing cell, the one that swallows the parcels."""
    pts = _blob(at, r, lobes=6, amp=0.08, seed=seed)
    c.spline(pts, color=MEMBRANE, width=1.1, closed=True, fill=tint(CLEAR, 0.82))
    c.circle(at, 0.30 * r, fill=tint(DNA, 0.5), color=DNA, width=0.8)


def birth_arrow(c, p, q, color="ink", label=None, pos="above"):
    """Birth, that is division: a long smooth arrow."""
    c.arrow(p, q, color=color, width=1.0)
    if label:
        mid = (np.asarray(p, float) + np.asarray(q, float)) / 2
        c.text(mid, label, pos=pos, color=color, size="footnotesize")


def death_arrow(c, p, q, color="ink", label=None, pos="below"):
    """Death: a short blunt arrow that ends in a filled dot."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    c.segment(p, q, color=color, width=1.6)
    c.point(q, color=color, r=2.4)
    if label:
        c.text((p + q) / 2, label, pos=pos, color=color, size="footnotesize")


def finger_plate(c, at, scale=1.0, notch=0.0, free=0.0, mark_band=None, band_color=DEATH):
    """A developing hand plate centred near `at`. With free=0 the hand is a smooth paddle with no gaps between the
    fingers; as `free` grows from 0 to 1 the fingers draw apart and stand free. mark_band, when set, marks the tissue
    between the five finger rays in band_color, the band of cells that dies. Gives back the finger centres and the tip
    height. A schematic of shape, not size."""
    cx, cy = at
    s = scale
    n = 5
    fw = 0.33 * s                          # half-width of a finger
    gap = free * 0.62 * s                   # the white gap that opens between the fingers
    pitch = 2 * fw + gap
    xs = [cx + (i - (n - 1) / 2) * pitch for i in range(n)]
    palm_bot = cy - 1.25 * s
    palm_top = cy + 0.35 * s
    fh = 1.95 * s
    c.rounded_rect(xs[0] - fw, palm_bot, xs[-1] + fw, palm_top + 0.1 * s, 0.45 * s,
                   color=MEMBRANE, width=1.1, fill=tint(CYTO, 0.86))
    if gap <= 1e-6:
        # a fused paddle, the fingers not yet parted
        c.rounded_rect(xs[0] - fw, palm_top - 0.3 * s, xs[-1] + fw, palm_top + fh, 0.5 * s,
                       color=MEMBRANE, width=1.1, fill=tint(CYTO, 0.86))
    else:
        for k, x in enumerate(xs):
            h = fh * (1.0 - 0.13 * ((k - (n - 1) / 2) / 2.0) ** 2)
            c.rounded_rect(x - fw, palm_top - 0.3 * s, x + fw, palm_top + h, fw * 0.95,
                           color=MEMBRANE, width=1.1, fill=tint(CYTO, 0.86))
    if mark_band is not None:
        for i in range(n - 1):
            midx = (xs[i] + xs[i + 1]) / 2
            band = _blob((midx, palm_top + 0.55 * fh), 0.22 * s, lobes=8, amp=0.12, seed=20 + i, squash=2.1)
            c.spline(band, color=band_color, width=0.9, closed=True, fill=tint(band_color, 0.5))
    return xs, palm_top + fh
