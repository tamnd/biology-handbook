"""A2, Chapter 12, fig:a2-12-haemoglobin-pair. Human haemoglobin without and with oxygen, from entries 2HHB and 1HHO of the Protein Data Bank (data set haemoglobin-pair), seen along the axis of the turn."""

import csv
import math
from functools import cache
from pathlib import Path

import numpy as np

from _a2_12 import inch, say, w
from bhb.figlib import figure, tint
from bhb.figlib.mol.protein import _bands
from bhb.figlib.tikz import MAIN

DATA = Path(__file__).resolve().parents[2] / "data" / "A2" / "haemoglobin-pair" / "extract"
ALT = ("Two drawings of haemoglobin as ribbons, side by side. In each, a pale grey pair of chains stands behind, and a coloured pair, one alpha and one beta chain, stands in front with two haem groups. "
       "In the left drawing, without oxygen, a dashed line joins the two irons of the front pair. In the right drawing, with oxygen, the same dashed line is drawn again, and a solid line joins the irons as they lie now. The pair has turned by about thirteen degrees.")
W, H = w(1), 2.98
S = 0.0435                    # inches for 0.1 nm
ALPHA, BETA = "series1", "series2"


@cache
def rows(name):
    with open(DATA / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def chain(entry, name):
    r = [q for q in rows("backbone.csv") if q["structure"] == entry and q["chain"] == name]
    ca = np.array([[float(q[k]) for k in ("x", "y", "z")] for q in r])
    ox = np.array([[float(q[k]) for k in ("ox", "oy", "oz")] for q in r])
    co = ox - np.vstack([(ca[1:] + ca[:-1]) / 2, ca[-1:]])
    co /= np.maximum(np.linalg.norm(co, axis=1), 1e-9)[:, None]
    return {"number": [int(q["number"]) for q in r], "kind": "".join(q["kind"] for q in r), "ca": ca, "co": co}


def haem(entry, name):
    r = [q for q in rows("atoms.csv") if q["structure"] == entry and q["chain"] == name]
    return [q["element"].upper() for q in r], np.array([[float(q[k]) for k in ("x", "y", "z")] for q in r])


def fit(p, q):
    """The turn r and the shift t that lay the points p on q with the smallest error: p @ r.T + t."""
    a, b = p.mean(0), q.mean(0)
    u, _, v = np.linalg.svd((p - a).T @ (q - b))
    r = v.T @ np.diag([1, 1, np.sign(np.linalg.det(v.T @ u.T))]) @ u.T
    return r, b - r @ a


def pairs(one, two, names):
    """The alpha carbons that the chains have in common in both structures, by the number of the residue."""
    p, q = [], []
    for k in names:
        both = sorted(set(one[k]["number"]) & set(two[k]["number"]))
        p += [one[k]["ca"][one[k]["number"].index(n)] for n in both]
        q += [two[k]["ca"][two[k]["number"].index(n)] for n in both]
    return np.array(p), np.array(q)


def places():
    """Both molecules with the pair AB in one place, and the turn that lets the reader look along the axis of the turn of the pair CD."""
    old, new = ({k: chain(e, k) for k in "ABCD"} for e in ("2HHB", "1HHO"))
    r, t = fit(*pairs(new, old, "AB"))
    new = {k: {**v, "ca": v["ca"] @ r.T + t, "co": v["co"] @ r.T} for k, v in new.items()}
    turn, _ = fit(*pairs(old, new, "CD"))
    angle = math.degrees(math.acos((np.trace(turn) - 1) / 2))
    assert round(angle) == 13
    val, vec = np.linalg.eig(turn)
    ax = np.real(vec[:, np.argmin(abs(val - 1))])
    c1, c2 = (np.vstack([old[k]["ca"] for k in names]).mean(0) for names in ("AB", "CD"))
    ax = ax if ax @ (c2 - c1) > 0 else -ax
    x = old["D"]["ca"].mean(0) - old["C"]["ca"].mean(0)
    x -= (x @ ax) * ax
    x /= np.linalg.norm(x)
    return old, new, np.stack([x, np.cross(ax, x), ax]), (c1 + c2) / 2, (r, t)


def ribbon(c, chains, turn, at, mid, small=(), pale=0.0, cue=0.26, edge=0.35):
    """Draw chains as ribbons, and haems as sticks with an iron, sorted by depth."""
    todo = []
    for ch, colour, base in chains:
        todo += [(z, "band", q, side, colour, k) for z, q, side, k in _bands((ch["ca"] - mid) @ turn.T, ch["co"] @ turn.T, ch["kind"], base)]
    near, far = max(t[0] for t in todo), min(t[0] for t in todo)
    for el, xyz in small:
        p = (xyz - mid) @ turn.T
        gap = np.linalg.norm(xyz[:, None] - xyz, axis=2)
        metal = np.array([e == "FE" for e in el])
        for i, j in zip(*np.nonzero(np.triu(gap < np.where(metal[:, None] | metal, 2.3, 1.85), 1)), strict=True):
            todo.append(((p[i, 2] + p[j, 2]) / 2, "stick", (p[i], p[j]), 0.42, "ink", 0.0))
        todo.append((p[metal][0][2] + 0.8, "iron", p[metal][0], 0, "ink", 0.0))
    for z, what, q, side, colour, base in sorted(todo, key=lambda t: t[0]):
        k = min(0.93, base + pale + (0.20 if side == -1 else 0.0) + cue * (near - z) / max(near - far, 12.0))
        rim = tint(colour, min(0.75, pale))
        if what == "stick":
            c.path([at + S * v[:2] for v in q], color=colour, width=2 * side * S * 72.27, layer=MAIN)
        elif what == "iron":
            c.circle(at + S * q[:2], 1.25 * S, fill=tint("energy", 0.25), color="ink", width=0.5, layer=MAIN)
        elif side == 0:
            p = q[0][:, :2]
            c.path(at + S * p, color=rim, width=0.9 * S * 72.27 + 2 * edge, layer=MAIN)
            a, b = p[0] - p[1], p[-1] - p[-2]
            p = np.vstack([p[:1] + 0.2 * a / max(np.hypot(*a), 1e-9), p[1:-1], p[-1:] + 0.2 * b / max(np.hypot(*b), 1e-9)])
            c.path(at + S * p, color=tint(colour, k), width=0.9 * S * 72.27, layer=MAIN)
        else:
            body, edges = q
            c.path(at + S * body[:, :2], color=tint(colour, k), width=0.2, closed=True, fill=tint(colour, k), layer=MAIN)
            for e in edges:
                c.path(at + S * e[:, :2], color=rim, width=edge, layer=MAIN)


@figure("a2-12-haemoglobin-pair", size=(W, H), alt=ALT)
def haemoglobin_pair(c):
    inch(c, W, H)
    old, new, turn, mid, lie = places()
    first = None
    for x, four, entry, words in ((1.33, old, "2HHB", "without oxygen"), (3.97, new, "1HHO", "with oxygen")):
        at = np.array([x, 1.60])
        r, t = (np.eye(3), np.zeros(3)) if entry == "2HHB" else lie
        haems = [(el, xyz @ r.T + t) for el, xyz in (haem(entry, k) for k in "CD")]
        ribbon(c, [(four[k], "muted", 0.70) for k in "AB"], turn, at, mid, pale=0.12, cue=0.05, edge=0.25)
        ribbon(c, [(four["C"], ALPHA, 0.36), (four["D"], BETA, 0.36)], turn, at, mid, small=haems)
        iron = [at + S * ((xyz[el.index("FE")] - mid) @ turn.T)[:2] for el, xyz in haems]
        u = (iron[1] - iron[0]) / np.hypot(*(iron[1] - iron[0]))
        ends = [iron[0] - 0.40 * u, iron[1] + 0.40 * u]
        if first is None:
            first = [p - at for p in ends]
        else:
            c.path(ends, color="ink", width=1.6, layer=MAIN)
        c.path([p + at for p in first], color="ink", width=1.2, dash="dashed", layer=MAIN)
        for k, word in (("C", "alpha"), ("D", "beta")):
            q = at + S * ((four[k]["ca"] - mid) @ turn.T)[:, :2]
            say(c, *((q[:, 0].min() + 0.05, q[:, 1].max() + 0.12) if k == "C" else (q[:, 0].max() - 0.05, q[:, 1].max() + 0.05)), word)
        say(c, x, 0.14, words)
