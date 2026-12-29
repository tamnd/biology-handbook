"""Helpers shared by the figures of M1, Chapter 6, "The sequence holds the fold". One unit of a drawing is one inch on the page.

native() gives the chain of ribonuclease A from the coordinates of Protein Data Bank entry 7RSA (data/M1/ribonuclease-fold).
BEADS is a made-up chain of 19 beads with seven oily ones: folded on a hexagon it hides all seven, and it is drawn with
the same order of beads when it is open. In the whole chapter a filled bead is an oily side chain, an open bead is one
that water holds, and a bar between two parts of a chain is a disulfide bridge."""

import csv
import importlib
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "M1"
mp = importlib.import_module("bhb.figlib.mol.protein")
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M1", "ribonuclease-fold", "extract")
GREY = "muted"
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
OILY, POLAR, PLUS, MINUS = (tint(f"series{k}", 0.5) for k in (1, 2, 3, 4))
BRIDGES = [(26, 84), (40, 95), (58, 110), (65, 72)]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


# ------------------------------------------------------------------------------------------------ data
def rows(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def native():
    """The chain {residue: {atom: place in angstroms}}, the letters and the kind (H, E, C) of ribonuclease A, entry 7RSA."""
    chain, letter, kind = {}, {}, {}
    for r in rows("atoms.csv"):
        n = int(r["residue"])
        chain.setdefault(n, {})[r["atom"]] = 10 * np.array([float(r[k]) for k in ("x_nm", "y_nm", "z_nm")])
        letter[n], kind[n] = r["letter"], r["kind"]
    return chain, letter, kind


def exposure():
    return [(int(r["residue"]), r["letter"], r["group"], float(r["exposed"])) for r in rows("exposure.csv")]


# ------------------------------------------------------------------------------------------------ views
def frame(x, up):
    """A view: page x runs along x, page y as near to `up` as it can, and the third row looks at the reader."""
    ex = unit(x)
    ey = unit(np.asarray(up) - np.dot(up, ex) * ex)
    return np.array([ex, ey, np.cross(ex, ey)])


def spin(rot, about, deg):
    """Turn a view about its own axis 0 (page x), 1 (page y) or 2 (the line of sight)."""
    t = math.radians(deg)
    i, j = [(1, 2), (2, 0), (0, 1)][about]
    m = np.eye(3)
    m[i, i] = m[j, j] = math.cos(t)
    m[i, j], m[j, i] = -math.sin(t), math.sin(t)
    return m @ rot


class View:
    """Places in space put on the page: at is the place of `centre` on the page, s is inches for one angstrom."""

    def __init__(self, c, rot, centre, at, s):
        self.c, self.rot, self.centre, self.at, self.s = c, np.asarray(rot), np.asarray(centre, float), np.asarray(at, float), s
        assert abs(np.linalg.det(self.rot) - 1) < 1e-6, "a view must not mirror the chain"

    def __call__(self, p):
        q = self.rot @ (np.asarray(p, float) - self.centre)
        return self.at + self.s * q[:2]

    def depth(self, p):
        return float(self.rot[2] @ (np.asarray(p, float) - self.centre))


def ribbon(v, chain, kind, color="muted", hot=None, ids=None, k0=0.30):
    """The course of a chain. kind is {number: letter}. hot(kind letter, number) gives True for a part in the accent. It gives back the
    place on the page of each residue on the drawn course."""
    course = []
    ids = list(ids or sorted(chain))
    ca = np.array([chain[i]["CA"] for i in ids]) @ v.rot.T
    co = np.array([unit(chain[i]["O"] - chain[i]["C"]) for i in ids]) @ v.rot.T
    kinds = "".join("C" if {kind[i], kind.get(i - 1)} == {"H", "E"} else kind[i] for i in ids)     # a tube joins a helix to a strand
    off = v.rot @ v.centre
    near, far = ca[:, 2].max(), ca[:, 2].min()

    def put(q):
        return v.at + v.s * (np.asarray(q)[:, :2] - off[:2])

    def nearest(q):
        return ids[int(np.argmin(np.linalg.norm(ca - q, axis=1)))]

    for z, (body, edges), side, _ in sorted(mp._bands(ca, co, kinds, 0.0), key=lambda t: t[0]):
        mid = body.mean(axis=0)
        course.append(mid)
        n = nearest(mid)
        fam = "accent" if hot and side != 0 and hot(kind[n], n) else color
        k = min(0.88, k0 + (0.18 if side < 0 else 0.0) + 0.24 * (near - z) / max(near - far, 12.0))
        if side == 0:
            p = put(mp._longer(body[:, :2], 0.25))
            v.c.path(p, color=tint(color, 0.0), width=3.0 * v.s / 0.06)
            v.c.path(p, color=tint(color, min(0.85, k + 0.15)), width=1.9 * v.s / 0.06)
            continue
        v.c.path(put(body), closed=True, fill=tint(fam, k), color=tint(fam, k), width=0.3)
        for e in edges:
            v.c.path(put(e), color=tint(fam, 0.0), width=0.6)
    course = np.array(course)
    return {i: put(course[[int(np.argmin(np.linalg.norm(course - q, axis=1)))]])[0] for i, q in zip(ids, ca, strict=True)}


# the standard view of ribonuclease A in this chapter
def looking(chain):
    ca = np.array([chain[i]["CA"] for i in sorted(chain)])
    mid = ca.mean(axis=0)
    _, _, vt = np.linalg.svd(ca - mid)
    if np.linalg.det(vt) < 0:
        vt[2] *= -1
    return vt, mid


def trace(v, chain, color=GREY, width=2.2, passes=1):
    """The course of the chain as one line, with a white rim so that crossings read as over and under."""
    ca = np.array([chain[i]["CA"] for i in sorted(chain)])
    for _ in range(passes):
        ca[1:-1] = (ca[:-2] + 2 * ca[1:-1] + ca[2:]) / 4
    fine = sh.spline(np.array([v(p) for p in ca]), 6)
    dep = np.interp(np.linspace(0, len(ca) - 1, len(fine)), np.arange(len(ca)), [v.depth(p) for p in ca])
    parts = [(dep[k:k + 13].mean(), fine[k:k + 14]) for k in range(0, len(fine) - 1, 12)]
    near, far = max(p[0] for p in parts), min(p[0] for p in parts)
    for z, p in sorted(parts, key=lambda t: t[0]):
        k = 0.55 * (near - z) / (near - far)
        v.c.path(p, color="white", width=width + 2.0)
        v.c.path(p, color=tint(color, k), width=width)
    return {i: v(q) for i, q in zip(sorted(chain), ca, strict=True)}


def bridge(c, p, q, color="accent", width=2.0, dot=0.045):
    """A disulfide bridge between two places of a chain."""
    c.path([p, q], color="white", width=width + 1.8)
    c.path([p, q], color=color, width=width)
    for e in (p, q):
        c.circle(e, dot, fill=color, color="white", width=0.5)


# ------------------------------------------------------------------------------------------------ the chain of 19 beads
SQ = math.sqrt(3) / 2
# a walk over all 19 places of a hexagon: (column, row) in a hexagonal grid, with the seven inner places marked by their distance
WALK = [(-2, 0), (-1, 0), (0, 0), (0, -1), (-1, -1), (0, -2), (1, -2), (2, -2), (1, -1), (2, -1), (2, 0), (1, 0), (1, 1), (0, 1), (0, 2), (-1, 2), (-2, 2), (-2, 1), (-1, 1)]


def hexagon(at, s, walk=WALK):
    """The 19 places of the folded chain (or of another walk on the lattice) with s inches from bead to bead."""
    return np.array([[at[0] + s * (a + b / 2), at[1] + s * SQ * b] for a, b in walk])


INNER = [max(abs(a), abs(b), abs(a + b)) <= 1 for a, b in WALK]


def beads(c, pts, r, oily=OILY, rim="series1", width=1.6, line="ink", other="white"):
    """The chain through the places pts: oily beads are filled, the others are open."""
    c.path(list(pts), color=line, width=width)
    for p, inner in zip(pts, INNER, strict=True):
        c.circle(p, r, fill=oily if inner else other, color=rim if inner else line, width=0.9)


def wander(at, s, seed, n=19, bend=1.0, box=(9.0, 3.4), gap=0.98):
    """An open chain: n places with s inches between neighbours that do not touch each other, inside a box of beads."""
    rs = np.random.RandomState(seed)
    for _ in range(40000):
        p, a = [np.array([0.0, 0.0])], rs.uniform(0, 6.28)
        for _k in range(n - 1):
            for _t in range(12):
                b = a + rs.uniform(-bend, bend)
                q = p[-1] + [math.cos(b), math.sin(b)]
                if all(np.hypot(*(q - o)) > gap for o in p[:-1]):
                    p.append(q)
                    a = b
                    break
            else:
                break
        if len(p) < n:
            continue
        p = np.array(p)
        lo, hi = p.min(axis=0), p.max(axis=0)
        if hi[0] - lo[0] <= box[0] and hi[1] - lo[1] <= box[1]:
            return np.asarray(at) + s * (p - (lo + hi) / 2)
    raise ValueError("no walk found")


NET = (                                          # three open chains on the same lattice whose filled beads touch
    ((7, 1), (6, 2), (6, 3), (7, 3), (8, 2), (9, 1), (10, 0), (10, 1), (10, 2), (10, 3), (10, 4), (10, 5), (11, 5), (10, 6), (11, 6), (11, 7), (10, 8), (9, 8), (9, 7)),
    ((5, 5), (5, 4), (5, 3), (5, 2), (5, 1), (5, 0), (4, 0), (3, 0), (2, 1), (2, 2), (3, 2), (3, 3), (2, 4), (3, 4), (2, 5), (1, 6), (0, 6), (-1, 6), (-2, 6)),
    ((4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (3, 6), (3, 7), (4, 7), (4, 8), (5, 8), (6, 8), (7, 8), (8, 7), (9, 6), (8, 6), (7, 6), (7, 5), (7, 4), (6, 4)),
)


def net(c, at, s, r, bar=4.5):
    """The three chains of NET with the middle at `at`, s inches from bead to bead; a pale bar lies where filled beads of two chains touch."""
    every = np.vstack([hexagon((0, 0), s, n) for n in NET])
    mid = (every.min(axis=0) + every.max(axis=0)) / 2
    three = [hexagon(np.asarray(at) - mid, s, n) for n in NET]
    for i in range(3):
        for j in range(i):
            for p, a in zip(three[i], INNER, strict=True):
                for q, b in zip(three[j], INNER, strict=True):
                    if a and b and np.hypot(*(p - q)) < 1.05 * s:
                        c.path([p, q], color=OILY, width=bar)
    for p in three:
        beads(c, p, r, width=min(1.6, 30 * r))


class Plot:
    """A graph inside a drawing in inches: P(x, y) gives the place of a data point."""

    def __init__(self, c, box, xr, yr):
        self.c, self.box, self.xr, self.yr = c, box, xr, yr

    def __call__(self, x, y):
        (a, b, d, e), (x0, x1), (y0, y1) = self.box, self.xr, self.yr
        return (a + (d - a) * (x - x0) / (x1 - x0), b + (e - b) * (y - y0) / (y1 - y0))

    def frame(self, xticks, yticks, over=0.12):
        c, (a, b, d, e) = self.c, self.box
        c.arrow((a, b), (d + over, b), width=0.8)
        c.arrow((a, b), (a, e + over), width=0.8)
        for x, words in xticks:
            p = self(x, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.05), width=0.8)
            say(c, p[0], p[1] - 0.17, words)
        for y, words in yticks:
            p = self(self.xr[0], y)
            c.segment(p, (p[0] - 0.05, p[1]), width=0.8)
            say(c, p[0] - 0.05, p[1], words, pos="left", gap=1.5)


# ------------------------------------------------------------------------------------------------ the melting of ribonuclease A
# Klink and co-workers 2000: pH 6.0. Melting temperature in degrees Celsius and heat of opening at that temperature in kcal/mol.
MELT = {"all four bridges": (62.1, 113.7), "without 65-72": (42.7, 91.8), "without 26-84": (26.8, 70.2)}
GAS, CAL, DCP = 8.314e-3, 4.184, 4.81            # kJ/(mol K); kJ in a kcal; the heat capacity step of Pace and co-workers 1999 in kJ/(mol K)


def share_open(t, tm, heat):
    """The share of open chains at t degrees Celsius for a change between two states with a constant heat of opening."""
    k = np.exp(-heat * CAL / GAS * (1 / (np.asarray(t) + 273.15) - 1 / (tm + 273.15)))
    return k / (1 + k)


def balance(t, tm=62.1, heat=113.7):
    """Delta H, T Delta S and Delta G of opening at t degrees Celsius in kJ/mol, with a constant heat capacity step."""
    a, m = t + 273.15, tm + 273.15
    dh = heat * CAL + DCP * (a - m)
    ts = a * (heat * CAL / m + DCP * math.log(a / m))
    return dh, ts, dh - ts
