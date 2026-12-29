"""Helpers shared by the figures of G2, Chapter 2, "The double helix". One unit of a drawing is one inch on the page.

The coordinates of the DNA come from data/G2/b-dna-dodecamer: nanometres, the axis of the helix on z. In a side view the page x is the turned x of the data,
the page y is z, and the depth to the reader is minus the turned y. So a right-handed helix stays right-handed on the page."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))))
SETS = ("b-dna-dodecamer", "chargaff-ratios", "dna-melting-1962")      # the data sets of this chapter

BASE = {"A": "series1", "T": "series2", "G": "series3", "C": "series4"}
PAIR = {"A": "T", "T": "A", "G": "C", "C": "G"}
STRAND = (tint("muted", 0.0), tint("muted", 0.45))          # the two strands: two shades of grey-blue
GREY = tint("muted", 0.45)
PALE = tint("muted", 0.72)
FAINT = tint("muted", 0.88)
SIX = ("N1", "C2", "N3", "C4", "C5", "C6")
FIVE = ("C4", "C5", "N7", "C8", "N9")


def fill(b, k=0.5):
    return tint(BASE[b], k)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c, width=None, height=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda *_: (2.54, 2.54)
    if width:
        c.view(0, width, 0, height)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def rows(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def dodecamer():
    """({number: {atom: place in nm}}, {number: base}) for the 24 nucleotides: 1 to 12 and 13 to 24."""
    at, seq = {}, {}
    for r in rows("b-dna-dodecamer", "atoms.csv"):
        n = int(r["number"])
        at.setdefault(n, {})[r["atom"]] = np.array([float(r[k]) for k in ("x_nm", "y_nm", "z_nm")])
        seq[n] = r["base"]
    assert "".join(seq[i] for i in range(1, 13)) == "CGCGAATTCGCG" and len(seq) == 24
    assert all(PAIR[seq[i]] == seq[25 - i] for i in range(1, 13))
    return at, seq


def side(deg):
    """The turn of a side view: page x, page y, depth to the reader."""
    t = math.radians(deg)
    return np.array([[math.cos(t), -math.sin(t), 0], [0, 0, 1], [-math.sin(t), -math.cos(t), 0]])


assert abs(np.linalg.det(side(20)) - 1) < 1e-9


def smooth(pts, n=12):
    """A Catmull-Rom curve through points in space."""
    p = np.asarray(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-2]])


def tube_items(line, color, width, casing=1.3, cut=4):
    """Depth and drawing for pieces of a thick line in space (page inches)."""
    pts, out = np.asarray(line, float), []
    for i in range(0, len(pts) - 1, cut):
        q, inner = pts[max(i - 1, 0):i + cut + 2], pts[i:i + cut + 1]

        def draw(c, q=q, inner=inner):
            if casing:
                c.path(inner[:, :2], color="white", width=width + 2 * casing)
            c.path(q[:, :2], color=color, width=width)
        out.append((q[:, 2].mean(), draw))
    return out


def paint(c, items):
    for _, draw in sorted(items, key=lambda t: t[0]):
        draw(c)


def rings(atoms):
    return [SIX, FIVE] if "N9" in atoms else [SIX]


def helix_items(turn, s, at, width=4.5, stroke=2.2, k=0.35, only=range(1, 25)):
    """1BNA from the side: two tubes through the phosphorus atoms and the plates of the bases."""
    xyz, seq = dodecamer()
    m, a0 = side(turn), np.array([at[0], at[1], 0.0])

    def put(p):
        return a0 + s * (np.asarray(p) @ m.T)
    out = []
    for j, ids in enumerate((range(1, 13), range(13, 25))):
        line = [xyz[ids[0]]["O5'"]] + [xyz[i]["P"] for i in ids if "P" in xyz[i]] + [xyz[ids[-1]]["O3'"]]
        out += tube_items(put(smooth(line)), STRAND[j], width)
    for n in only:
        x, b = xyz[n], seq[n]
        root = x["N9"] if "N9" in x else x["N1"]
        out += tube_items(np.array([put(x["C4'"]), put(x["C1'"]), put(root)]), GREY, 1.5, 0.5, cut=2)
        for r in rings(x):
            q = put(np.array([x[a] for a in r]))

            def draw(c, q=q, b=b):
                c.path(q[:, :2], closed=True, fill=fill(b, k), color=fill(b, k), width=stroke)
            out.append((q[:, 2].mean(), draw))
    return out, put


def flat_pair(n, flip=False, full=False):
    """Pair n of 1BNA laid flat: {atom: (x, y)} of both bases in nm, with full=True of both nucleotides. The C1' atoms lie level, the major groove is above."""
    xyz, seq = dodecamer()
    a, b = xyz[n], xyz[25 - n]
    back = ("P", "O1P", "O2P", "OP1", "OP2")
    keep = [[k for k in x if not k.endswith("'") and k not in back] + ["C1'"] for x in (a, b)]
    pts = np.array([a[k] for k in keep[0]] + [b[k] for k in keep[1]])
    _, _, v = np.linalg.svd(pts - pts.mean(axis=0))
    nz = v[2]
    ex = b["C1'"] - a["C1'"]
    ex = ex - nz * (ex @ nz)
    ex /= np.linalg.norm(ex)
    ey = np.cross(nz, ex)
    pur = a if "N7" in a else b
    if (pur["N7"] - a["C1'"]) @ ey < 0:
        ey = -ey
    if flip:
        ex = -ex
    o = (a["C1'"] + b["C1'"]) / 2
    if full:
        keep = [list(a), list(b)]
    f = [{k: np.array([(x[k] - o) @ ex, (x[k] - o) @ ey]) for k in ks} for x, ks in zip((a, b), keep, strict=True)]
    return (f[0], seq[n]), (f[1], seq[25 - n])


