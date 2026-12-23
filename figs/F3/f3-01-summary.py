"""F3, Chapter 1, fig:summary. The chapter in one picture: four bonds, catenation, isomers, the frame of life."""

import math

from _f3_01 import CODE, chain, w, zigzag  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-01-summary", size=(w(0.95), 2.3), panels=4,
        alt="Four panels. The first, four bonds, a central carbon with four lines to the corners of a tetrahedron."
            " The second, catenation, a zigzag chain above a hexagon ring of carbon. The third, isomers, a straight"
            " skeleton beside a branched one, both C4H10. The fourth, the frame of life, a hexagon ring of carbon"
            " with a small group in the accent colour hung on it.")
def summary(a, b, c, d):
    # panel 1: four bonds to a tetrahedron
    a.segment((0, 0), (-0.6, 0.6))
    a.segment((0, 0), (0.6, 0.6))
    a.segment((0, 0), (-0.45, -0.6))
    a.segment((0, 0), (0.45, -0.6))
    a.text((0, 0), "C", pos="center")
    a.text((0, -1.3), "four bonds", pos="center", size="footnotesize")

    # panel 2: catenation, a chain over a ring
    chain(b, zigzag(0.0, 0.7, 5, step=0.34, rise=0.24))
    ring = [(0.0 + 0.45 * math.cos(math.radians(t)), -0.5 + 0.45 * math.sin(math.radians(t)))
            for t in (90, 150, 210, 270, 330, 30)]
    chain(b, ring + [ring[0]])
    b.text((0, -1.5), "catenation", pos="center", size="footnotesize")

    # panel 3: two isomers of C4H10
    chain(c, zigzag(-0.55, 0.4, 4, step=0.3, rise=0.22))
    cx, cy = 0.65, 0.4
    c.segment((cx, cy), (cx, cy + 0.34))
    c.segment((cx, cy), (cx - 0.3, cy - 0.22))
    c.segment((cx, cy), (cx + 0.3, cy - 0.22))
    c.text((0, -1.3), r"\mathrm{C_4H_{10}}: two forms", pos="center", size="footnotesize", math=True)

    # panel 4: a ring with a group hung on it
    ring4 = [(0.0 + 0.5 * math.cos(math.radians(t)), 0.3 + 0.5 * math.sin(math.radians(t)))
             for t in (90, 150, 210, 270, 330, 30)]
    chain(d, ring4 + [ring4[0]])
    d.circle((ring4[5][0] + 0.45, ring4[5][1] + 0.1), 0.17, fill=tint("accent", 0.5), color="ink", width=0.8)
    d.segment(ring4[5], (ring4[5][0] + 0.3, ring4[5][1] + 0.07))
    d.text((0, -1.1), "the frame of life", pos="center", size="footnotesize")
