"""A1, Chapter 5, fig:a1-05-coral-cup (06-animals-that-build-stone.md). How a polyp makes its skeleton in four steps, in the layer
colours of the volume. The values of pH are those of venn2011."""

import numpy as np

from _a1_05 import CODE, curve, leader, lines, w  # noqa: F401
from _layers import INNER, JELLY, OUTER
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = 2.55, 1.42
ROCK = tint("muted", 0.55)


def both(p, x, y):
    p = np.asarray(p, float)
    return np.vstack([p, (p * (-1, 1))[::-1]]) + (x, y)


def cup(c, x, floor, floors=(), old=None):
    """The stone in a cut: a block with a cup whose floor is at the height floor, and older floors under it."""
    top = floor + 0.28
    c.polygon([(x - 0.95, 0.03), (x + 0.95, 0.03), (x + 0.95, floor + 0.08), (x + 0.5, top), (x + 0.38, top), (x + 0.36, floor),
               (x - 0.36, floor), (x - 0.38, top), (x - 0.5, top), (x - 0.95, floor + 0.08)], fill=ROCK, color="ink", width=0.8)
    for f in floors:
        c.polygon([(x - 0.35, f - 0.07), (x + 0.35, f - 0.07), (x + 0.35, f), (x - 0.35, f)], fill="white", color="ink", width=0.5)


def body(c, x, y):
    """A polyp in a cut that sits on a floor at the height y."""
    for side in (-1, 1):
        for q in (((0.2, 0.52), (0.36, 0.66), (0.42, 0.86)), ((0.28, 0.5), (0.52, 0.56), (0.66, 0.7))):
            p = curve(*q) * (side, 1) + (x, y)
            c.polygon(sh.tube(p, 0.085), fill=OUTER, color="ink", width=0.5)
            c.path(p[:-2], color=tint("series3", 0.2), width=1.2)
    c.polygon(both(curve((0.33, 0.02), (0.33, 0.3), (0.31, 0.5), (0.18, 0.62), (0.07, 0.62)), x, y), fill=OUTER, color="ink", width=0.7)
    c.polygon(both(curve((0.275, 0.075), (0.275, 0.3), (0.25, 0.47), (0.16, 0.56), (0.06, 0.58)), x, y), fill=JELLY, color="ink", width=0.35)
    c.polygon(both(curve((0.25, 0.1), (0.25, 0.3), (0.225, 0.45), (0.14, 0.54), (0.055, 0.57)), x, y), fill=INNER, color="ink", width=0.35)
    c.polygon(both(curve((0.17, 0.17), (0.17, 0.3), (0.15, 0.4), (0.06, 0.47), (0.035, 0.63)), x, y), fill="white", color="ink", width=0.5)
    c.segment((x - 0.034, y + 0.63), (x + 0.034, y + 0.63), color="white", width=1.8)


def bands(c, x0, x1, crystals=False):
    """The enlarged piece: cells of the outer layer, the film, the stone."""
    c.polygon([(x0, 0.76), (x1, 0.76), (x1, 1.14), (x0, 1.14)], fill=OUTER, color="ink", width=0.7)
    for u in np.linspace(x0, x1, 5)[1:-1]:
        c.segment((u, 0.76), (u, 1.14), color="ink", width=0.5)
    for u in (np.linspace(x0, x1, 5)[1:] + np.linspace(x0, x1, 5)[:-1]) / 2:
        c.circle((u, 1.0), 0.05, color="ink", width=0.4, fill="white", n=20)
    c.polygon([(x0, 0.03), (x1, 0.03), (x1, 0.42), (x0, 0.42)], fill=ROCK, color="ink", width=0.7)
    for u in (x0, x1):
        c.segment((u, 0.42), (u, 0.76), color="ink", width=0.7)
    if crystals:
        rs = np.random.RandomState(2)
        for u in np.linspace(x0 + 0.05, x1 - 0.05, 13):
            h = rs.uniform(0.12, 0.27)
            d = rs.uniform(-0.05, 0.05)
            c.polygon([(u - 0.028, 0.42), (u + 0.028, 0.42), (u + d, 0.42 + h)], fill=ROCK, color="ink", width=0.5)


@figure("a1-05-coral-cup", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Panel a: a polyp cut in half sits in a cup of stone. Panel b, enlarged: sea water at pH 8.2, a row of cells of the outer"
            " layer at pH 7.4, a film at pH 8.7, stone below; calcium goes into the film and acid out of it. Panel c: crystals grow"
            " in the film. Panel d: the polyp sits higher, with two closed floors under it.")
def coral_cup(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    x = 0.98
    cup(a, x, 0.32)
    body(a, x, 0.33)
    a.text((2.0, 1.2), "\\strut mouth", pos="right", gap=0)
    leader(a, (1.97, 1.2), (x + 0.03, 0.99))
    a.text((2.05, 0.62), "\\strut stone", pos="right", gap=0)
    leader(a, (2.02, 0.6), (x + 0.75, 0.3))
    a.caption = "a cup of stone"
    x0, x1 = 0.68, 1.36
    bands(b, x0, x1)
    b.path([(0.82, 0.52), (0.82, 1.2)], color="ink", width=1.3, arrow="->")
    b.path([(1.2, 1.3), (1.2, 0.52)], color="ink", width=1.3, arrow="->")
    b.text((0.62, 0.6), "\\strut acid", pos="left", gap=0)
    leader(b, (0.64, 0.6), (0.8, 0.6))
    b.text((0.6, 1.32), "\\strut calcium", pos="left", gap=0)
    leader(b, (0.63, 1.32), (1.17, 1.27))
    for y, words in ((1.3, "sea water, pH 8.2"), (0.95, "cells, pH 7.4"), (0.59, "film, pH 8.7"), (0.22, "stone")):
        b.text((1.43, y), "\\strut " + words, pos="right", gap=0)
    b.caption = "acid out, calcium in"
    bands(d, x0, x1, crystals=True)
    d.text((1.43, 0.55), "\\strut new crystals", pos="right", gap=0)
    d.text((1.43, 0.95), "\\strut cells", pos="right", gap=0)
    d.text((1.43, 0.22), "\\strut stone", pos="right", gap=0)
    d.caption = "crystals grow"
    cup(e, x, 0.5, floors=(0.42, 0.26))
    body(e, x, 0.51)
    e.text((2.05, 0.62), "\\strut old", pos="right", gap=0)
    e.text((2.05, 0.62 - 0.165), "\\strut floors", pos="right", gap=0)
    leader(e, (2.02, 0.52), (x + 0.33, 0.385))
    leader(e, (2.02, 0.52), (x + 0.33, 0.225))
    e.caption = "one floor higher"
