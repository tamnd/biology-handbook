"""F9, Chapter 6, fig:f9-06-two-cells. Two views of the birth of a cell, after Remak 1852. Not to scale."""

import math

from _f9_06 import CODE, cell, w, words  # noqa: F401
from bhb.figlib import figure, tint


def drop(c, x, y, r):
    pts = [(x + r * 1.15 * math.cos(t) * (1 + 0.05 * math.sin(3 * t)), y + r * math.sin(t) * (1 + 0.05 * math.cos(2 * t)))
           for t in (k * math.pi / 30 for k in range(60))]
    c.polygon(pts, fill=tint("ink", 0.92), color="muted", width=0.8)


def waist(c, x, y, a, r, neck, fill="white"):
    """The outline of a cell with a waist: two circles of radius r at distance 2a, joined at half width `neck`."""
    pts = []
    for k in range(120):
        t = 2 * math.pi * k / 120
        px = (a + r) * math.cos(t)
        u = abs(px) / (a + r)
        full = r * math.sqrt(max(0.0, 1 - max(0.0, (abs(px) - a) / r) ** 2))
        v = min(1.0, u * (a + r) / a)
        dip = neck + (r - neck) * (3 * v * v - 2 * v ** 3)
        h = min(full, dip)
        pts.append((x + px, y + (h if math.sin(t) >= 0 else -h)))
    c.polygon(pts, fill=fill, color="ink", width=1.2 if r > 0.4 else 0.8)


@figure("f9-06-two-cells", size=(w(1), 3.0), aspect="equal",
        alt="Two rows of four pictures. Top, the view of Schwann: a drop of clear fluid, a small grain in it, a thin ring"
            " around the grain, a whole cell with a nucleus. Bottom, the view of Remak: one cell, a cell with a long nucleus"
            " that is narrow in the middle, one cell with two nuclei and a waist, two cells.")
def two_views(c):
    c.view(0, 15.87, 0, 9.0)
    xs = (2.1, 6.0, 9.9, 13.8)
    top, low = 6.7, 1.9
    words(c, 0.2, 8.6, ["(a) out of a fluid, like a crystal: the view of Schwann"], color="ink", pos="right")
    words(c, 0.2, 3.95, ["(b) from a cell, by division: the view of Remak"], color="ink", pos="right")
    for y in (top, low):
        for a in xs[:3]:
            c.arrow((a + 1.45, y), (a + 2.2, y), color="muted", width=1.2)
    for x in xs:
        drop(c, x, top, 1.12)
    c.circle((xs[1], top), 0.12, color="ink", width=0.7, fill="accent")
    c.circle((xs[2], top), 0.45, color="ink", width=1.0, fill="white")
    c.circle((xs[2], top), 0.2, color="ink", width=0.7, fill="accent")
    cell(c, xs[3], top, 0.85, nuc=0.34)
    cell(c, xs[0], low, 0.9, nuc=0.34)
    waist(c, xs[1], low, 0.25, 0.85, 0.85)
    waist(c, xs[1], low, 0.3, 0.27, 0.11, fill="accent")
    waist(c, xs[2], low, 0.55, 0.75, 0.32)
    for s in (-1, 1):
        c.circle((xs[2] + 0.62 * s, low), 0.25, color="ink", width=0.8, fill="accent")
        cell(c, xs[3] + 0.78 * s, low, 0.72, nuc=0.34)
    for x, t in zip(xs, ("clear fluid", "a grain", "a shell grows", "a new cell")):
        words(c, x, top - 1.5, [t])
    for x, t in zip(xs, ("one cell", "the nucleus divides", "then the cell", "two cells")):
        words(c, x, low - 1.35, [t])
