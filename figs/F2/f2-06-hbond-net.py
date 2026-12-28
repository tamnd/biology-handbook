"""F2, Chapter 6, fig:hbond-net. A patch of liquid water: about a dozen bent water molecules joined by many dotted
hydrogen bonds, with one central molecule bonded to four neighbours."""

import math

from _f2_06 import CODE, w, water_molecule
from bhb.figlib import figure

import numpy as np

U, V = np.array([0.72, 0.5]), np.array([-0.72, 0.5])     # the way from a molecule to the two that it gives to


@figure("f2-06-hbond-net", size=(w(0.8), 2.7),
        alt="A patch of liquid water. About a dozen bent water molecules are drawn, each with its oxygen marked with a"
            " small minus and its two hydrogen atoms marked with small plus signs. Many dotted lines join a hydrogen of"
            " one molecule to the oxygen of a neighbour. One central molecule is joined to four others, two through its"
            " own hydrogen atoms and two through its oxygen. A note reads: each molecule bonds to about four"
            " neighbours.")
def hbond_net(c):
    rng = np.random.default_rng(8)
    at = {(i, j): i * U + j * V + (0 if i == j == 0 else rng.uniform(-0.07, 0.07, 2))
          for i in range(-2, 3) for j in range(-2, 3) if abs(i - j) <= 2 and abs(i + j) <= 2}
    way = lambda p, q: math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
    out = {}
    for (i, j), p in at.items():
        near = [way(p, at[k]) + s for k, s in (((i + 1, j), 52), ((i, j + 1), -52)) if k in at]
        angle = sum(near) / len(near) if near else rng.uniform(60, 120)
        out[i, j] = water_molecule(c, p, r=0.14, angle=angle, marks=True)
    for (i, j) in at:
        for k, h in (((i + 1, j), out[i, j][1]), ((i, j + 1), out[i, j][0])):
            if k not in at:
                continue
            h, q = np.array(h), at[k]
            d = (q - h) / math.dist(q, h)
            mid = (0, 0) in ((i, j), k)
            c.segment(h + 0.1 * d, q - 0.16 * d, color="accent" if mid else "muted", width=1.8 if mid else 1.2,
                      dash="dotted")
    c.text((0, -1.28), "each molecule bonds to about four neighbours", pos="below")
