"""F3, Chapter 1, fig:f3-01-summary. The chapter in four panels: four bonds, catenation, isomers and the frame of
life."""

import math

from _f3_01 import COS30, zigzag
from _f3_kit import CODE, Mol, chem, frame, hexagon, inch, panels  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-summary",
    size=(5.02, 2.3),
    alt="Four panels left to right. The first, four bonds, a central carbon with four lines to the corners of"
    " a tetrahedron. The second, catenation, a zigzag chain, a branched chain and a ring of carbon. The"
    " third, isomers, two different skeletons sharing the formula C4H10. The fourth, the frame of life, a"
    " ring of carbon with a small group drawn in the accent colour hung on it. A thin arrow joins the"
    " four, from the single atom to the molecule of life.")
def summary(c):
    inch(c)

    def bonds(p):
        Mol(p, (0, 0), "C 0,0; H1 C 100; H2 C -160; H3 C -80 /; H4 C -20 >", b=0.33, width=1.1)

    def chains(p):
        zigzag(p, (-0.42, 0.47), 5, 0.24)
        zigzag(p, (-0.42, -0.07), 5, 0.24)
        p.segment((-0.42 + 0.24 * COS30, -0.01), (-0.42 + 0.24 * COS30, 0.23), width=1.2)
        hexagon(p, (0, -0.45), 0.2, width=1.2)

    def forms(p):
        zigzag(p, (-0.36, 0.38), 4, 0.27)
        chem(p, (0, 0.08), "C4H10")
        for a in (90, 210, 330):
            p.segment(
                (0, -0.35), (0.27 * math.cos(math.radians(a)), -0.35 + 0.27 * math.sin(math.radians(a))), width=1.2
            )

    def life(p):
        pts = hexagon(p, (0, -0.1), 0.26, width=1.2)
        Mol(p, pts[0], "C 0,0; O:OH C 90", b=0.24, hi="O C-O", width=1.2)

    panels(
        c,
        [
            ("four bonds", bonds, None),
            ("catenation", chains, None),
            ("isomers", forms, None),
            ("the frame of life", life, None),
        ],
        pitch=1.24,
        high=1.75,
    )
    c.arrow((0.1, -1.0), (4.86, -1.0), color="muted", width=1.1)
