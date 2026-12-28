"""Helpers of the figures of F3, Chapter 15, "The molecules of life"."""

import math

import numpy as np
from _f3_kit import Mol, ball
from bhb.figlib import tint

HAWORTH = {
    "C1": (1, 0),
    "C2": (0.52, -0.46),
    "C3": (-0.52, -0.46),
    "C4": (-1, 0),
    "C5": (-0.52, 0.46),
    "O5": (0.52, 0.46),
}


def sugar(c, at, s=0.32, one="down", hi="", link=0.25, four=True):
    """The flat ring of D-glucose seen from the front; one is the side of the OH on carbon one, "" leaves it out."""
    spot = {k: np.array(v) * s for k, v in HAWORTH.items()}
    spec = [f"{k} {x},{y}" for k, (x, y) in spot.items()]
    links = ["C4-C5", "C5-O5", "O5-C1"]

    def put(name, word, parent, side):
        x, y = spot[parent] + np.array([0, link * side])
        spec.append(f"{name}:{word} {x},{y}")
        links.append(f"{parent}-{name}")

    put("O2", "OH", "C2", -1)
    put("O3", "OH", "C3", 0.72)
    if four:
        put("O4", "HO", "C4", -1)
    put("M", "CH2OH", "C5", 1)
    if one:
        put("O1", "OH", "C1", 1 if one == "up" else -1)
    m = Mol(c, at, "; ".join(spec), " ".join(links), b=1.0, width=1.1, hi=hi)
    p = [np.asarray(at) + spot[k] for k in ("C4", "C3", "C2", "C1")]
    t = 0.022
    low = [p[0], p[1] + (0.012, -t), p[2] + (-0.012, -t), p[3], p[2] + (-0.024, t), p[1] + (0.024, t)]
    c.path(low, closed=True, color="ink", fill="ink", width=0.6)
    return m


def ring(c, p, r=0.13, fill=None, **kw):
    """A small sugar ring of six, lying flat, with its oxygen as a dot at the back on the right."""
    p = np.asarray(p, float)
    pts = [
        p + r * np.array([x, 0.95 * y])
        for x, y in ((1, 0), (0.5, -0.8), (-0.5, -0.8), (-1, 0), (-0.5, 0.8), (0.5, 0.8))
    ]
    c.polygon(pts, fill=fill or tint("plastid", 0.75), color="ink", width=0.9)
    c.point(pts[5], color="accent", r=1.1)
    return pts


def pent(c, p, r=0.15, **kw):
    """The sugar of a nucleotide: a ring of five with its point up."""
    p = np.asarray(p, float)
    pts = [
        p + r * np.array([math.cos(math.radians(90 + 72 * k)), math.sin(math.radians(90 + 72 * k))]) for k in range(5)
    ]
    c.polygon(pts, fill=tint("dna", 0.8), color="ink", width=1.0)
    return pts


def ph(c, p, r=0.09):
    """A phosphate group: P in a round."""
    ball(c, p, r, "P", "energy", 0.7)


def nucleotide(c, p, end=True, start=True, word="base", wide=0.42):
    """A sugar with a base at the right, a phosphate at its upper left, and an OH at its lower left. Gives back the places
    of the phosphate and of the lower corner."""
    p = np.asarray(p, float)
    pts = pent(c, p)
    a, b = p + (0.155, 0.05), p + (0.32, 0.05)
    c.segment(a, b, width=1.0)
    c.rounded_rect(b[0], p[1] - 0.07, b[0] + wide, p[1] + 0.17, 0.05, fill=tint("rna", 0.75), color="ink", width=0.9)
    if word:
        c.text((b[0] + wide / 2, p[1] + 0.05), word, pos="center")
    return pts


def lipid(c, p, angle=90.0, s=1.0, n=7, head=0.075, width=0.8):
    """A membrane lipid: a round head at p and two tails that run away from it against `angle`."""
    p = np.asarray(p, float)
    a = math.radians(angle)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    for side in (-1, 1):
        c.path(
            [
                p
                - (head * s + 0.05 * s * k) * u
                + side * (0.035 if k else 0.02) * s * v
                + (0.012 * s if k % 2 else -0.012 * s) * v
                for k in range(n)
            ],
            width=width,
        )
    c.circle(p, head * s, fill=tint("membrane", 0.5), color="ink", width=0.8)


def chain(c, pts, r=0.06, fill="protein", k=0.6, link="accent"):
    """Beads on a line."""
    c.polyline(pts, color=link, width=1.4)
    for q in pts:
        c.circle(q, r, fill=tint(fill, k), color="ink", width=0.8)


def along(points, step):
    """Places at the same distance from each other along a line of many points."""
    q = np.asarray(points, float)
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
    s = np.arange(0, d[-1] + 1e-9, step)
    return np.stack([np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])], axis=1)


def tails(c, at, n=8, b=0.15, gap=0.4, acid=False, **kw):
    """Three acyl groups one under the other: each has its C=O at the left and its chain to the right."""
    out = []
    for i in range(3):
        spec = f"C1 0,0; O1:O C1 90 = 1.0; {'O2:HO C1 200; ' if acid else ''}C2 C1 -30"
        for k in range(3, n + 1):
            spec += f"; C{k} C{k - 1} {30 if k % 2 else -30}"
        out.append(Mol(c, np.asarray(at, float) - (0, gap * i), spec, b=b, **{"width": 1.1, **kw}))
    return out
