"""Helpers of the figures of G2, Chapter 15, "Molecules and evolution". One unit of a drawing is one inch on the page.

DNA is blue, RNA orange and protein plum, as in the whole kit. An exon is a filled box, an intron a thin line. A base always
has its letter and the colour of its kind."""

import csv
import math
from pathlib import Path

import numpy as np
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
CELL = tint("wall", 0.62)
WATER = tint("water", 0.86)
PROT = tint("protein", 0.72)
DNA1, DNA2 = tint("dna", 0.10), tint("dna", 0.50)
BASE = {"A": tint("series1", 0.5), "U": tint("series2", 0.5), "G": tint("series3", 0.5), "C": tint("series4", 0.5)}
DATA = Path(__file__).resolve().parents[2] / "data" / "G2"


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c, wide, high):
    c.view(0, wide, 0, high)
    c.scale_for = lambda *a: (2.54, 2.54)


def rows(folder, name):
    with open(DATA / folder / "extract" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fasta(folder, name):
    out = []
    for ln in open(DATA / folder / "extract" / name, encoding="utf-8"):
        if ln[0] == ">":
            out.append([ln[1:].strip(), ""])
        else:
            out[-1][1] += ln.strip()
    return out


def shares():
    """The table of 1977 as a full square of 13 rows; the diagonal is 1."""
    t = [[1.0] * 13 for _ in range(13)]
    for i, r in enumerate(rows("small-subunit-rna", "sab-1977.csv")):
        for j in range(13):
            if i != j:
                t[i][j] = float(r[str(j + 1)])
    return t


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def line(c, *pts, color="ink", width=1.0, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.5)


def oval(x, y, a, b=0.0, n=48, angle=0.0, power=2.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n, power=power), (x, y), angle)


def rod_cell(c, x, y, long, wide, fill=CELL, width=0.9, angle=0.0):
    c.path(sh.place(sh.capsule(long, wide, 60), (x, y), angle), closed=True, fill=fill, color="ink", width=width)


def dna(c, x0, x1, y, gap=0.055, width=1.6):
    """Two strands side by side, the coding strand above."""
    c.path([(x0, y + gap / 2), (x1, y + gap / 2)], color=DNA1, width=width)
    c.path([(x0, y - gap / 2), (x1, y - gap / 2)], color=DNA2, width=width)


def twist(c, pts, amp=0.05, pitch=0.24, width=1.4, new=False):
    """A double strand that winds to the right along a smooth line. new=True draws the second strand in the accent colour."""
    q = sh.resample(sh.spline(np.array(pts, float), 16), n=max(24, int(sh.length(sh.spline(np.array(pts, float), 16)) / 0.012)))
    nrm = sh.normals(q)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    t = 2 * math.pi * s / pitch
    one = q + nrm * (amp * np.cos(t))[:, None]
    two = q + nrm * (amp * np.cos(t + 2.4))[:, None]
    pale = "accent" if new else DNA2
    c.spline(two, color=pale, width=width, cap="round")
    c.spline(one, color="white", width=width + 1.0)
    c.spline(one, color=DNA1, width=width, cap="round")
    f = np.sin(t + 2.4) > 0
    run = []
    for k in range(len(q)):
        if f[k]:
            run.append(two[k])
        if (not f[k] or k == len(q) - 1) and run:
            if len(run) > 4:
                c.spline(np.array(run), color="white", width=width + 1.0)
                c.spline(np.array(run), color=pale, width=width, cap="round")
            run = []


def ribosome(c, x, y, s=1.0):
    """A ribosome on a message at the height y: the large part above, the small part below."""
    t = np.linspace(0, 2 * math.pi, 40, endpoint=False)
    big = np.stack([0.36 * np.cos(t) * (1 + 0.05 * np.cos(3 * t)), 0.27 * np.sin(t) * (1 + 0.05 * np.sin(2 * t))], axis=1)
    small = np.stack([0.31 * np.cos(t), 0.13 * np.sin(t) * (1 + 0.1 * np.cos(2 * t))], axis=1)
    big[:, 1] = np.maximum(big[:, 1], -0.22)
    c.spline(np.array([x, y - 0.11 * s]) + s * small, closed=True, fill=tint("rna", 0.62), color="ink", width=0.8)
    c.spline(np.array([x, y + 0.24 * s]) + s * big, closed=True, fill=tint("rna", 0.78), color="ink", width=0.8)


def trna(c, x, y, h=0.8, wide=0.34, width=4.2, load=None):
    """A tRNA as an L that stands on its anticodon at (x, y). Its other tip points right and holds the amino acid `load`."""
    u = h * 0.86
    pts = [(x, y), (x, y + u - 0.09), (x + 0.09, y + u), (x + wide, y + u)]
    c.path(pts, color="rna", width=width + 1.6)
    c.path(pts, color=tint("rna", 0.55), width=width)
    for k in (-1, 0, 1):
        c.path([(x + 0.045 * k, y - 0.01), (x + 0.045 * k, y - 0.08)], color="rna", width=1.3)
    q = np.array([x + wide + 0.12, y + u])
    c.path([pts[-1], q], color="rna", width=1.2)
    if load:
        c.circle(q, 0.075, n=28, fill=load, color="protein", width=0.8)
    return q


def snake(x0, x1, y, n, per, drop, r_turn=True):
    """The places of n beads on a line that runs to and fro between x0 and x1, with `per` beads in each run."""
    step = (x1 - x0) / (per - 1)
    out = []
    for k in range(n):
        j, i = divmod(k, per)
        out.append((x0 + i * step if j % 2 == 0 else x1 - i * step, y - j * drop))
    return np.array(out)


def chain(c, pts, marks, r=0.032, big=0.046, fill="accent", back=PROT):
    c.path(pts, color="protein", width=0.8)
    for k, p in enumerate(pts):
        if k + 1 not in marks:
            c.circle(p, r, n=16, fill=back, color="protein", width=0.5)
    for k in marks:
        c.circle(pts[k - 1], big, n=28, fill=fill, color="ink", width=0.8)


def spots(seed=3, n=40):
    """Places of spots on a film in the unit square: two wings that open upwards, as the words of one, two, three U lie."""
    rs = sh.rng("film", seed)
    out = []
    while len(out) < n:
        a, b = rs.uniform(0.05, 0.95), rs.uniform(0.06, 0.94)
        if abs(a - 0.5) * 1.5 + 0.10 < b + 0.12 and b < 0.98 - 0.35 * (1 - abs(a - 0.5) * 2) * 0.9 and all(math.hypot(a - p, b - q) > 0.095 for p, q, _ in out):
            out.append((a, b, rs.uniform(0.6, 1.25)))
    return out


def scissors(c, x, y, s=0.16):
    for m in (-1, 1):
        c.path([(x - m * 0.30 * s, y + 0.1 * s), (x + m * 0.24 * s, y - 1.0 * s)], color="ink", width=1.1)
        c.circle((x - m * 0.42 * s, y + 0.36 * s), 0.24 * s, n=24, fill="white", color="ink", width=1.0)


def joins(t):
    """The tree of joining by average likeness from a square table: a list of (left, right, S, size), the tips are 0 to 12."""
    group = {k: [k] for k in range(len(t))}
    out, new = [], len(t)
    while len(group) > 1:
        ks = sorted(group)
        s, a, b = max((sum(t[i][j] for i in group[p] for j in group[q]) / len(group[p]) / len(group[q]), -p, -q) for p in ks for q in ks if p < q)
        a, b = -a, -b
        group[new] = group.pop(a) + group.pop(b)
        out.append((a, b, s, new))
        new += 1
    return out
