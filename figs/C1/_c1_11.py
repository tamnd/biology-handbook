"""Shared drawing for the figures of C1, chapter 11, Holding on. The drawings are schematic and our own.

One colour keeps one meaning across the whole chapter:
    MEMBRANE   the lipid membrane of a cell
    REACH      a protein that reaches across the membrane: cadherin, integrin, claudin
    ACTIN      actin filaments inside the cell
    KERATIN    keratin filaments inside the cell
    MATRIX     the mat of the basement membrane and the plant wall
    PORE       the gap-junction pore and the plasmodesma channel
    SMALL      the small molecule that passes
The rust-red accent marks the one key thing in each figure, and never sits on a chapter colour. No part is told by its
colour alone: every part has its own shape or its own label too. The canvases are in inches (_c1_kit).
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape

MEMBRANE = "membrane"      # the lipid bilayer, the skin of the cell
REACH = "protein"          # cadherin, integrin, claudin: the join that reaches across
ACTIN = "rna"              # actin filaments inside the cell
KERATIN = "plastid"        # keratin filaments inside the cell
MATRIX = "wall"            # the basement membrane mat and the plant wall
PORE = "water"             # the gap-junction pore and the plasmodesma channel
SMALL = "signal"           # the small molecule that passes a pore
CELL = tint(MEMBRANE, 0.88)


def lead(c, p, q):
    """A thin grey line from the words at `p` to the part at `q`."""
    c.segment(p, q, color="muted", width=0.5)


def box(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def cell(c, x0, y0, x1, y1, r=0.05, nucleus=0.0, villi=False, width=1.2):
    """An epithelial cell from the side. nucleus: the radius of its nucleus; villi: the brush on its top."""
    if villi:
        for x in np.arange(x0 + 0.06, x1 - 0.04, 0.05):
            c.segment((x, y1), (x, y1 + 0.07), color=MEMBRANE, width=1.6)
    c.rounded_rect(x0, y0, x1, y1, r, fill=CELL, color=MEMBRANE, width=width)
    if nucleus:
        at = ((x0 + x1) / 2, y0 + 0.36 * (y1 - y0))
        c.polygon(shape.place(shape.blob(nucleus, 1.25 * nucleus), at), fill=tint("dna", 0.7), color="dna", width=0.8)


def skin_v(c, x, y0, y1, wide=0.07):
    """A membrane seen from the side, upright, with its middle at `x`: two dark edges and a pale core."""
    box(c, x - wide / 2, y0, x + wide / 2, y1, fill=tint(MEMBRANE, 0.6), color=None)
    for s in (-1, 1):
        c.segment((x + s * wide / 2, y0), (x + s * wide / 2, y1), color=MEMBRANE, width=1.1)


def skin_h(c, y, x0, x1, wide=0.07):
    """A membrane seen from the side, level, with its middle at the height `y`."""
    box(c, x0, y - wide / 2, x1, y + wide / 2, fill=tint(MEMBRANE, 0.6), color=None)
    for s in (-1, 1):
        c.segment((x0, y + s * wide / 2), (x1, y + s * wide / 2), color=MEMBRANE, width=1.1)


def mat(c, x0, x1, y0, y1, step=0.09):
    """The basement membrane: a thin mat of crossed threads."""
    box(c, x0, y0, x1, y1, fill=tint(MATRIX, 0.75), color=None)
    h = y1 - y0
    for x in np.arange(x0 - h, x1, step):
        for a, b in (((x, y0), (x + h, y1)), ((x, y1), (x + h, y0))):
            lo, hi = max(x0, a[0]), min(x1, b[0])
            if hi > lo:
                f = [a[1] + (b[1] - a[1]) * (u - a[0]) / h for u in (lo, hi)]
                c.segment((lo, f[0]), (hi, f[1]), color=MATRIX, width=0.5)
    for y in (y0, y1):
        c.segment((x0, y), (x1, y), color=MATRIX, width=1.0)


def loop(c, at, way, long, high, color=KERATIN, width=1.5):
    """A cable that comes to the point `at` and turns back: a loop that opens in the direction `way` (-1 or 1)."""
    x, y = at
    t = np.linspace(-1, 1, 30)
    c.polyline(np.stack([x + way * long * t ** 2, y + high / 2 * t], axis=1), color=color, width=width)


def zip_seal(c, a, b, y0, y1):
    """The tight junction between the membranes at x = a and x = b: pairs of proteins that meet and leave no gap."""
    r = (b - a) / 4
    n = max(int((y1 - y0) / (2 * r)), 2)
    for y in y0 + r + np.arange(n) * 2 * r:
        for x in (a + r, b - r):
            c.circle((x, y), r, fill=tint(REACH, 0.35), color=REACH, width=0.7)


def rivet(c, a, b, y, reach=0.09, color=REACH):
    """A cadherin pair: a rod from each cell, that meet in the middle of the gap."""
    m = (a + b) / 2
    c.segment((a - reach, y), (m - 0.008, y), color=color, width=1.7)
    c.segment((m + 0.008, y), (b + reach, y), color=color, width=1.7)


def belt(c, a, b, y0, y1, n=3, bundle=0.3):
    """The adherens belt: cadherin pairs, a catenin bead at the inner end of each, and actin inside each cell."""
    for y in np.linspace(y0, y1, n):
        rivet(c, a, b, y, 0.07)
        for x, s in ((a - 0.1, -1), (b + 0.1, 1)):
            c.segment((x, y), (x + s * bundle, y), color=ACTIN, width=1.5)
            c.circle((x, y), 0.032, fill=tint(REACH, 0.6), color=REACH, width=0.7)


def button(c, a, b, y, high=0.24, n=3, long=0.3):
    """A desmosome: cadherin pairs with a dark line in the middle of the gap, a plaque inside each cell, and a keratin
    cable that loops through the plaque."""
    for u in np.linspace(y - high / 2 + 0.03, y + high / 2 - 0.03, n):
        rivet(c, a, b, u, 0.03)
    m = (a + b) / 2
    c.segment((m, y - high / 2), (m, y + high / 2), color="ink", width=1.0, dash="dotted")
    for x, s in ((a, -1), (b, 1)):
        loop(c, (x + s * 0.075, y), s, long, high * 0.85)
        box(c, min(x + s * 0.02, x + s * 0.075), y - high / 2, max(x + s * 0.02, x + s * 0.075), y + high / 2, fill=KERATIN, color=None)


def pore(c, a, b, y, high=0.17, past=0.08, molecule=0.032):
    """A gap junction: one tube through both membranes, open from the inside of one cell to the inside of the next."""
    for s in (-1, 1):
        lo, hi = sorted((y + s * high * 0.22, y + s * high / 2))
        box(c, a - past, lo, b + past, hi, fill=tint(PORE, 0.45), color=PORE, width=0.8)
    box(c, a - past, y - high * 0.22, b + past, y + high * 0.22, fill="white", color=None)
    if molecule:
        c.circle(((a + b) / 2, y), molecule, fill=tint(SMALL, 0.35), color=SMALL, width=0.7)


def integrin(c, x, y0, y1, wide=0.05, color=REACH, width=1.4):
    """An integrin: two legs through the membrane, from the height y1 inside the cell to its head at y0 in the mat."""
    head = y0 + 0.04
    for s in (-1, 1):
        c.segment((x + s * wide / 2, y1), (x + s * wide / 5, head), color=color, width=width)
    c.polygon(shape.place(shape.blob(0.045, 0.034), (x, head)), fill=tint(color, 0.4), color=color, width=0.8)


def foot(c, x, y_in, y0, high=0.05, cable=0.22):
    """A hemidesmosome: a plaque inside the cell, three integrins into the mat below, a keratin cable above."""
    loop_x = np.linspace(-1, 1, 24)
    c.polyline(np.stack([x + 0.09 * loop_x, y_in + high + cable * loop_x ** 2], axis=1), color=KERATIN, width=1.5)
    for u in (-0.07, 0, 0.07):
        integrin(c, x + u, y0, y_in, 0.03, width=1.1)
    box(c, x - 0.12, y_in, x + 0.12, y_in + high, fill=KERATIN, color=None)
