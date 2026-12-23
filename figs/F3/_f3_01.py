"""Helpers shared by the figures of F3, Chapter 1, "Carbon"."""

import numpy as np

from bhb.figlib import tint  # noqa: F401

CODE = "F3"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def _unit(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.linalg.norm(d)
    return p, q, d / n, np.array([-d[1], d[0]]) / n


def double_bond(c, p, q, gap=0.12, shrink=0.16, color="ink", width=1.2):
    """A double bond: the full line p to q, and a shorter line beside it, offset by `gap` to one side."""
    p, q, d, nrm = _unit(p, q)
    c.segment(tuple(p), tuple(q), color=color, width=width)
    a = p + shrink * (q - p) + gap * nrm
    b = q - shrink * (q - p) + gap * nrm
    c.segment(tuple(a), tuple(b), color=color, width=width)


def triple_bond(c, p, q, gap=0.12, shrink=0.16, color="ink", width=1.2):
    """A triple bond: the full line and a shorter line on each side of it."""
    p, q, d, nrm = _unit(p, q)
    c.segment(tuple(p), tuple(q), color=color, width=width)
    for s in (+gap, -gap):
        a = p + shrink * (q - p) + s * nrm
        b = q - shrink * (q - p) + s * nrm
        c.segment(tuple(a), tuple(b), color=color, width=width)


def chain(c, pts, color="ink", width=1.2):
    """A skeletal chain: straight segments through the points, a carbon atom at each corner and end."""
    for p, q in zip(pts[:-1], pts[1:], strict=True):
        c.segment(tuple(p), tuple(q), color=color, width=width)


def zigzag(cx, cy, n, step=0.5, rise=0.3):
    """n points of a horizontal zigzag centred on (cx, cy): a skeletal carbon chain of n atoms."""
    x0 = cx - (n - 1) * step / 2
    return [(x0 + i * step, cy + (rise if i % 2 else 0.0)) for i in range(n)]
