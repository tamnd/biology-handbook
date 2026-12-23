"""F2, Chapter 6, fig:hbond-net. A patch of liquid water: about a dozen bent water molecules joined by many dotted
hydrogen bonds, with one central molecule bonded to four neighbours."""

import math

import numpy as np

from _f2_06 import CODE, WATER, water_molecule, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-06-hbond-net", size=(w(0.8), 2.8), aspect="auto",
        alt="A patch of liquid water. About a dozen bent water molecules are drawn, each with its oxygen marked with a"
            " small minus and its two hydrogen atoms marked with small plus signs. Many dotted lines join a hydrogen of"
            " one molecule to the oxygen of a neighbour. One central molecule is joined to four others, two through its"
            " own hydrogen atoms and two through its oxygen. A note reads: each molecule bonds to about four"
            " neighbours.")
def hbond_net(c):
    rng = np.random.default_rng(6)
    centre = (2.5, 1.9)
    # four neighbours around the centre, plus a few more molecules
    around = []
    for k in range(4):
        a = math.radians(55 + 90 * k)
        around.append((centre[0] + 1.25 * math.cos(a), centre[1] + 1.25 * math.sin(a)))
    extra = [(0.7, 0.5), (4.3, 0.6), (0.6, 3.3), (4.4, 3.2), (2.5, 3.7), (2.5, 0.1)]

    all_mol = [(centre, 90.0)] + [(p, math.degrees(math.atan2(centre[1] - p[1], centre[0] - p[0])))
                                  for p in around]
    all_mol += [(p, rng.uniform(0, 360)) for p in extra]

    # draw hydrogen bonds first: centre to its four neighbours, plus a few among the rest
    for p in around:
        c.segment(centre, p, color="muted", width=0.7, dash="dotted")
    bonds = [((0.7, 0.5), around[1]), ((4.3, 0.6), around[0]), ((0.6, 3.3), around[2]),
             ((4.4, 3.2), around[3]), ((2.5, 3.7), around[2]), ((2.5, 0.1), around[1])]
    for a, b in bonds:
        c.segment(a, b, color="muted", width=0.6, dash="dotted")

    for at, ang in all_mol:
        water_molecule(c, at, r=0.17, angle=ang, charges=True)

    c.text((2.5, -0.55), "each molecule bonds to about four neighbours",
           pos="below", size="footnotesize", color="mutedtext")
