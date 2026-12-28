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
from bhb.figlib.bio import shape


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


def cargo_dot(c, at, r=0.045):
    """One piece of cargo, the protein the reader follows: a rust-red dot with a dark rim."""
    c.circle(at, r, fill=tint(CARGO, 0.25), color=CARGO, width=0.8)


def tag_flag(c, base, tip):
    """The address tag: a pink triangular flag on a short stalk, from `base` (on the cargo) to `tip`. A triangle, not
    a dot, so the tag is never told by its colour alone."""
    base, tip = np.asarray(base, float), np.asarray(tip, float)
    c.segment(base, tip, color=TAG, width=0.9)
    d = tip - base
    n = np.array([-d[1], d[0]])
    c.polygon([tip, tip - 0.6 * n - 0.3 * d, tip - 0.6 * d], fill=tint(TAG, 0.3), color=TAG, width=0.7)


def grain(c, at, r, core=True, load=False):
    """A secretory granule: an olive bag with a rust-red dense core (crystallised insulin). With `load` it is a young
    bag with loose cargo."""
    c.circle(at, r, fill=tint(GRAIN, 0.6), color=GRAIN, width=0.9)
    if core:
        c.circle(at, 0.7 * r, fill=tint(CARGO, 0.2), color=CARGO, width=0.6)
    elif load:
        for a in (90, 210, 330):
            t = np.radians(a)
            cargo_dot(c, (at[0] + 0.45 * r * np.cos(t), at[1] + 0.45 * r * np.sin(t)), 0.2 * r)


def vesicle(c, at, r=0.09):
    """A small transport vesicle: an olive ring that holds one piece of cargo."""
    c.circle(at, r, fill=tint(GRAIN, 0.7), color=GRAIN, width=0.9)
    cargo_dot(c, at, 0.45 * r)


def flow_arrow(c, pts, width=1.5, color=FLOW, **kw):
    """The flow of the pathway: one long smooth arrow in ink through the points."""
    c.path(shape.spline(np.asarray(pts, float)), color=color, width=width, arrow="->", **kw)


def sac(c, line, wide, color=ER, fill=None, width=0.9, swell=0.0):
    """A flat bag of membrane along `line`, with round ends that may swell. Gives the outline."""
    q = shape.resample(np.asarray(line, float), n=600)
    q = q[np.unique(np.concatenate([np.arange(0, 600, 8), np.arange(0, 40, 2), np.arange(561, 600, 2), [599]]))]
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    d = np.minimum(s, s[-1] - s)
    r = wide / 2 * (1 + swell * np.exp(-(d / (1.4 * wide)) ** 2))
    r = r * np.sqrt(np.maximum(1 - (1 - np.minimum(d / (wide / 2), 1)) ** 2, 0))
    n = shape.normals(q) * r[:, None]
    out = np.vstack([q + n, (q - n)[::-1]])
    c.polygon(out, fill=fill or tint(color, 0.72), color=color, width=width)
    return out


def ribosomes(c, line, away, r=0.022, step=0.075, start=0.08, faces=(1, -1)):
    """Small ribosomes along both faces of a sac: dots at the distance `away` from its middle line."""
    q = np.asarray(line, float)
    long = shape.length(q)
    k = max(int((long - 2 * start) / step), 2)
    at = shape.resample(q, step=0.01)
    n = shape.normals(at)
    pick = np.linspace(start / long, 1 - start / long, k) * (len(at) - 1)
    for i in pick.astype(int):
        for f in faces:
            c.circle(tuple(at[i] + f * away * n[i]), r, fill=tint(RIBO, 0.25), color=RIBO, width=0.4)


def folds(at, r0, step, n, a0, a1):
    """The middle line of one sheet folded round the nucleus: n arcs about `at` from the angle a0 to a1 (degrees),
    joined by turns at their ends."""
    at, out = np.asarray(at, float), []
    for k in range(n):
        r = r0 + k * step
        d = np.radians(np.linspace(a0, a1, 40)[:: 1 if k % 2 == 0 else -1])
        out.append(np.stack([at[0] + r * np.cos(d), at[1] + r * np.sin(d)], axis=1))
        if k < n - 1:
            end, way = d[-1], 1 if k % 2 == 0 else -1
            m = at + (r + step / 2) * np.array([np.cos(end), np.sin(end)])
            t = np.linspace(-np.pi / 2, np.pi / 2, 9)[1:-1]
            u, v = np.array([np.cos(end), np.sin(end)]), way * np.array([-np.sin(end), np.cos(end)])
            out.append(m + step / 2 * (np.outer(np.sin(t), u) + np.outer(np.cos(t), v)))
    return np.vstack(out)


def rough_er(c, at, r0, step, n, a0, a1, wide=0.055, r=0.02):
    """The rough endoplasmic reticulum near the nucleus at `at`: one folded sheet with ribosomes on its outer face."""
    line = folds(at, r0, step, n, a0, a1)
    sac(c, line, wide)
    ribosomes(c, line, wide / 2 + r, r=r, step=0.09)
    return line


def golgi(c, at, wide, high, n=5, angle=0.0, bow=0.12):
    """The Golgi apparatus: a stack of flat curved sacs in plum, the cis face below (turned by `angle` degrees). Gives
    the middle lines of the sacs, from cis to trans."""
    rows = []
    for k in range(n):
        half = wide / 2 * (1 - 0.05 * k)
        x = np.linspace(-half, half, 30)
        y = (k - (n - 1) / 2) * high / n + bow * (1 - (x / half) ** 2) - bow / 2
        line = shape.place(np.stack([x, y], axis=1), at, angle)
        sac(c, line, 0.55 * high / n, color=GOLGI, width=0.8, swell=0.35)
        rows.append(line)
    return rows


def nucleus(c, at, r, seed=1):
    """The nucleus: a blue disc with its double envelope and loose threads of chromatin."""
    c.circle(at, r, fill=tint(NUCLEUS, 0.82), color=NUCLEUS, width=0.8)
    c.circle(at, 0.93 * r, color=NUCLEUS, width=0.5)
    q = shape.thread(shape.place(shape.blob(0.78 * r, 0.78 * r, rough=0.0), at), np.random.RandomState(seed), 14 * r, 0.12 * r)
    c.polyline(shape.spline(q), color=tint(NUCLEUS, 0.35), width=0.8)


def big_ribosome(c, at, r=0.2):
    """A ribosome with its two parts: the large one below, where the new chain comes out, the small one above, and the
    messenger between the two."""
    x, y = at
    c.polygon(shape.place(shape.blob(0.8 * r, 0.42 * r, rough=0.05, rs=shape.rng("small")), (x, y + 0.72 * r)),
              fill=tint(RIBO, 0.35), color=RIBO, width=0.8)
    c.polygon(shape.place(shape.blob(r, 0.72 * r, rough=0.05, rs=shape.rng("large")), (x, y - 0.35 * r)),
              fill=tint(RIBO, 0.6), color=RIBO, width=0.8)


def lead(c, p, q):
    """A thin line from a name to its thing."""
    c.segment(p, q, color="muted", width=0.5)
