"""C1, Chapter 8 helpers. The shared palette and parts of the figures of "The export route".

One colour keeps one meaning in the whole chapter, and no part is told by its colour alone: each has a shape and a
label too. The names are the families of bhb.figlib.style.BIO, so a thing keeps its colour across the volumes.

  plasma membrane   the skin of the cell, a brown double line (MEMBRANE)
  cytoplasm         the living fill, a pale warm tint (CYTO)
  endoplasmic ret.  the folded sheets, teal (ER)
  Golgi apparatus   the flat stack, plum (GOLGI)
  vesicle or grain  the carrier, olive; a grain has a dense core (GRAIN)
  cargo protein     insulin and proinsulin, the rust-red accent, the one thing the reader follows (CARGO)
  address tag       the signal piece and the mannose-6-phosphate mark, pink (TAG)
  ribosome          the grain that makes the chain, orange (RIBO)
  the nucleus       where the DNA sits, blue (NUCLEUS)
  the blood         a vessel, dark red (BLOOD)

The flow of the pathway is always a long smooth arrow in ink. Diffusion, where it is drawn, is a thin crooked arrow,
the same as in Chapter 2. The drawings are our own; the papers give the numbers, and no figure of a paper is copied.
"""

import numpy as np

from bhb.figlib import tint

MEMBRANE = "membrane"   # the plasma membrane, brown
CYTO = "#F3ECDC"        # the living cytoplasm, a pale warm fill
ER = "water"            # the endoplasmic reticulum, teal
GOLGI = "protein"       # the Golgi apparatus, plum
GRAIN = "wall"          # a vesicle or a secretory granule, olive
CARGO = "accent"        # the cargo protein, insulin, the rust-red accent
TAG = "signal"          # the address tag: the signal piece and the mannose-6-phosphate mark, pink
RIBO = "rna"            # a ribosome, orange
NUCLEUS = "dna"         # the nucleus, blue
BLOOD = "energy"        # the blood, dark red

FLOW = "ink"            # the flow of the pathway, a long smooth arrow


