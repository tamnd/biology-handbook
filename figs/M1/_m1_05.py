"""Helpers shared by the figures of M1, Chapter 5, "Folds and partners". One unit of a drawing is one inch on the page.

The structures come from data/M1/fold-coordinates/extract, which its fetch.py cut out of Protein Data Bank entries 1MBN, 2DN2,
4AKE, 1AKE, 1FHA and 1TIT. Positions are in 0.1 nm. ribbon() draws chains, haems and side chains sorted by depth."""

import csv
import math
from functools import cache
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.mol.protein import _bands, _runs
from bhb.figlib.tikz import MAIN

DATA = Path(__file__).resolve().parents[2] / "data" / "M1" / "fold-coordinates" / "extract"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c, W, H):
    """One unit of the canvas is one inch, and the view is W by H."""
    c.view(0, W, 0, H)
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def rod(c, pts, color, width):
    """A thick line with round ends."""
    it = c.path(pts, color=color, width=width, layer=MAIN)
    if it is not None:
        it["cap"] = "round"


def lead(c, *pts, width=0.6, color="ink"):
    """A thin line from a label to its part."""
    c.path(list(pts), color=color, width=width, layer=MAIN)


# ------------------------------------------------------------------------------------------------ the coordinates
@cache
def _rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@cache
def chain(entry, name="A"):
    """One chain: the numbers of its residues, kind (H, E, C), segment, alpha carbons and the ways of its C=O bonds."""
    r = [q for q in _rows("backbone.csv") if q["structure"] == entry and q["chain"] == name]
    ca = np.array([[float(q[k]) for k in ("x", "y", "z")] for q in r])
    ox = np.array([[float(q[k]) for k in ("ox", "oy", "oz")] for q in r])
    mid = np.vstack([(ca[1:] + ca[:-1]) / 2, ca[-1:]])
    co = ox - mid
    co /= np.maximum(np.linalg.norm(co, axis=1), 1e-9)[:, None]
    return {"number": np.array([int(q["number"]) for q in r]), "kind": "".join(q["kind"] for q in r),
            "segment": [q["segment"] for q in r], "ca": ca, "co": co}


@cache
def atoms(entry, group, name="A"):
    """The atoms of a haem or of a side chain: elements and positions."""
    r = [q for q in _rows("atoms.csv") if q["structure"] == entry and q["group"] == group and q["chain"] == name]
    return [q["element"] for q in r], np.array([[float(q[k]) for k in ("x", "y", "z")] for q in r])


@cache
def turns():
    """The 24 turns of the ferritin ball: matrix and shift of each."""
    r = _rows("ferritin-turns.csv")
    out = []
    for i in range(0, len(r), 3):
        m = np.array([[float(q[k]) for k in ("m1", "m2", "m3")] for q in r[i:i + 3]])
        out.append((m, np.array([float(q["shift"]) for q in r[i:i + 3]])))
    return out


def fit(p, q):
    """The turn r and the shift t that lay the points p on q with the smallest error: p @ r.T + t."""
    a, b = p.mean(0), q.mean(0)
    u, _, v = np.linalg.svd((p - a).T @ (q - b))
    d = np.diag([1, 1, np.sign(np.linalg.det(v.T @ u.T))])
    r = v.T @ d @ u.T
    return r, b - r @ a


def rot(ax=0.0, ay=0.0, az=0.0):
    """Turn about x, then about y, then about z, in degrees."""
    a, b, g = (math.radians(v) for v in (ax, ay, az))
    x = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    z = np.array([[math.cos(g), -math.sin(g), 0], [math.sin(g), math.cos(g), 0], [0, 0, 1]])
    return z @ y @ x


def frame(right, up):
    """The turn that lays the direction `right` along x and `up` as near to y as it can."""
    x = np.asarray(right, float) / np.linalg.norm(right)
    y = np.asarray(up, float) - np.dot(up, x) * x
    y /= np.linalg.norm(y)
    return np.stack([x, y, np.cross(x, y)])


