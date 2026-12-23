"""F2, Chapter 6, fig:ice-lattice. Liquid water packed fairly close in no fixed pattern (left) against ice, an open
six-sided lattice with empty space at the centre of each ring (right)."""

import math

import numpy as np

from _f2_06 import CODE, WATER, water_molecule, w  # noqa: F401
from bhb.figlib import figure


def hexagon(cx, cy, r):
    return [(cx + r * math.cos(math.radians(60 * k - 90)), cy + r * math.sin(math.radians(60 * k - 90)))
            for k in range(6)]


@figure("f2-06-ice-lattice", size=(w(0.95), 2.8), aspect="auto",
        alt="Two drawings side by side. On the left, liquid water: bent water molecules packed fairly close in no"
            " fixed pattern, with many dotted hydrogen bonds in all directions and the molecules fairly near one"
            " another. On the right, ice: the same molecules locked into an open six-sided lattice, each molecule"
            " joined to four neighbours at fixed angles, with clear empty space at the centre of each ring. A note"
            " reads: ice holds its neighbours apart, so it takes up more room.")
def ice_lattice(c):
    # LEFT: the liquid, fairly close random packing
    rng = np.random.default_rng(4)
    pts = []
    for gx in range(4):
        for gy in range(4):
            p = (0.6 + gx * 0.75 + rng.uniform(-0.12, 0.12), 0.6 + gy * 0.68 + rng.uniform(-0.12, 0.12))
            pts.append(p)
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            d = math.hypot(a[0] - b[0], a[1] - b[1])
            if d < 0.95:
                c.segment(a, b, color="muted", width=0.5, dash="dotted")
    for p in pts:
        water_molecule(c, p, r=0.12, angle=rng.uniform(0, 360), color=WATER)
    c.text((1.7, -0.25), "liquid: packed close", pos="below", size="footnotesize", color="mutedtext")

    # RIGHT: ice, an open hexagonal lattice
    x0, y0, R = 7.0, 1.7, 0.75
    centres = [(x0, y0), (x0 + R * 1.5, y0 + R * math.sin(math.radians(60)) * 1),
               (x0 + R * 1.5, y0 - R * math.sin(math.radians(60)) * 1), (x0 - R * 1.5, y0)]
    drawn = {}
    for cen in centres:
        verts = hexagon(cen[0], cen[1], R)
        for k in range(6):
            a, b = verts[k], verts[(k + 1) % 6]
            c.segment(a, b, color="muted", width=0.6, dash="dotted")
        for v in verts:
            key = (round(v[0], 2), round(v[1], 2))
            drawn[key] = v
    for v in drawn.values():
        water_molecule(c, v, r=0.12, angle=90.0, color=WATER)
    c.text((x0, -0.25), "ice: open lattice, takes up more room",
           pos="below", size="footnotesize", color="mutedtext")
