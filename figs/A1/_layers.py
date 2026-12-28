"""Cuts through animal bodies for the figures of Volume A1. The layers have the same look in every chapter:

- the outer layer (it makes skin and nerve cells): blue, plain, with cell walls when `cells` is set;
- the middle layer (it makes muscle, bone and blood): brown with dots;
- the inner layer (it makes the lining of the gut): green with cell walls and a double edge;
- a body cavity: white;
- the jelly of sponges, jellyfish and comb jellies: light grey.

An outline is a closed list of points. Draw from the outside to the inside: each layer is painted over the one before.
The colours are series colours, so a figure with these cuts does not use the accent.

    from _layers import oval, outer, middle, inner, hollow
    skin, flesh = oval(1, 1, 0.5), oval(1, 1, 0.44)
    outer(c, skin); middle(c, flesh); hollow(c, oval(1, 1, 0.3)); inner(c, oval(1, 1, 0.16), oval(1, 1, 0.09))
"""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

OUTER = tint("series1", 0.55)
MIDDLE = tint("series2", 0.55)
INNER = tint("series3", 0.55)
JELLY = tint("muted", 0.82)
EDGE = 0.7


def oval(x, y, a, b=0.0, n=72, power=2.0):
    """An ellipse round (x, y) with the half axes a and b. power > 2 makes it more like a box with round corners."""
    return sh.blob(a, b or a, rough=0, n=n, power=power) + np.array([x, y])


def within(pts, outline):
    """For each point: does it lie inside the closed outline?"""
    p, q = np.asarray(pts, float), np.asarray(outline, float)
    r = np.roll(q, -1, axis=0)
    hit = np.zeros(len(p), bool)
    for (x0, y0), (x1, y1) in zip(q, r, strict=True):
        if y0 == y1:
            continue
        cross = ((y0 > p[:, 1]) != (y1 > p[:, 1])) & (p[:, 0] < (x1 - x0) * (p[:, 1] - y0) / (y1 - y0) + x0)
        hit ^= cross
    return hit


def dots(outline, holes=(), step=0.075, margin=0.02, seed="dots"):
    """Uneven dots inside the outline and outside the holes, the pattern of the middle layer."""
    p = np.asarray(outline, float)
    rs = sh.rng("a1-layers", seed)
    x0, y0 = p.min(axis=0)
    x1, y1 = p.max(axis=0)
    xs = np.arange(x0, x1 + step, step)
    ys = np.arange(y0, y1 + step, step * 0.87)
    g = np.array([(x + (step / 2 if j % 2 else 0), y) for j, y in enumerate(ys) for x in xs])
    g = g + rs.uniform(-0.16, 0.16, g.shape) * step
    keep = within(g, sh.offset(p, -margin))
    for h in holes:
        keep &= ~within(g, sh.offset(np.asarray(h, float), margin))
    return g[keep]


def outer(c, pts, width=EDGE):
    """The outer layer: paint the next layer over its middle."""
    c.polygon(pts, fill=OUTER, color="ink", width=width)


def middle(c, pts, holes=(), step=0.075, size=0.02, width=0.4, seed="middle"):
    """The middle layer. holes are the outlines that are painted over later, so that no dot shows at their edge."""
    c.polygon(pts, fill=MIDDLE, color="ink", width=width)
    c.stipple(dots(pts, holes, step, seed=seed), size, color="series2", layer=2)


def inner(c, pts, lumen, cells=0.075, width=0.5):
    """The inner layer round the space `lumen` of the gut. The two outlines need the same number of points."""
    p, q = np.asarray(pts, float), np.asarray(lumen, float)
    c.polygon(p, fill=INNER, color="ink", width=width)
    n = max(6, int(sh.length(p, closed=True) / cells))
    for k in np.linspace(0, len(p), n, endpoint=False).astype(int):
        c.segment(p[k], q[k], color="series3", width=0.5)
    c.polygon(q, fill="white", color="ink", width=width + 0.4)


def jelly(c, pts, width=0.4):
    c.polygon(pts, fill=JELLY, color="ink", width=width)


def hollow(c, pts, width=0.4):
    """A body cavity."""
    c.polygon(pts, fill="white", color="ink", width=width)


def sheet(c, line, wide, fill=OUTER, cells=0.09, closed=False, width=0.6):
    """A sheet of cells along a curve, as in a cut through an early embryo."""
    p = np.asarray(line, float)
    if closed:
        c.shapes([sh.offset(p, wide / 2), sh.offset(p, -wide / 2)], fill=fill, color="ink", width=width, spline=False)
    else:
        nr = sh.normals(p) * wide / 2
        c.polygon(np.vstack([p + nr, (p - nr)[::-1]]), fill=fill, color="ink", width=width)
    q = sh.resample(p, step=cells, closed=closed)
    nr = sh.normals(q, closed) * wide / 2
    for a, b in zip(q + nr, q - nr, strict=True):
        c.segment(a, b, color="ink", width=0.4)


def swatch(c, x, y, kind, wide=0.26, high=0.15):
    """A small sample of a layer for a legend, with its left end at x and its middle at y."""
    box = np.array([(x, y - high / 2), (x + wide, y - high / 2), (x + wide, y + high / 2), (x, y + high / 2)])
    c.polygon(box, fill={"outer": OUTER, "middle": MIDDLE, "inner": INNER, "jelly": JELLY, "cavity": "white"}[kind], color="ink", width=0.5)
    if kind == "middle":
        c.stipple([(x + wide * u, y + high * v) for u, v in ((0.15, 0.2), (0.38, -0.2), (0.6, 0.2), (0.84, -0.2))], 0.02, color="series2", layer=2)
    if kind == "inner":
        for u in (0.25, 0.5, 0.75):
            c.segment((x + wide * u, y - high / 2), (x + wide * u, y + high / 2), color="series3", width=0.6)


def legend(c, x, y, items, gap=1.0):
    """A row of samples with their names: items is a list of (kind, name) or (kind, name, step to the next one)."""
    for it in items:
        swatch(c, x, y, it[0])
        c.text((x + 0.31, y), "\\strut " + it[1], pos="right")
        x += it[2] if len(it) > 2 else gap


def turn(k, n):
    """The k-th of n equal steps round a circle, as an angle in radians."""
    return 2 * math.pi * k / n