# ------------------------------------------------------------------------------------------------ the ribbon
def bonds(elements, xyz):
    gap = np.linalg.norm(xyz[:, None] - xyz, axis=2)
    metal = np.array([e.upper() == "FE" for e in elements])
    reach = np.where(metal[:, None] | metal, 2.3, 1.85)
    return list(zip(*np.nonzero(np.triu(gap < reach, 1)), strict=True))


def ribbon(c, chains, turn, at, s, small=(), centre=None, edge=0.4, pale=0.0, cue=0.26):
    """Draw chains as ribbons. chains is a list of (dict with ca, co, kind, colour of each residue or one colour, base tint).
    small is a list of (elements, positions, colour, half width). s is the inches for 0.1 nm. Gives back the function
    that lays a point of the entry on the page."""
    mid = np.concatenate([ch[0]["ca"] for ch in chains]).mean(0) if centre is None else np.asarray(centre, float)
    at = np.asarray(at, float)

    def page(p):
        q = (np.atleast_2d(np.asarray(p, float)) - mid) @ turn.T
        return at + s * q[:, :2] if np.ndim(p) > 1 else (at + s * q[0, :2])

    todo = []
    for ch, colour, base in chains:
        ca, co = (ch["ca"] - mid) @ turn.T, ch["co"] @ turn.T
        if isinstance(colour, str):
            todo += [(z, "band", q, side, colour, k) for z, q, side, k in _bands(ca, co, ch["kind"], base)]
            continue
        # one colour for each stretch of residues: (first index, last index, colour)
        for a, b, col in colour:
            b2 = min(b + 1, len(ca) - 1)
            todo += [(z, "band", q, side, col, k) for z, q, side, k in _bands(ca[a:b2 + 1], co[a:b2 + 1], ch["kind"][a:b + 1] + "C" * (b2 - b), base)]
    zs = [t[0] for t in todo]
    near, far = max(zs), min(zs)
    for el, xyz, colour, half in small:
        p = (xyz - mid) @ turn.T
        for i, j in bonds(el, xyz):
            todo.append(((p[i, 2] + p[j, 2]) / 2, "stick", (p[i], p[j]), half, colour, 0.0))
        for i, e in enumerate(el):
            if e.upper() == "FE":
                todo.append((p[i, 2] + 0.8, "iron", p[i], half, colour, 0.0))
    for z, what, q, side, colour, base in sorted(todo, key=lambda t: t[0]):
        k = min(0.93, base + pale + (0.20 if side == -1 else 0.0) + cue * (near - z) / max(near - far, 12.0))
        line = tint(colour, min(0.75, 0.0 + pale))
        if what == "stick":
            a, b = (at + s * v[:2] for v in q)
            rod(c, [a, b], colour, 2 * side * s * 72.27)
        elif what == "iron":
            c.circle(at + s * q[:2], 1.25 * s, fill=tint("energy", 0.25), color="ink", width=0.5, layer=MAIN)
        elif side == 0:
            p = q[0][:, :2]
            a, b = p[0] - p[1], p[-1] - p[-2]
            p2 = np.vstack([p[:1] + 0.2 * a / max(np.hypot(*a), 1e-9), p[1:-1], p[-1:] + 0.2 * b / max(np.hypot(*b), 1e-9)])
            c.path(at + s * p, color=line, width=0.9 * s * 72.27 + 2 * edge, layer=MAIN)
            c.path(at + s * p2, color=tint(colour, k), width=0.9 * s * 72.27, layer=MAIN)
        else:
            body, edges = q
            f = tint(colour, k)
            c.path(at + s * body[:, :2], color=f, width=0.2, closed=True, fill=f, layer=MAIN)
            for e in edges:
                c.path(at + s * e[:, :2], color=line, width=edge, layer=MAIN)
    return page


HAEM = "ink"


def haem(entry, name="A", half=0.38):
    el, xyz = atoms(entry, "HEM", name)
    return (el, xyz, HAEM, half)