def bonds(at, cut=0.165):
    ks = list(at)
    return [(p, q) for i, p in enumerate(ks) for q in ks[i + 1:] if np.linalg.norm(at[p] - at[q]) < cut]


def block(c, x0, y, b, width, h=0.13, pos=1, letter=True):
    """A base as a bar from x0 in the direction pos, with its letter."""
    x1 = x0 + pos * width
    c.path([(x0, y - h / 2), (x1, y - h / 2), (x1, y + h / 2), (x0, y + h / 2)], closed=True, fill=fill(b), color=tint(BASE[b], 0.1), width=0.6)
    if letter:
        c.text(((x0 + x1) / 2, y), r"\strut " + b, pos="center")


PUR, PYR = 0.56, 0.44           # the share of a pair that a purine and a pyrimidine take


def part(b):
    return PUR if b in "AG" else PYR


def rung(c, x, y, top, wide=0.6, h=0.12, letter=True, gap=0.02):
    """A pair that lies across the page: the first base on the left."""
    a = part(top) * wide
    block(c, x, y, top, a - gap / 2, h, 1, letter)
    block(c, x + wide, y, PAIR[top], wide - a - gap / 2, h, -1, letter)


def frame(c, x0, y0, wide, high, xlim, ylim, xticks, yticks, xlabel="", ylabel="", fx=float, fy=float, xnames=None, ynames=None):
    """A chart in inches: axes, ticks and names. Gives back at(x, y), the place on the page of a pair of data."""
    a, b, lo, hi = fx(xlim[0]), fx(xlim[1]), fy(ylim[0]), fy(ylim[1])

    def at(x, y):
        return np.array([x0 + wide * (fx(x) - a) / (b - a), y0 + high * (fy(y) - lo) / (hi - lo)])
    c.arrow((x0, y0), (x0 + wide + 0.08, y0), width=0.8)
    c.arrow((x0, y0), (x0, y0 + high + 0.08), width=0.8)
    for i, x in enumerate(xticks):
        c.tick(at(x, ylim[0]), (0, 1))
        c.text((at(x, ylim[0])[0], y0 - 0.13), xnames[i] if xnames else f"${x:g}$", pos="center")
    for i, y in enumerate(yticks):
        c.tick(at(xlim[0], y), (1, 0))
        c.text((x0 - 0.06, at(xlim[0], y)[1]), ynames[i] if ynames else f"${y:g}$", pos="left")
    if xlabel:
        say(c, x0 + wide / 2, y0 - 0.36, xlabel)
    if ylabel:
        say(c, x0 - 0.32, y0 + high + 0.22, ylabel, "right")
    return at
