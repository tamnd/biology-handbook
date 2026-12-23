"""Helpers shared by the figures of F3, Chapter 5, "Left and right"."""

import math

import numpy as np

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of width=frac, a little under the block so the labels keep their
    size (F007). A smaller width would shrink the labels below 9 point."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def _np(p):
    return np.asarray(p, dtype=float)


def wedge(c, p, q, wide=0.14, color="ink"):
    """A solid wedge from a point p (the thin end) to q (the wide end): a bond that comes toward the reader."""
    p, q = _np(p), _np(q)
    d = q - p
    n = np.array([-d[1], d[0]])
    n = n / np.linalg.norm(n)
    c.polygon([tuple(p), tuple(q + wide * n), tuple(q - wide * n)], fill=color, color=color, width=0.5)


def hashed(c, p, q, n=6, color="ink"):
    """A hashed wedge from p (near) to q (far): a bond that goes away from the reader."""
    p, q = _np(p), _np(q)
    d = q - p
    nrm = np.array([-d[1], d[0]])
    nrm = nrm / np.linalg.norm(nrm)
    for i in range(1, n + 1):
        t = i / (n + 1)
        half = 0.03 + 0.11 * t
        mid = p + t * d
        c.segment(tuple(mid - half * nrm), tuple(mid + half * nrm), color=color, width=1.0)


def bond(c, p, q, color="ink", width=1.3):
    c.segment(tuple(_np(p)), tuple(_np(q)), color=color, width=width)


def centre(cx, cy, length=1.0, spread=0.0):
    """The four ends of a tetrahedral carbon drawn in the plane: two plain bonds up-left and up-right, one wedge down,
    one dash up. Returns (left, right, down, up) ends around the centre (cx, cy)."""
    left = (cx - length * math.cos(math.radians(30)), cy + length * math.sin(math.radians(30)))
    right = (cx + length * math.cos(math.radians(30)), cy + length * math.sin(math.radians(30)))
    down = (cx - 0.12, cy - length)
    up = (cx + 0.15, cy + length * 0.95)
    return left, right, down, up