def ring_plate(entry, name="A"):
    """The iron, the middle of the ring and the normal of the ring of a haem."""
    el, xyz = atoms(entry, "HEM", name)
    fe = xyz[[e.upper() == "FE" for e in el]][0]
    core = xyz[np.linalg.norm(xyz - fe, axis=1) < 3.7]
    n = np.linalg.svd(core - core.mean(0))[2][2]
    return fe, core.mean(0), n


def myo_turn(ay=-20, ax=-10):
    """The turn that shows myoglobin with its haem on edge: histidine 64 at the left of it and histidine 93 at the right."""
    fe, _, n = ring_plate("1MBN")
    if np.dot(chain("1MBN")["ca"][92] - fe, n) < 0:
        n = -n
    return rot(0, ay, 0) @ rot(ax, 0, 0) @ frame(n, np.cross(n, [0.3, 0.5, 0.8]))


def axis_of(m):
    """The axis of a turn and its angle in degrees."""
    val, vec = np.linalg.eig(m)
    v = np.real(vec[:, np.argmin(abs(val - 1))])
    return v / np.linalg.norm(v), math.degrees(math.acos(np.clip((np.trace(m) - 1) / 2, -1, 1)))


# ------------------------------------------------------------------------------------------------ adenylate kinase
CORE, LID, NMP = "muted", "series1", "series2"


def kinase_turn():
    """The lid at the left, the flap over AMP at the right, the cleft on top (4AKE lies on the core of 1AKE)."""
    ch = chain("4AKE")
    mid = {s: ch["ca"][[i for i, x in enumerate(ch["segment"]) if x == s]].mean(0) for s in ("CORE", "LID", "NMP")}
    return rot(0, -20, 0) @ frame(mid["NMP"] - mid["LID"], (mid["NMP"] + mid["LID"]) / 2 - mid["CORE"])


def kinase(c, entry, at, s, edge=0.3):
    """Adenylate kinase open (4AKE) or shut (1AKE); both have the core at the same place. Gives back the function page."""
    ch = chain(entry)
    seg, a, runs = ch["segment"], 0, []
    for i in range(1, len(seg) + 1):
        if i == len(seg) or seg[i] != seg[a]:
            runs.append((a, i - 1, {"CORE": CORE, "LID": LID, "NMP": NMP}[seg[a]]))
            a = i
    return ribbon(c, [(ch, runs, 0.36)], kinase_turn(), at, s, centre=chain("4AKE")["ca"].mean(0), edge=edge)


def nucleotide(c, x, y, phosphates, way=1, r=0.04, tilt=0.0):
    """A symbol: a dark block for adenosine and a circle for each phosphate; way is the side on which the circles stand."""
    u = np.array([math.cos(math.radians(tilt)), math.sin(math.radians(tilt))]) * way
    v = np.array([-u[1], u[0]])
    b = 1.5 * r
    p = np.array([x, y], float)
    c.path([p - b * u - b * v, p + b * u - b * v, p + b * u + b * v, p - b * u + b * v], closed=True, fill="ink", color="ink", width=0.6, layer=MAIN)
    for k in range(phosphates):
        c.circle(p + u * (b + r + 2 * r * k), r, fill="white", color="ink", width=1.0, layer=MAIN)
    return p + u * (b + 2 * r * phosphates)


# ------------------------------------------------------------------------------------------------ small pictures
def ball(c, x, y, r, fill=SHADE, width=0.8, color="ink", **kw):
    c.circle((x, y), r, fill=fill, color=color, width=width, layer=MAIN, **kw)


def crossed(c, x, y, r):
    """A dark ball with a white cross, for the second kind of chain."""
    ball(c, x, y, r, fill=tint("ink", 0.30))
    d = r * 0.62
    for m in (1, -1):
        c.path([(x - d, y - m * d), (x + d, y + m * d)], color="white", width=1.1, layer=MAIN)


def capsule(c, p, q, wide, fill, edge="ink", width=0.8):
    """A rod from p to q with round ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    a = math.degrees(math.atan2(*(q - p)[::-1]))
    c.polygon(sh.place(sh.capsule(float(np.hypot(*(q - p))) + wide, wide, n=160), (p + q) / 2, a), fill=fill, color=edge, width=width)
