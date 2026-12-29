"""G2, Chapter 10, fig:g2-10-repressor-on-dna (section 3). The lac repressor on two pieces of DNA, from the coordinates of the entry 1LBG
(data/G2/lac-repressor-on-dna). The page holds the plane of the V: the two pieces of DNA side by side, the end where all four chains are tied on top."""

import csv
import os

import numpy as np

from _g2_10 import STRAND, inch, say
from bhb.figlib import FILL, MAIN, figure, tint

W, H = 5.29, 3.2
SETS = ("lac-repressor-on-dna",)
SCALE = 0.0247      # inches in an angstrom
COLOR = {"A": "series2", "B": tint("series2", 0.18), "C": tint("series2", 0.52), "D": tint("series2", 0.62), "E": STRAND[0], "F": STRAND[1], "G": STRAND[0], "H": STRAND[1]}


def chains():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "G2", "lac-repressor-on-dna", "extract", "trace.csv")
    out = {}
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            p = [float(r[k]) for k in (("px", "py", "pz") if r["px"] else ("x", "y", "z"))]
            out.setdefault(r["chain"], []).append((int(r["number"]), p, [float(r[k]) for k in "xyz"]))
    return out


@figure("g2-10-repressor-on-dna", size=(W, H),
        alt="A protein in the shape of a V with its point up, drawn as four thick folded lines, two in dark orange and two in light orange. Each arm of the V ends on a short piece of double helix in two "
            "shades of grey-blue, seen from the side. The two pieces of DNA lie about 7 nanometres apart. A bar shows 5 nanometres.")
def structure(c):
    inch(c, W, H)
    data = chains()
    mean = {k: np.mean([r[2] for r in v], axis=0) for k, v in data.items()}
    left, right = (mean["E"] + mean["F"]) / 2, (mean["G"] + mean["H"]) / 2
    gap = np.linalg.norm(right - left)
    assert abs(gap - 73.6) < 0.5, gap
    tip = np.mean([r[2] for k in "ABCD" for r in data[k] if r[0] >= 340], axis=0)
    x = (right - left) / gap
    y = tip - (left + right) / 2
    y -= (y @ x) * x
    y /= np.linalg.norm(y)
    z = np.cross(x, y)
    turn = np.stack([x, y, z])
    every = np.concatenate([[r[1] for r in v] for v in data.values()]) @ turn.T
    lo, hi = every.min(axis=0), every.max(axis=0)
    off = np.array([W / 2 - 0.1, H / 2]) - SCALE * (lo + hi)[:2] / 2
    parts = []
    for k, v in data.items():
        p = np.array([r[1] for r in v]) @ turn.T
        if k in "ABCD":
            p[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
            step, wide = 5, 2.3
        else:
            step, wide = 2, 3.2
        for i in range(0, len(p) - 1, step):
            q = p[i:i + step + 1]
            parts.append((q[:, 2].mean(), k, q[:, :2] * SCALE + off, wide))
    for name, other in (("E", "F"), ("G", "H")):
        a = np.array([r[2] for r in data[name]]) @ turn.T
        b = np.array([r[2] for r in data[other]]) @ turn.T
        n = len(a)
        for i in range(1, n):      # the first letter of each strand has no partner
            j = n - i
            q = np.array([a[i], b[j]])
            parts.append((q[:, 2].mean(), "rung", q[:, :2] * SCALE + off, 1.0))
    parts.sort(key=lambda t: t[0])
    for depth, k, q, wide in parts:
        if k == "rung":
            c.path(q, color=tint("muted", 0.7), width=wide, layer=FILL)
            continue
        n = np.linspace(0, len(q) - 1, 6 * len(q))
        fine = np.stack([np.interp(n, range(len(q)), q[:, i]) for i in (0, 1)], axis=1)
        c.path(fine[3:-3], color="white", width=wide + 1.6, layer=FILL)
        c.spline(q, color=COLOR[k], width=wide, layer=FILL, cap="round")
    for k in "EFGH":
        p = np.array([r[1] for r in data[k]])[:4] @ turn.T
        d = (p[0] - p[3])[:2]
        d = np.array([-0.15, 0.04]) if k == "F" else 0.13 * d / np.linalg.norm(d)
        c.text(p[0, :2] * SCALE + off + d, "5'")
    bar = 50 * SCALE
    c.segment((0.14, 0.24), (0.14 + bar, 0.24), color="ink", width=2.0, layer=MAIN)
    say(c, 0.14 + bar / 2, 0.40, "5 nm")
