"""Shared helpers for the figures of C1, chapter 13, One cell becomes two. The drawings are our own and schematic.
Each figure says "not to scale" where that holds. One colour keeps one meaning across the whole chapter, and no part
is shown by its colour alone: each has a shape, a label or a mark too.

Colours, one meaning each:
    chromosome (its DNA): the blue of DNA;
    the one chromosome the reader follows, and the key thing of a figure: the rust-red accent;
    nuclear membrane: the brown of membranes;
    spindle fibre (a microtubule): the plum of a protein;
    pole or centrosome: orange;
    plant cell wall: olive;
    cytoplasm: a pale grey fill.
A spindle fibre is a straight fine line from a pole; a probe fibre that has caught nothing has a ragged end. A
sister-chromatid pair is an X joined at the centromere, with a small plate (the kinetochore) where a fibre grips. A
single chromosome is one rod.
"""

import numpy as np

from bhb.figlib import tint

CODE = "C1"

CHROMO = "dna"         # a chromosome and its DNA
FOLLOW = "accent"      # the one chromosome the reader follows; the key thing of a figure
ENVELOPE = "membrane"  # the nuclear membrane
SPINDLE = "protein"    # a spindle fibre, a microtubule
POLE = "rna"           # a pole or centrosome
WALL = "wall"          # a plant cell wall
CYTO = "muted"         # cytoplasm, a pale grey fill

# The HeLa cell cycle, in hours (milo2015). The phases sum to the whole cycle.
G1, S, G2, M = 11.0, 8.0, 4.0, 1.0
TOTAL = 24.0
assert G1 + S + G2 + M == TOTAL


def cell(c, center, r, fill=True, color="ink", width=1.4):
    """A round animal cell: its membrane, with a pale cytoplasm when fill is set."""
    c.circle(center, r, color=color, width=width, fill=tint(CYTO, 0.8) if fill else None)


def nucleus(c, center, r, color=ENVELOPE, width=1.4, dashed=False, fill=True):
    """The nucleus, a ring for its membrane. A dashed ring marks a membrane that is breaking down."""
    c.circle(center, r, color=color, width=width, dash="dashed" if dashed else "solid",
             fill=tint(color, 0.88) if fill else None)


def chromo_x(c, center, h=0.42, spread=0.2, color=CHROMO, width=3.2, plate=False):
    """A copied chromosome: two sister chromatids drawn as an X, joined at the centromere. plate draws the small
    kinetochore plate at the centromere where a fibre grips."""
    x, y = center
    c.segment((x - spread, y + h), (x + spread, y - h), color=color, width=width)
    c.segment((x - spread, y - h), (x + spread, y + h), color=color, width=width)
    if plate:
        c.rounded_rect(x - 0.11, y - 0.06, x + 0.11, y + 0.06, 0.03, color="ink", width=0.8, fill="white")


def chromo_rod(c, center, h=0.42, color=CHROMO, width=3.2):
    """A single chromosome (one chromatid): one rod."""
    x, y = center
    c.segment((x, y - h), (x, y + h), color=color, width=width)


def pole(c, center, color=POLE, r=0.12, reach=0.42):
    """A pole (a centrosome): a small star."""
    x, y = center
    for a in range(0, 360, 45):
        c.segment((x, y), (x + reach * np.cos(np.radians(a)), y + reach * np.sin(np.radians(a))),
                  color=color, width=1.3)
    c.circle(center, r, color=color, width=1.1, fill=tint(color, 0.4))


def fibre(c, p0, p1, color=SPINDLE, width=0.8, ragged=False):
    """A spindle fibre: a straight fine line from the pole p0 to p1. ragged draws a probe fibre that has caught
    nothing, with a small broken end short of p1."""
    p0 = np.asarray(p0, float)
    p1 = np.asarray(p1, float)
    d = p1 - p0
    length = float(np.hypot(*d))
    if length < 1e-6:
        return
    u = d / length
    nrm = np.array([-u[1], u[0]])
    if ragged:
        base = p0 + u * (length - 0.22)
        c.segment(p0, base, color=color, width=width)
        zig = [base, base + u * 0.08 + nrm * 0.07, base + u * 0.16 - nrm * 0.07, base + u * 0.22 + nrm * 0.03]
        c.polyline(zig, color=color, width=width)
    else:
        c.segment(p0, p1, color=color, width=width)


def phase_arcs():
    """The four phases as arcs on the clock, clockwise from the top, sized by time. Each entry is
    (name, low, high, mid) in degrees, where [low, high] is the arc and mid is its middle for a label. The phase
    angles sum to 360."""
    angles = [("G1", G1), ("S", S), ("G2", G2), ("M", M)]
    assert abs(sum(a for _, a in angles) / TOTAL * 360 - 360) < 1e-9
    out = []
    top = 90.0
    cursor = top
    for name, hours in angles:
        span = hours / TOTAL * 360.0
        high = cursor
        low = cursor - span
        out.append((name, low, high, (low + high) / 2.0))
        cursor = low
    return out


def ring_wedge(c, center, r_in, r_out, low, high, color, k=0.55):
    """A filled wedge of the ring between radii r_in and r_out, from low to high degrees."""
    cx, cy = center
    a = np.radians(np.linspace(low, high, 48))
    outer = [(cx + r_out * np.cos(t), cy + r_out * np.sin(t)) for t in a]
    inner = [(cx + r_in * np.cos(t), cy + r_in * np.sin(t)) for t in a[::-1]]
    c.polygon(outer + inner, fill=tint(color, k), color=color, width=1.0)


def polar(center, r, deg):
    """The point at radius r and angle deg from center."""
    cx, cy = center
    return (cx + r * np.cos(np.radians(deg)), cy + r * np.sin(np.radians(deg)))
