"""Helpers shared by the figures of M1, Chapter 1, "Proteins do most of the work". The parts of the library are drawn at true size in
micrometres; Zoom puts them on a drawing in inches at one scale for a whole figure."""

import csv
import math
import os

import numpy as np

from bhb.figlib import bio, mol, tint
from bhb.figlib.bio import shape as sh

CODE = "M1"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1")
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
A = 1e-4  # 0.1 nm in micrometres
OILY, POLAR, PLUS, MINUS = (tint(f"series{k}", 0.5) for k in (1, 2, 3, 4))
KIND = {**dict.fromkeys("AGVLIMPFW", "oily"), **dict.fromkeys("STCNQYH", "polar"), **dict.fromkeys("KR", "plus"), **dict.fromkeys("DE", "minus")}
COLOUR = {"oily": OILY, "polar": POLAR, "plus": PLUS, "minus": MINUS}


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def rows(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def chain_path(protein):
    """The dict that mol.ribbon draws, from the extract amylase-and-keratin."""
    out = {}
    for r in rows("amylase-and-keratin", "paths.csv"):
        if r["protein"] == protein and r["kind"] != "R":
            ch = out.setdefault(r["chain"], {"name": r["chain"], "first": int(r["residue"]), "kind": "", "ca": [], "co": []})
            ch["kind"] += r["kind"]
            ch["ca"].append([float(r[k]) for k in ("x", "y", "z")])
            ch["co"].append([float(r[k]) for k in ("ox", "oy", "oz")])
    return {"title": protein, "source": "", "small": [], "chains": list(out.values())}


def silhouette(protein, reach=4.2):
    """The outline of a protein of the extract in 0.1 nm: a ball round each alpha carbon, seen from the front."""
    ca = [p for ch in chain_path(protein)["chains"] for p in ch["ca"]]
    return sh.union([oval(p[0], p[1], reach, n=16) for p in ca], grain=0.8, blend=2.2)


class Inch:
    """A canvas whose units are micrometres, used in inches: s micrometres are one inch. All positional numbers are lengths."""

    def __init__(self, c, s):
        self.c, self.s = c, s

    def __getattr__(self, name):
        def call(*args, **kw):
            return getattr(self.c, name)(*[a if isinstance(a, str) else np.asarray(a, float) * self.s for a in args], **kw)
        return call


def nm(s):
    """Inches for one nanometre at the scale s."""
    return 1e-3 / s


def protein(c, name, x, y, angle=0.0, k=0.55, level=2):
    """A protein of the library, or amylase or keratin of the extract, as an outline with its middle at (x, y) inches."""
    at = (x * c.s, y * c.s)
    if name in ("amylase", "keratin"):
        q = sh.place(silhouette(name) * A, at, angle)
        c.c.polygon(q, fill=tint("protein", k), color="protein", width=0.6)
        return q / c.s
    return mol.protein(c.c, name, at=at, angle=angle, level=level).outline / c.s


def ribbon(c, name, x, y, angle=0.0, **kw):
    d = chain_path(name) if name in ("amylase", "keratin") else name
    return mol.ribbon(c.c, d, at=(x * c.s, y * c.s), angle=angle, **kw)


def bar(c, x, y, long, words):
    """A scale bar of `long` micrometres with its middle at (x, y) inches and its words below."""
    h = long / c.s / 2
    c.path([(x - h, y), (x + h, y)], color="ink", width=1.8)
    say(c, x, y - 0.13, words)


def rings():
    """The six rings of the bound molecule in amylase, in 0.1 nm: four before the place of the cut and two after it."""
    return np.array([[float(r[k]) for k in ("x", "y", "z")] for r in rows("amylase-and-keratin", "paths.csv") if r["kind"] == "R"])


def balls(c, x, y, reach=3.1, near=0.86, far=0.30, angle=0.0, name="amylase"):
    """Amylase or keratin from the front as one ball for each amino acid, pale where the ball is near and dark where it is far back. The second chain is darker. Balls that lie wholly behind others are left out."""
    chains = chain_path(name)["chains"]
    ca = np.array([p for ch in chains for p in ch["ca"]])
    dark = np.concatenate([[0.30 * k] * len(ch["ca"]) for k, ch in enumerate(chains)])
    order = np.argsort(ca[:, 2])
    lo, hi = ca[:, 2].min(), ca[:, 2].max()
    mid = np.zeros(2) if name == "amylase" else (ca[:, :2].min(axis=0) + ca[:, :2].max(axis=0)) / 2
    q = sh.place((ca[:, :2] - mid) * A, (x * c.s, y * c.s), angle)
    spots = np.array([(u * math.cos(t), u * math.sin(t)) for u in (0, 0.5, 0.98) for t in np.linspace(0, 2 * math.pi, 17)[:16]]) * reach
    for m, i in enumerate(order):
        front = ca[order[m + 1:], :2]
        if len(front) and np.all(np.min(np.linalg.norm((ca[i, :2] + spots)[:, None, :] - front[None], axis=2), axis=1) < reach):
            continue
        t = (ca[i, 2] - lo) / (hi - lo)
        c.c.circle(q[i], reach * A, n=24, fill=tint("protein", max(0.12, far + (near - far) * t - dark[i])), color=tint("protein", 0.25), width=0.35)
    return q / c.s


HEX = np.array([(math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))) for k in range(6)])


def sugars(c, pts, r=0.075, width=2.0, color="series1"):
    """A chain of sugar rings through the points `pts` in inches: a line and a six-sided ring at each point."""
    pts = np.asarray(pts, float)
    c.path(pts, color=color, width=width)
    for p in pts:
        c.polygon(HEX * r + p, fill=tint(color, 0.80), color=color, width=1.1)
