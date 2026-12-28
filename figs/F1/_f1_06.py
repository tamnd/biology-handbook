"""Helpers shared by the figures of F1, Chapter 6, "Crowds"."""

import math
import random

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def ladder_x(value: float, lo: float, hi: float, x0: float, x1: float) -> float:
    """The position on a horizontal logarithmic axis for a value, with lo at x0 and hi at x1."""
    f = (math.log10(value) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return x0 + f * (x1 - x0)


def blob(c, cx, cy, r, color="ink", fill="light", seed=0.0, width=0.9):
    """A rounded, slightly irregular blob, for a protein. It stays inside the circle of radius r."""
    pts = []
    n = 14
    for i in range(n):
        a = 2 * math.pi * i / n
        wob = 0.92 + 0.05 * math.sin(3 * a + seed) + 0.03 * math.sin(2 * a + 2.3 * seed)
        pts.append((cx + r * wob * math.cos(a), cy + r * wob * math.sin(a)))
    c.spline(pts, color=color, width=width, closed=True, fill=fill)


def ribosome(c, cx, cy, r, color="ink", fill="white"):
    """A ribosome of radius r: a small subunit above, and a large one below that covers its foot."""
    c.circle((cx, cy + 0.42 * r), 0.56 * r, color=color, width=1.0, fill=fill)
    c.circle((cx, cy - 0.24 * r), 0.76 * r, color=color, width=1.0, fill=fill)


def wave(x0, y0, length, height, turns, tilt=0.0, n=60):
    """The points of a wavy strand that starts at (x0, y0)."""
    pts = []
    for k in range(n + 1):
        t = k / n
        u, v = t * length, height * math.sin(2 * math.pi * turns * t)
        pts.append((x0 + u * math.cos(tilt) - v * math.sin(tilt), y0 + u * math.sin(tilt) + v * math.cos(tilt)))
    return pts


def pack(width, height, count, radii, gap, seed, taken=(), strands=()):
    """Places for at most count round molecules in a box from (0, 0) to (width, height). No two touch: at least gap
    is left between them, and between them and the taken circles (x, y, r), the strands (points, half width) and the
    wall. Returns a list of (x, y, r)."""
    rng = random.Random(seed)
    out = []
    for _ in range(count * 400):
        if len(out) == count:
            break
        r = rng.uniform(*radii)
        x, y = rng.uniform(r + gap, width - r - gap), rng.uniform(r + gap, height - r - gap)
        if any((x - a) ** 2 + (y - b) ** 2 < (r + s + gap) ** 2 for a, b, s in list(taken) + out):
            continue
        if any((x - a) ** 2 + (y - b) ** 2 < (r + half + gap) ** 2 for pts, half in strands for a, b in pts):
            continue
        out.append((x, y, r))
    return out
