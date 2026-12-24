"""Helpers shared by the figures of F1, Chapter 7, "Surface and volume"."""

import math

import numpy as np

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

DEPTH = np.array([0.42, 0.42])   # the short back-and-up offset that gives a cube its solid look


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def log_pos(value: float, lo: float, hi: float, p0: float, p1: float) -> float:
    """The position on a logarithmic axis for a value, with lo at p0 and hi at p1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return p0 + f * (p1 - p0)


def cube(c, corner, edge, faces=(), key="accent", k=0.78, width=0.6):
    """One cube with its lower, front, left corner at `corner`. `faces` names the faces to colour (front, top,
    right); the rest are white."""
    p = np.asarray(corner, float)
    dv = DEPTH * edge
    x = np.array([edge, 0.0])
    y = np.array([0.0, edge])
    panels = {
        "front": [p, p + x, p + x + y, p + y],
        "top": [p + y, p + x + y, p + x + y + dv, p + y + dv],
        "right": [p + x, p + x + dv, p + x + y + dv, p + x + y],
    }
    for name, pts in panels.items():
        fill = tint(key, k) if name in faces else "white"
        c.polygon([tuple(q) for q in pts], color="muted", width=width, fill=fill)


def block(c, origin, edge, n, gap, key="accent"):
    """A cube of edge `edge` cut into n by n by n small cubes, the pieces moved `gap` apart, with the cut faces
    coloured so the new surface stands out."""
    o = np.asarray(origin, float)
    s = edge / n
    cells = [(i, j, k) for i in range(n) for j in range(n) for k in range(n)]
    for i, j, k in sorted(cells, key=lambda t: (-t[2], -t[1], t[0])):
        corner = o + (i * (s + gap)) * np.array([1.0, 0.0]) + (j * (s + gap)) * np.array([0.0, 1.0]) \
            + k * (s + gap) * DEPTH
        faces = set()
        if n > 1:
            if k < n - 1:
                faces.add("top")
            if i < n - 1:
                faces.add("right")
            if j < n - 1 or k < n - 1:
                faces.add("front")
        cube(c, corner, s, faces, key=key)
