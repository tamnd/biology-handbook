"""A1, Chapter 4, fig:a1-04-sponge-flow (01-the-sponge-pump.md). The way of the water: a chimney cut open, one chamber, one
collar cell. The water is in the accent."""

import numpy as np

from _a1_04 import CODE, SPONGE, at, lines, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

H = 2.45
RATIO = (1.95, 1.45, 1.5)
BODY, CELL = tint(SPONGE, 0.75), tint(SPONGE, 0.5)


def water(c, pts, width=1.3, arrow="->"):
    c.path(pts, color="accent", width=width, arrow=arrow)


def cell(c, x, y, s, angle):
    """A collar cell of the length 1 with its tail along +x, placed with its body at (x, y)."""
    tail = np.linspace(0, 1, 24)
    line = np.stack([0.16 + 0.62 * tail, 0.07 * np.sin(2 * np.pi * 1.3 * tail) * tail**0.5], axis=1)
    c.path(at(line, x, y, s, angle=angle), color="ink", width=0.7)
    for m in (1, -1):
        c.path(at([(0.13, 0.09 * m), (0.42, 0.15 * m)], x, y, s, angle=angle), color="ink", width=0.7)
    c.polygon(at(sh.blob(0.2, 0.17, 0.0), x, y, s, angle=angle), fill=CELL, color="ink", width=0.7)


@figure("a1-04-sponge-flow", size=(w(1), 2.8), panels=3, ratios=RATIO,
        alt="Three drawings, each a part of the one before. A chimney of a sponge cut open: four arrows go in through pores"
            " and chambers, a wide one leaves at the osculum. One chamber: a ring of cells with their tails inwards. One collar"
            " cell: a body, a ring of rods, a tail, and food held outside the collar.")
def sponge_flow(a, b, d):
    for c, wide in zip((a, b, d), RATIO):
        c.view(0, wide, 0, H)
    # (a) the cut chimney: two walls, a floor and the open middle
    x, half, hole = 0.97, 0.62, 0.17
    out = [(x - half, 0.42), (x - half + 0.02, 1.1), (x - half + 0.12, 1.78), (x - hole - 0.02, 1.9), (x - hole, 1.75), (x - hole, 0.72),
           (x, 0.6)]
    right = [(2 * x - p, q) for p, q in out[:-1][::-1]]
    a.polygon(out + right, fill=BODY, color="ink", width=0.9)
    for m in (1, -1):
        for y in (0.98, 1.48):
            xc = x + 0.4 * m
            edge = x + (half - (0.01 if y < 1.2 else 0.07)) * m
            canal = sh.spline(np.array([(edge, y - 0.06), (xc, y), (x + hole * m, y + 0.09)]), n=8)
            a.path(canal, color="white", width=5.0)
            a.circle((xc, y), 0.105, color="ink", width=0.8, fill="white", n=30)
            for t in np.radians(np.arange(20, 380, 40)):
                a.circle((xc + 0.105 * np.cos(t), y + 0.105 * np.sin(t)), 0.026, color="ink", width=0.4, fill=CELL, n=10)
            water(a, [(edge + 0.26 * m, y - 0.08), (xc + 0.02 * m, y - 0.01)])
    a.path([(x, 0.8), (x, 2.12)], color="accent", width=3.2, arrow="->")
    a.text((x + 0.14, 2.12), "\\strut osculum", pos="right")
    a.text((0.05, 2.12), "\\strut pore", pos="right", gap=0)
    a.segment((0.2, 2.02), (0.39, 1.5), color="muted", width=0.6)
    a.text((x, 0.17), "\\strut chamber")
    a.segment((x + 0.2, 0.27), (x + 0.36, 0.87), color="muted", width=0.6)
    a.caption = "a chimney"
    # (b) one chamber
    x, y, r = RATIO[1] / 2, 1.18, 0.52
    b.circle((x, y), r + 0.12, color=None, fill=BODY, n=60)
    b.circle((x, y), r - 0.1, color=None, fill="white", n=60)
    gaps = (200, 340)
    b.polygon([(x - 0.13, y + r - 0.2), (x + 0.13, y + r - 0.2), (x + 0.13, y + r + 0.2), (x - 0.13, y + r + 0.2)], fill="white", color=None)
    for t in (122, 150, 178, 222, 248, 270, 292, 318, 2, 30, 58):
        q = np.radians(t)
        cell(b, x + r * np.cos(q), y + r * np.sin(q), 0.42, t + 180)
    for t in gaps:
        q = np.radians(t)
        water(b, [(x + 0.76 * np.cos(q), y + 0.76 * np.sin(q)), (x + 0.36 * np.cos(q), y + 0.36 * np.sin(q))])
    b.path([(x, y + 0.02), (x, y + 0.84)], color="accent", width=2.6, arrow="->")
    b.caption = "a chamber"
    # (c) one collar cell
    x, y = 0.66, 0.62
    d.polygon(at(sh.blob(0.3, 0.27, 0.0), x, y), fill=CELL, color="ink", width=0.9)
    d.circle((x, y - 0.03), 0.1, color="ink", width=0.6, fill=tint(SPONGE, 0.2), n=24)
    for k in np.linspace(-1, 1, 9):
        d.segment((x + 0.17 * k, y + 0.245 + 0.03 * (1 - abs(k))), (x + 0.29 * k, y + 0.98), color="ink", width=0.8)
    u = np.linspace(0, 1, 40)
    d.path(np.stack([x + 0.1 * np.sin(2 * np.pi * 1.4 * u) * u**0.5, y + 0.27 + 1.15 * u], axis=1), color="ink", width=1.8)
    for m in (1, -1):
        for q in (0.48, 0.74):
            water(d, [(x + 0.56 * m, y + q - 0.05), (x + 0.12 * m, y + q)], width=1.1)
        water(d, [(x + 0.19 * m, y + 1.02), (x + 0.21 * m, y + 1.42)], width=1.1)
    for px, py in ((-0.26, 0.6), (-0.29, 0.87), (0.27, 0.6), (0.3, 0.88), (-0.235, 0.4), (0.235, 0.41)):
        d.circle((x + px, y + py), 0.036, color="ink", width=0.5, fill="ink", n=12)
    d.text((x, 2.17), "\\strut tail")
    d.text((x + 0.37, 1.72), "\\strut collar", pos="right")
    d.segment((x + 0.39, 1.68), (x + 0.28, 1.58), color="muted", width=0.6)
    d.text((x + 0.42, 0.9), "\\strut food", pos="right")
    d.segment((x + 0.44, 0.92), (x + 0.28, 1.01), color="muted", width=0.6)
    d.caption = "a collar cell"
