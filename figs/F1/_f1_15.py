"""Helpers shared by the figures of F1, Chapter 15, "Size and pace"."""

import math

from bhb.figlib import tint

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def logpos(value: float, lo: float, hi: float, p0: float, p1: float) -> float:
    """The position on a logarithmic axis for a value, with lo at p0 and hi at p1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return p0 + f * (p1 - p0)


def mouse(c, cx, cy, s=1.0):
    """A small mouse in outline: a round body, an ear, a nose and a curling tail."""
    c.circle((cx, cy), 0.38 * s, color="ink", width=1.0, fill="white")
    c.circle((cx - 0.32 * s, cy + 0.26 * s), 0.14 * s, color="ink", width=0.9, fill="white")
    c.circle((cx + 0.3 * s, cy - 0.14 * s), 0.12 * s, color="ink", width=0.9, fill="white")
    c.point((cx + 0.4 * s, cy - 0.18 * s), color="ink", r=1.0)
    c.path([(cx - 0.36 * s, cy - 0.12 * s), (cx - 0.7 * s, cy - 0.3 * s), (cx - 0.95 * s, cy + 0.05 * s)],
           color="ink", width=0.9)


def elephant(c, cx, cy, s=1.0):
    """A large elephant in outline: a big round body, a head, an ear, a trunk and four legs."""
    c.circle((cx, cy + 0.1 * s), 0.72 * s, color="ink", width=1.1, fill="white")
    c.circle((cx + 0.78 * s, cy + 0.2 * s), 0.4 * s, color="ink", width=1.0, fill="white")
    c.circle((cx + 0.7 * s, cy + 0.35 * s), 0.26 * s, color="ink", width=0.8, fill=tint("ink", 0.92))
    c.path([(cx + 1.1 * s, cy + 0.05 * s), (cx + 1.25 * s, cy - 0.3 * s), (cx + 1.12 * s, cy - 0.65 * s)],
           color="ink", width=1.0)
    for dx in (-0.45, -0.15, 0.25, 0.55):
        c.segment((cx + dx * s, cy - 0.5 * s), (cx + dx * s, cy - 0.95 * s), color="ink", width=1.0)


def heart(c, cx, cy, s=1.0, fast=True):
    """A small heart with a trace line beside it, a fast flutter or a slow wide beat."""
    c.path([(cx, cy - 0.3 * s), (cx - 0.3 * s, cy + 0.12 * s), (cx - 0.12 * s, cy + 0.32 * s),
            (cx, cy + 0.14 * s), (cx + 0.12 * s, cy + 0.32 * s), (cx + 0.3 * s, cy + 0.12 * s),
            (cx, cy - 0.3 * s)], color="ink", width=1.0, closed=True, fill=tint("ink", 0.85))


def trace(c, x0, x1, y, fast=True):
    """A pulse trace between x0 and x1: many sharp spikes if fast, few wide ones if slow."""
    n = 9 if fast else 3
    step = (x1 - x0) / n
    pts = [(x0, y)]
    for i in range(n):
        bx = x0 + i * step
        pts.append((bx + step * 0.4, y))
        pts.append((bx + step * 0.5, y + 0.3))
        pts.append((bx + step * 0.6, y))
    pts.append((x1, y))
    c.path(pts, color="ink", width=1.0)


def warning(c, x, y, s=0.26):
    """A warning triangle with an exclamation mark, for the wrong-ideas stop."""
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")
