"""Helpers shared by the figures of F2, Chapter 12, "Rates". All drawings are in inches."""

import math

import numpy as np

from _f2_kit import frame  # noqa: F401
from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

MILK, WHEY = "#f7f1df", "#e9ecc6"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def level(c, x0, x1, y, color="ink", width=1.1, dash="solid"):
    """A horizontal energy level line from x0 to x1 at height y."""
    c.path([(x0, y), (x1, y)], color=color, width=width, dash=dash)


def route(c, stops, color="ink", width=1.3, dash="solid"):
    """A smooth energy path through its levels, peaks and valleys; it is flat at each of them."""
    pts = []
    for (x0, y0), (x1, y1) in zip(stops, stops[1:]):
        for t in np.linspace(0, 1, 40):
            pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * 0.5 * (1 - math.cos(math.pi * t))))
    c.path(pts, color=color, width=width, dash=dash)


def enzyme(c, x, y, s=1.0):
    """An enzyme with its middle at (x, y) and the pocket of the active site at the top. The substrate of the same
    scale fits in it."""
    body = [(0.45, 0.43), (0.56, 0.2), (0.52, -0.12), (0.36, -0.36), (0.08, -0.47), (-0.22, -0.43), (-0.47, -0.24),
            (-0.56, 0.05), (-0.52, 0.3), (-0.42, 0.44)]
    t = np.linspace(180, 325, 14)
    left = [(-0.13 + 0.155 * math.cos(math.radians(a)), 0.27 + 0.155 * math.sin(math.radians(a))) for a in t]
    right = [(-a, b) for a, b in left[::-1]]
    # the body as a smooth line from the right rim of the pocket to the left one
    p = np.array([(0.29, 0.44)] + body + [(-0.29, 0.44)])
    ghost = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    smooth = []
    for i in range(1, len(ghost) - 2):
        a, b, d, e = ghost[i - 1:i + 3]
        for u in np.linspace(0, 1, 10)[:-1]:
            smooth.append(0.5 * (2 * b + (d - a) * u + (2 * a - 5 * b + 4 * d - e) * u ** 2 + (3 * b - a - 3 * d + e) * u ** 3))
    pts = [tuple(q) for q in smooth] + [(-0.29, 0.44)] + left + right
    c.polygon([(x + s * a, y + s * b) for a, b in pts], fill=tint("protein", 0.6), width=1.1)
    return x, y + 0.27 * s


def substrate(c, x, y, s=1.0, apart=0.0):
    """A small molecule of two parts, or its two products when they are `apart`."""
    d = 0.13 * s + apart
    for k, colour in ((-1, tint("energy", 0.45)), (1, tint("water", 0.35))):
        c.circle((x + k * d, y), 0.13 * s, fill=colour, width=0.9)
