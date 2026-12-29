"""Helpers of the figures of M1, Chapter 15. One unit of a canvas is one inch on paper (call inch(c) first), but for the
panels with a ribbon, where the unit is the micrometre.

load, fit and by_number read the coordinates of data/M1/enzyme-switches; outline makes the silhouette of a chain from
its alpha carbons. Enzymes are plum, the part of a zymogen that is cut off and the regulatory chains are orange
(series2), substrates and products blue (series1), and a phosphate group is a disc marked P in the colour of energy."""

import csv
import math
import os

import contourpy
import numpy as np
from bhb.figlib import BACK, FILL, MAIN, MARK, Canvas, tint

ENZ, SUB, PRO, P_DISC = "protein", "series1", "series2", "energy"
PLUS, MINUS = tint("series3", 0.5), tint("series4", 0.5)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "enzyme-switches", "extract")
A = 1e-4  # micrometres in an angstrom: the unit of a panel with a ribbon


def inch(c, k=1.0):
    """Fix the scale of the canvas: one unit is one inch, or k inches where a strip has to fit the line."""
    c.scale_for = lambda width, height: (2.54 * k, 2.54 * k)
    return c


class Part(Canvas):
    """A part of a canvas with its own origin (and scale s): the point p of the part lies at `at` + s p."""

    def __init__(self, c, at=(0.0, 0.0), s=1.0):
        super().__init__()
        self.base, self.at, self.s, self.items = c, np.asarray(at, float), s, c.items

    def P(self, p):
        return self.base.P(self.at + np.asarray(p, float) * self.s)

    def circle(self, c, r, **kw):
        return self.base.circle(self.at + self.s * np.asarray(c, float), r * self.s, **kw)

    def arc(self, c, r, a0, a1, **kw):
        return self.base.arc(self.at + self.s * np.asarray(c, float), r * self.s, a0, a1, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        (x, y), s = self.at, self.s
        return self.base.rounded_rect(x + s * x0, y + s * y0, x + s * x1, y + s * y1, r * s, **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.07, **kw):
    """A box with round corners."""
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or tint("ink", 0.96), color=color, width=width, **{"layer": BACK, **kw})


def chapter_map(c, stops, width=5.1, r=0.34, last="protein", gap=0.07, drop=0.0):
    """The stops of a chapter in one row: a round picture for each, an arrow to the next one, and the title under it.
    A stop is (title, icon) or (title, icon, colour); icon(part, colour) draws in inches in the round of radius r. The
    last stop has the colour `last`, and stands `drop` inches lower."""
    pitch = width / len(stops)
    r = min(r, pitch / 2 - 0.07)
    for i, (title, icon, *own) in enumerate(stops):
        end = i == len(stops) - 1
        x, y, y0 = i * pitch, -drop if end else 0.0, 0.0
        color = own[0] if own else last if end else "ink"
        c.circle((x, y), r, color=color, width=1.0)
        icon(Part(c, (x, y)), color)
        if i:
            d = np.array([pitch, y - y0]) / math.hypot(pitch, y - y0)
            c.arrow(
                np.array([x - pitch, y0]) + (r + 0.03) * d, np.array([x, y]) - (r + 0.03) * d, color="muted", width=0.9
            )
        lines(c, (x, y - r - gap), title, pos="below", gap=0)


def load(entry):
    """The atoms and the chains of an entry: {(chain, number, atom): place}, and the chains as ribbon() takes them."""
    atoms, chains = {}, {}
    with open(os.path.join(DATA, "atoms.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["entry"] == entry:
                atoms[r["chain"], int(r["number"]), r["atom"]] = np.array([float(r[k]) for k in "xyz"])
    with open(os.path.join(DATA, "chains.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["entry"] == entry:
                ch = chains.setdefault(r["chain"], {"name": r["chain"], "first": int(r["number"]), "kind": "",
                                                    "numbers": [], "ca": [], "co": []})
                ch["numbers"].append(int(r["number"]))
                ch["kind"] += r["kind"]
                ch["ca"].append([float(r[k]) for k in "xyz"])
                if r["u"]:
                    ch["co"].append([float(r[k]) for k in "uvw"])
    return atoms, list(chains.values())


def facing(middle, front, up):
    """The turn that puts `front` towards the reader as seen from `middle`, and `up` upwards on the page."""
    z = np.asarray(front, float) - middle
    z /= np.linalg.norm(z)
    y = np.asarray(up, float) - (np.asarray(up, float) @ z) * z
    y /= np.linalg.norm(y)
    return np.stack([np.cross(y, z), y, z])


def fit(p, q):
    """The turn r and the shift t that lay the points p on the points q: q is near p @ r.T + t."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    a, b = p.mean(axis=0), q.mean(axis=0)
    u, _, vt = np.linalg.svd((p - a).T @ (q - b))
    d = np.diag([1.0, 1.0, np.sign(np.linalg.det(vt.T @ u.T))])
    r = vt.T @ d @ u.T
    return r, b - r @ a


def by_number(ch):
    """The alpha carbons of a chain with their numbers: {number: place}."""
    return {n: np.array(p) for n, p in zip(ch["numbers"], ch["ca"], strict=True)}


def outline(points, sigma=3.0, level=0.42, step=0.8):
    """The silhouette of a chain on the page, from its alpha carbons (N x 2, in angstrom): a list of closed lines."""
    p = np.asarray(points, float)[:, :2]
    lo, hi = p.min(axis=0) - 12, p.max(axis=0) + 12
    x, y = np.arange(lo[0], hi[0], step), np.arange(lo[1], hi[1], step)
    f = np.zeros((len(y), len(x)))
    for a, b in p:
        f += np.outer(np.exp(-((y - b) ** 2) / (2 * sigma**2)), np.exp(-((x - a) ** 2) / (2 * sigma**2)))
    got = contourpy.contour_generator(x, y, f).lines(level)
    return [g[::3] for g in got if len(g) > 60]


def phosphate(c, p, r=0.085):
    """A phosphate group as a disc with its letter."""
    c.circle(p, r, fill=tint(P_DISC, 0.45), color="ink", width=0.7, layer=MARK)
    c.label(p, r"\mathrm{P}", pos="center")


def sign(c, p, word, r=0.075):
    """A charge as a round chip: "+" on the colour of a positive side chain, "-" on that of a negative one."""
    c.circle(p, r, fill=PLUS if word == "+" else MINUS, color="ink", width=0.6, layer=MARK)
    c.label(p, word, pos="center")


def body(c, at, w=1.0, h=0.8, cleft=0.22, k=0.7, layer=FILL, depth=0.36):
    """An enzyme as a round body with a cleft in its top. w and h are its size, cleft is the half width of the cleft,
    depth its depth, k how pale it is."""
    x, y = at
    a, d = cleft / w, depth / h
    pts = [(-0.50, 0.05), (-0.45, 0.36), (-0.32, 0.50), (-a, 0.45), (-0.8 * a, 0.44 - 0.75 * d), (0.0, 0.44 - d),
           (0.8 * a, 0.44 - 0.75 * d), (a, 0.45), (0.32, 0.50), (0.45, 0.36), (0.50, 0.05), (0.38, -0.38), (0.0, -0.50),
           (-0.38, -0.38)]
    c.spline([(x + w * p, y + h * q) for p, q in pts], closed=True, color=ENZ, width=0.9, fill=tint(ENZ, k),
             layer=layer)