def blob(centre, rx, ry, seed, wobble=0.1, n=64, modes=(2, 3, 5)):
    """A closed organic outline about `centre`, roughly an ellipse of half-widths rx and ry, with a gentle wobble."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = np.ones(n)
    for m in modes:
        r += wobble * rng.uniform(0.4, 1.0) * np.sin(m * a + rng.uniform(0, 2 * np.pi)) / m
    return np.stack([centre[0] + rx * r * np.cos(a), centre[1] + ry * r * np.sin(a)], axis=1)


def cargo_dot(c, at, r, label=None, pos="above"):
    """One piece of cargo, the protein the reader follows: a rust-red dot with a dark rim."""
    c.circle(at, r, fill=tint(CARGO, 0.25), color=CARGO, width=0.8)
    if label:
        c.label(at, label, pos=pos, color=CARGO)


def tag_flag(c, base, tip, label=None, pos="right"):
    """The address tag: a pink triangular flag on a short stalk, from `base` (on the cargo) to `tip`. A triangle, not
    a dot, so the tag is never told by its colour alone."""
    base, tip = np.asarray(base, float), np.asarray(tip, float)
    c.segment(base, tip, color=TAG, width=0.8)
    d = tip - base
    length = np.hypot(*d) + 1e-9
    n = np.array([-d[1], d[0]]) / length
    along = d / length
    s = 0.5 * length
    flag = [tip, tip + s * n - 0.55 * s * along, tip - 0.55 * s * along]
    c.polygon(flag, fill=tint(TAG, 0.3), color=TAG, width=0.7)
    if label:
        c.label(tip + 0.5 * s * n, label, pos=pos, color=TAG)


def grain(c, at, r, core=True, color=GRAIN, label=None, pos="right"):
    """A secretory granule: an olive bag with a rust-red dense core (crystallised insulin). Without `core` it is a
    young, empty bag."""
    c.circle(at, r, fill=tint(color, 0.55), color=color, width=0.9)
    if core:
        c.circle(at, 0.79 * r, fill=tint(CARGO, 0.2), color=CARGO, width=0.6)
    if label:
        c.label(at, label, pos=pos)


def vesicle(c, at, r, carries=True, color=GRAIN):
    """A small transport vesicle: an olive ring. With `carries` it holds one cargo dot."""
    c.circle(at, r, fill=tint(color, 0.6), color=color, width=0.8)
    if carries:
        cargo_dot(c, at, 0.42 * r)


def clock(c, at, r, hands=(0.5, 0.0), label=None, pos="below"):
    """A small clock face with two hands, and a time written below it. `hands` are the fractions of a turn (from 12
    o'clock, clockwise) of the long and the short hand."""
    at = np.asarray(at, float)
    c.circle(at, r, fill="white", color="ink", width=0.7)
    for frac, length in zip(hands, (0.84 * r, 0.56 * r)):
        a = np.pi / 2 - 2 * np.pi * frac
        c.segment(at, at + length * np.array([np.cos(a), np.sin(a)]), color="ink", width=0.8)
    if label:
        c.label(at + np.array([0, -r]), label, pos=pos, math=False, gap=2.6)


def flow_arrow(c, pts, width=1.6):
    """The flow of the pathway: one long smooth arrow in ink through the points."""
    pts = np.asarray(pts, float)
    c.spline(pts[:-1], color=FLOW, width=width, cap="round")
    c.arrow(pts[-2], pts[-1], color=FLOW, width=width)


def crooked_arrow(c, p, q, color="ink", wiggles=3, amp=0.18):
    """A thin crooked arrow: diffusion or a leak, drawn as in Chapter 2."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.array([-d[1], d[0]])
    n = n / (np.hypot(*n) + 1e-9)
    t = np.linspace(0, 1, 2 * wiggles + 3)
    pts = p + np.outer(t, d) + np.outer(amp * np.sin(np.pi * wiggles * t), n)
    c.polyline(pts[:-1], color=color, width=0.7)
    c.arrow(pts[-2], pts[-1], color=color, width=0.7)


def nucleus(c, at, r, label=None, pos="center"):
    """The nucleus: a blue disc with a paler inside and a few chromatin squiggles."""
    at = np.asarray(at, float)
    c.circle(at, r, fill=tint(NUCLEUS, 0.55), color=NUCLEUS, width=1.0)
    rng = np.random.default_rng(7)
    for i in range(4):
        a = 2 * np.pi * i / 4 + 0.3
        s = np.linspace(0, 1, 16)
        x = at[0] + r * 0.45 * np.cos(a) + r * 0.3 * np.sin(5 * np.pi * s + i)
        y = at[1] + r * 0.45 * np.sin(a) + r * 0.3 * (s - 0.5)
        c.polyline(np.stack([x, y], axis=1), color=tint(NUCLEUS, 0.2), width=0.5)
    if label:
        c.label(at, label, pos=pos, color="white" if pos == "center" else "ink")


def er_patch(c, at, w, h, sheets=3, seed=1, ribosomes=True):
    """A folded sheet of rough endoplasmic reticulum, seen in section: stacked teal lines with orange ribosome dots on
    the outer faces. A schematic for a whole-cell scene, not to scale."""
    at = np.asarray(at, float)
    rng = np.random.default_rng(seed)
    for k in range(sheets):
        y = at[1] + (k - (sheets - 1) / 2) * h / max(sheets, 1)
        s = np.linspace(0, 1, 40)
        x = at[0] + (s - 0.5) * w
        yy = y + 0.06 * h * np.sin(2 * np.pi * 1.6 * s + k)
        line = np.stack([x, yy], axis=1)
        c.polyline(line, color=ER, width=1.2)
        if ribosomes:
            for i in range(0, 40, 6):
                c.circle((x[i], yy[i] + 0.05 * h), 0.028 * w, fill=tint(RIBO, 0.2), color=RIBO, width=0.3)


def golgi_patch(c, at, w, h, sacs=5, cis_down=True):
    """The Golgi apparatus as a stack of flat curved sacs in plum. cis_down puts the cis face at the bottom."""
    at = np.asarray(at, float)
    for k in range(sacs):
        y = at[1] + (k - (sacs - 1) / 2) * h / sacs
        bend = 0.09 * h * (1 - 2 * abs(k - (sacs - 1) / 2) / sacs)
        s = np.linspace(-0.5, 0.5, 24)
        x = at[0] + s * w * (0.82 + 0.18 * (k / sacs if cis_down else 1 - k / sacs))
        yy = y + bend * (1 - (2 * s) ** 2)
        c.polyline(np.stack([x, yy], axis=1), color=GOLGI, width=1.3)


def vessel_band(c, x0, x1, y, h, label=None):
    """A blood vessel: a dark-red band with a pale lumen, drawn along the lower edge of a scene."""
    c.polygon([(x0, y), (x1, y), (x1, y - h), (x0, y - h)], fill=tint(BLOOD, 0.7), color=BLOOD, width=0.8)
    if label:
        c.label(((x0 + x1) / 2, y - h), label, pos="below")
