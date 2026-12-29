"""Helpers shared by the figures of M1, Chapter 4, "Helices, sheets and turns". One unit of a drawing is one inch on the page.

A chain is a dict {residue number: {atom name: place in angstroms}}. It comes from the coordinates of the B1 domain of
protein G (gb1()) or from turning angles (build()). In the whole chapter a filled dot is nitrogen, an open dot is
oxygen, a corner is carbon, and a dashed line in the accent is a hydrogen bond."""

import csv
import importlib
import math
import os

import numpy as np

from bhb.figlib import tint

CODE = "M1"
mp = importlib.import_module("bhb.figlib.mol.protein")
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M1", "backbone-geometry", "extract")
GREY = "muted"
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
PLATE = tint("muted", 0.72)
SIDE = tint("muted", 0.45)
LETTER = {"helix": "H", "strand": "E", "other": "C"}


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


# ------------------------------------------------------------------------------------------------ data
def rows(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def gb1():
    """The chain, the letters of the residues and the kind (H, E, C) of the B1 domain of protein G, entry 2QMT."""
    chain, name, kind = {}, {}, {}
    for r in rows("gb1.csv"):
        n = int(r["number"])
        chain.setdefault(n, {})[r["atom"]] = 10 * np.array([float(r[k]) for k in ("x_nm", "y_nm", "z_nm")])
        name[n], kind[n] = r["residue"], LETTER[r["kind"]]
    amide_h(chain)
    return chain, name, kind


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def amide_h(chain):
    """The hydrogen of each NH: 1.01 A from N, opposite to the middle of its two neighbours."""
    for n in chain:
        if n - 1 in chain:
            a = chain[n]
            a["H"] = a["N"] + 1.01 * unit(unit(a["N"] - chain[n - 1]["C"]) + unit(a["N"] - a["CA"]))


def _next(a, b, c, length, angle, turn):
    """The place of an atom bonded to c, with the angle at c and the turning angle about b-c."""
    t, f = math.radians(180 - angle), math.radians(turn)
    bc = unit(c - b)
    n = unit(np.cross(b - a, bc))
    m = np.cross(n, bc)
    return c + length * (math.cos(t) * bc + math.sin(t) * math.cos(f) * m + math.sin(t) * math.sin(f) * n)


def build(angles, first=1):
    """A chain of L amino acids from its angles [(phi, psi), ...], with flat trans peptide bonds. The lengths are the
    means of the data set of the chapter."""
    n = np.array([0.0, 0, 0])
    ca = np.array([1.46, 0, 0])
    c = _next(np.array([0.0, 1.0, 0.3]), n, ca, 1.52, 111, angles[0][0])
    chain = {}
    for i, (_phi, psi) in enumerate(angles):
        r = {"N": n, "CA": ca, "C": c}
        nn = _next(n, ca, c, 1.33, 117, psi)
        r["O"] = _next(n, ca, c, 1.23, 120.5, psi + 180)
        r["CB"] = _next(c, n, ca, 1.53, 110, -120 - 2)  # an L amino acid
        chain[first + i] = r
        if i + 1 < len(angles):
            nca = _next(ca, c, nn, 1.46, 121.5, 180)
            nc = _next(c, nn, nca, 1.52, 111, angles[i + 1][0])
            n, ca, c = nn, nca, nc
    amide_h(chain)
    return chain


def turning(a, b, c, d):
    """The turning angle a-b-c-d in degrees."""
    b1, b2, b3 = b - a, c - b, d - c
    n1, n2 = np.cross(b1, b2), np.cross(b2, b3)
    return math.degrees(math.atan2(np.dot(np.cross(n1, n2), unit(b2)), np.dot(n1, n2)))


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


def axis_of(chain, a, b):
    """The direction of the helix a..b, from its N end to its C end."""
    ca = [chain[i]["CA"] for i in range(a, b + 1)]
    v = [2 * ca[k] - ca[k - 1] - ca[k + 1] for k in range(1, len(ca) - 1)]
    return unit(sum(unit(np.cross(p, q)) for p, q in zip(v, v[1:], strict=False)))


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


def sticks(v, chain, ids, side=True, hyd=True, width=1.6, dot=0.055, plates=False, hot=(), cue=0.0):
    """The backbone of the residues ids: bonds as lines, N as filled dots, O as open dots, the first atom of the side
    chain as a grey ball. Things behind are drawn first."""
    c, todo, top = v.c, [], {}
    ids = list(ids)

    def bond(p, q, color="ink", w=width):
        z = v.depth(p) / 2 + v.depth(q) / 2
        todo.append((z, "bond", (v(p), v(q), color, w)))
        for e in (p, q):
            top[tuple(e)] = max(z, top.get(tuple(e), -1e9))

    def ball(p, *look):
        todo.append((max(v.depth(p), top.get(tuple(p), -1e9)) + 0.01, "ball", (v(p), *look)))

    for i in ids:
        r = chain[i]
        bond(r["N"], r["CA"])
        bond(r["CA"], r["C"])
        bond(r["C"], r["O"])
        if i + 1 in ids:
            bond(r["C"], chain[i + 1]["N"], "accent" if i in hot else "ink")
        if hyd and "H" in r:
            bond(r["N"], r["H"], w=width * 0.75)
        if side and "CB" in r:
            bond(r["CA"], r["CB"], color=GREY)
        if plates and i + 1 in ids:
            q = [r["CA"], r["O"], chain[i + 1]["CA"], chain[i + 1].get("H", chain[i + 1]["N"])]
            todo.append((np.mean([v.depth(p) for p in q]) - 0.6, "plate", [v(p) for p in q]))
    for i in ids:
        r = chain[i]
        if side and "CB" in r:
            ball(r["CB"], dot * 1.35, SIDE, GREY)
        ball(r["N"], dot, "ink", "ink")
        ball(r["O"], dot * 1.1, "white", "ink")
    zs = [t[0] for t in todo]
    near, far = max(zs), min(zs)

    def dim(color, z):                     # what lies behind is paler
        k = cue * (near - z) / max(near - far, 1e-6)
        return color if color == "white" or k == 0 else f"{color}{'!white' if '!' in color else ''}!{round(100 * (1 - k))}!white"

    for z, what, a in sorted(todo, key=lambda t: t[0]):
        if what == "bond":
            c.path([a[0] + 0.22 * (a[1] - a[0]), a[0] + 0.78 * (a[1] - a[0])], color="white", width=a[3] + 2.0)
            c.path([a[0], a[1]], color=dim(a[2], z), width=a[3])
        elif what == "ball":
            c.circle(a[0], a[1], fill=dim(a[2], z), color=dim(a[3], z), width=0.8)
        else:
            c.path(a, closed=True, fill=PLATE, color=None)


def dashes(c, p, q, width=1.3, room=0.075):
    """A dashed line from the hydrogen at p to the rim of the open dot at q."""
    d = np.asarray(q) - np.asarray(p)
    c.path([p, q - room * d / np.linalg.norm(d)], color="accent", width=width, dash="densely dashed")


def hbond(v, chain, donor, acceptor, width=1.3, h=True):
    """The dashed line from the NH of one residue to the O of another."""
    p = chain[donor]["H" if h else "N"]
    dashes(v.c, v(p), v(chain[acceptor]["O"]), width)


def ribbon(v, chain, kind, color="muted", hot=None, ids=None, k0=0.30):
    """The course of a chain. kind is {number: letter}. hot(kind letter, number) gives True for a part in the accent."""
    ids = list(ids or sorted(chain))
    ca = np.array([chain[i]["CA"] for i in ids]) @ v.rot.T
    co = np.array([unit(chain[i]["O"] - chain[i]["C"]) for i in ids]) @ v.rot.T
    kinds = "".join(kind[i] for i in ids)
    off = v.rot @ v.centre
    near, far = ca[:, 2].max(), ca[:, 2].min()

    def put(q):
        return v.at + v.s * (np.asarray(q)[:, :2] - off[:2])

    def nearest(q):
        return ids[int(np.argmin(np.linalg.norm(ca - q, axis=1)))]

    for z, (body, edges), side, _ in sorted(mp._bands(ca, co, kinds, 0.0), key=lambda t: t[0]):
        mid = body.mean(axis=0)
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


# ------------------------------------------------------------------------------------------------ the paper of 1948
RADIUS, RISE, STEP = 2.3, 1.5, 100.0          # alpha carbons from the axis, rise for a residue, turn for a residue
CHORD = 2 * RADIUS * math.sin(math.radians(STEP / 2))
SLOPE = math.atan2(RISE, CHORD)


def _in_plate():
    """The atoms of one peptide unit on its plate: along the crease-to-crease direction, and up."""
    flat = {"CA": (0, 0), "C": (1.42, 0.55), "N": (2.40, -0.37)}
    a = np.radians(80)
    flat["O"] = (1.42 + 1.23 * np.cos(a), 0.55 + 1.23 * np.sin(a))
    flat["H"] = (2.40 - 1.0 * np.cos(np.radians(76)), -0.37 - 1.0 * np.sin(np.radians(76)))
    r = np.array([[math.cos(SLOPE), -math.sin(SLOPE)], [math.sin(SLOPE), math.cos(SLOPE)]])
    return {k: r @ np.array(p) for k, p in flat.items()}


def paper(c, at, s, plates, half=2.0, rolled=0.0, start=0.0, tilt=0.0, width=1.5, dot=0.045, folds=None, bonds=True):
    """The strip of paper with a chain on it. rolled=0 is flat, rolled=1 is folded by 100 degrees at each crease.
    With folds=k only the first k creases are folded. The creases are upright, as the axis of the tube is."""
    folds = plates if folds is None else folds
    atoms = _in_plate()
    at = np.asarray(at, float)
    corner, way = np.array([0.0, 0.0]), start
    t = math.radians(tilt)
    parts = []
    for i in range(plates):
        a = math.radians(way)
        u = np.array([math.cos(a), math.sin(a)]) if rolled else np.array([1.0, 0.0])

        def place(p, u=u, corner=corner, i=i):
            x, y = corner + p[0] * u
            z = i * RISE + p[1]
            return np.array([x, z * math.cos(t) + y * math.sin(t), z * math.sin(t) - y * math.cos(t)])

        quad = [place((0, -half)), place((CHORD, RISE - half)), place((CHORD, RISE + half)), place((0, half))]
        parts.append((np.mean([q[2] for q in quad]), i, quad, {k: place(p) for k, p in atoms.items()}, place((CHORD, RISE)), u))
        corner = corner + CHORD * u
        way += STEP * rolled if i < folds else 0

    def put(p):
        return at + s * p[:2]

    for _, i, quad, a, last, u in sorted(parts, key=lambda q: q[0]):
        front = not rolled or u[0] > -0.01
        c.path([put(q) for q in quad], closed=True, fill=PLATE if front else tint("muted", 0.86), color=GREY, width=0.7)
        if not rolled or u[0] > 0.3:
            for p, q in (("CA", "C"), ("C", "N"), ("C", "O"), ("N", "H")):
                c.path([put(a[p]), put(a[q])], color="ink", width=width if q != "H" else width * 0.7)
            c.path([put(a["N"]), put(last)], color="ink", width=width)
            c.circle(put(a["N"]), dot, fill="ink", color="ink", width=0.6)
            c.circle(put(a["O"]), dot * 1.1, fill="white", color="ink", width=0.8)
    if rolled:                          # the bond from the NH of residue i + 4 to the CO of residue i
        here = {i: (a, u[0] > 0.3) for _, i, _, a, _, u in parts}
        for i in range(min(plates - 3, folds - 2) if bonds else 0):
            if here[i][1] and here[i + 3][1]:
                dashes(c, put(here[i + 3][0]["H"]), put(here[i][0]["O"]), 1.4, 0.06)
    return put


# ------------------------------------------------------------------------------------------------ small pictures
def small_helix(c, at, s, n=13, hot=True, turn=0):
    ch = build([(-62, -43)] * n)
    ca = np.mean([ch[i]["CA"] for i in ch], axis=0)
    v = View(c, spin(frame(axis_of(ch, 1, n), [0, 1, 0]), 0, turn), ca, at, s)
    ribbon(v, ch, dict.fromkeys(ch, "H"), hot=(lambda k, i: True) if hot else None)
    return v


def small_sheet(c, at, s, hot=False):
    """Three strands: an arrow each, from the N end to the C end, the middle one in the other direction."""
    x, y = at
    for k in (-1, 0, 1):
        m = -1 if k == 0 else 1
        a, w, h, t = 1.10 * s / 0.06, 0.055 * s / 0.06, 0.105 * s / 0.06, 0.20 * s / 0.06
        yy = y + 0.23 * k * s / 0.06
        pts = [(-a / 2, -w), (a / 2 - t, -w), (a / 2 - t, -h), (a / 2, 0), (a / 2 - t, h), (a / 2 - t, w), (-a / 2, w)]
        c.path([(x + m * p, yy + q) for p, q in pts], closed=True, fill=tint("accent" if hot else "muted", 0.55), color="accent" if hot else GREY, width=0.8)


def small_turn(c, at, s):
    """Two strands of a hairpin and the short turn that joins them."""
    x, y = at
    a, w, h, t, g = 0.92 * s, 0.055 * s, 0.11 * s, 0.20 * s, 0.14 * s
    x0, x1 = x - 0.62 * s, x - 0.62 * s + a
    for m, q in ((1, y + g), (-1, y - g)):
        z = (lambda u: u) if m > 0 else (lambda u: x0 + x1 - u)
        pts = [(x0, -w), (x1 - t, -w), (x1 - t, -h), (x1, 0), (x1 - t, h), (x1 - t, w), (x0, w)]
        c.path([(z(u), q + v) for u, v in pts], closed=True, fill=tint("muted", 0.55), color=GREY, width=0.8)
    b = np.radians(np.linspace(90, -90, 24))
    c.path([(x1, y + g), *[(x1 + 0.12 * s + g * np.cos(k), y + g * np.sin(k)) for k in b], (x1, y - g)], color="accent", width=2.6)
