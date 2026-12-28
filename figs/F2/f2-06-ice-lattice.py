"""F2, Chapter 6, fig:ice-lattice. Liquid water packed fairly close in no fixed pattern (left) against ice, an open
six-sided lattice with empty space at the centre of each ring (right)."""

import math

from _f2_06 import CODE, w, water_molecule
from bhb.figlib import figure

import numpy as np

R = 0.41       # inches, the side of a ring of the ice
WAY = lambda p, q: math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


@figure("f2-06-ice-lattice", size=(w(0.95), 2.4),
        alt="Two drawings side by side. On the left, liquid water: bent water molecules packed fairly close in no"
            " fixed pattern, with many dotted hydrogen bonds in all directions and the molecules fairly near one"
            " another. On the right, ice: the same molecules locked into an open six-sided lattice, each molecule"
            " joined to four neighbours at fixed angles, with clear empty space at the centre of each ring. A note"
            " reads: ice holds its neighbours apart, so it takes up more room.")
def ice_lattice(c):
    # right: ice, four six-sided rings with an open middle
    corners = {}
    for x, y in ((0, 0), (1, 0), (0.5, 1), (1.5, 1)):
        for k in range(6):
            a = math.radians(60 * k + 30)
            p = (3.1 + R * (math.sqrt(3) * x + math.cos(a)), 0.45 + R * (1.5 * y + math.sin(a)))
            corners[round(p[0], 3), round(p[1], 3)] = (p, k % 2)
    ice = list(corners.values())
    for i, (p, a) in enumerate(ice):
        for q, b in ice[i + 1:]:
            if math.dist(p, q) < R * 1.01:
                c.segment(p, q, color="accent", width=1.3, dash="dotted")
    for p, low in ice:
        # one kind gives both hydrogens to neighbours in the page, the other gives one to the molecule in front of it
        if low:
            water_molecule(c, p, r=0.075, angle=-30)
        else:
            water_molecule(c, p, r=0.075, angle=-98)
    # left: the same number of molecules in the liquid, closer and in no order
    rng = np.random.default_rng(4)
    pts = [(0.15 + 0.37 * i + 0.17 * (j % 2) + rng.uniform(-0.06, 0.06), 0.15 + 0.35 * j + rng.uniform(-0.05, 0.05))
           for j in range(4) for i in range(4)]
    bonds = [(i, j) for i in range(16) for j in range(i + 1, 16) if math.dist(pts[i], pts[j]) < 0.42]
    for i, j in bonds:
        c.segment(pts[i], pts[j], color="accent", width=1.3, dash="dotted")
    for i, p in enumerate(pts):
        near = [b if a == i else a for a, b in bonds if i in (a, b)]
        water_molecule(c, p, r=0.075, angle=(WAY(p, pts[int(rng.choice(near))]) if near else 0) + 52)
    c.text((0.8, -0.2), "liquid: packed close", pos="below")
    c.text((3.6, -0.2), "ice: open lattice, takes up more room", pos="below")
