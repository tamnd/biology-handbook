"""F3, Chapter 1, fig:chains-rings. The three ways carbon joins to itself: a chain, a branch and a ring.

Drawn by hand as skeletal structures, each corner and end a carbon atom, the hydrogen atoms left out.
"""

import math

from _f3_01 import CODE, chain, w, zigzag  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-chains-rings", size=(w(1), 2.3),
        alt="Three skeletal carbon frames in a row. On the left, a straight zigzag chain of six carbon atoms,"
            " labelled chain. In the middle, a zigzag chain with one carbon branching off the middle, labelled"
            " branch. On the right, a six-membered ring of carbon drawn as a hexagon, labelled ring. Each corner"
            " and end of a line is a carbon atom.")
def chains_rings(c):
    # a straight chain of six carbon atoms
    pts = zigzag(-3.4, 0.4, 6, step=0.42, rise=0.3)
    chain(c, pts)
    c.text((-3.4, -0.6), "chain", pos="center", size="footnotesize")

    # a branch: a chain of five with one carbon hung off the middle
    base = zigzag(0.0, 0.4, 5, step=0.42, rise=0.3)
    chain(c, base)
    mid = base[2]
    c.segment(mid, (mid[0], mid[1] + 0.5))
    c.text((0.0, -0.6), "branch", pos="center", size="footnotesize")

    # a ring of six carbon atoms, a hexagon
    cx, cy, R = 3.4, 0.55, 0.6
    ring = [(cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a)))
            for a in (90, 150, 210, 270, 330, 30)]
    chain(c, ring + [ring[0]])
    c.text((3.4, -0.6), "ring", pos="center", size="footnotesize")
