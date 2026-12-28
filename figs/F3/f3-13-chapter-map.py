"""F3, Chapter 13, fig:f3-13-chapter-map. The six stops of the chapter, from the amine to the bases of DNA."""

import numpy as np
from _f3_13 import loop
from _f3_kit import CODE, Mol, chapter_map, f, hexagon, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-chapter-map",
    size=(5.02, 1.8),
    alt="A path with six stops, left to right. Nitrogen joins the skeleton, a nitrogen with a lone pair on a"
    " chain. The imine, a carbon-to-nitrogen double bond with water leaving. Vitamin B6 and"
    " transamination, a ring passing an amino group from one acid to another. What makes a flat ring"
    " stable, a hexagon with a circle of shared electrons. Rings with nitrogen, a ring with one atom"
    " marked N. The bases of DNA, two flat rings paired across a ladder. The last stop is drawn in the"
    " accent colour.")
def draw_chapter_map(c):
    inch(c)

    def amine(p, color):
        m = Mol(p, (0.04, -0.02), "N:NH2 0,0; C1 N 210; C2 C1 150", b=0.15, width=1.1, hi="N")
        m.lone("N", 90, color="accent")

    def imine(p, color):
        Mol(p, (-0.06, -0.05), "C1 0,0; C2 C1 210; N:N C1 60 =; C3 N 0", b=0.18, width=1.1, hi="N C1=N")
        p.label((0.12, -0.17), f("H2O"), pos="center", color="dna")

    def passes(p, color):
        hexagon(p, (0, -0.07), 0.12, width=1.0)
        p.text((0, 0.13), "N", pos="center", color="accent")
        p.arrow((-0.28, 0.1), (-0.09, 0.13), width=0.9, color="accent")
        p.arrow((0.09, 0.13), (0.28, 0.1), width=0.9, color="accent")

    def stable(p, color):
        hexagon(p, (0, 0), 0.2, circle=True, width=1.1)

    def with_n(p, color):
        loop(p, (0, 0), "N1 C2 C3 C4 C5 C6", b=0.19, hi="N1")

    def rungs(p, color):
        for x in (-0.16, 0.16):
            p.segment((x, -0.2), (x, 0.2), width=1.8, color="muted")
        for y in (-0.12, 0, 0.12):
            p.segment((-0.15, y), (0.0 + 0.03 * np.sign(y + 0.01), y), width=2.6, color="dna")
            p.segment((0.04 + 0.03 * np.sign(y + 0.01), y), (0.15, y), width=2.6, color="accent")

    chapter_map(
        c,
        [
            ("Nitrogen|joins the|skeleton", amine),
            ("The imine", imine),
            ("Vitamin B6|and trans-|amination", passes),
            ("What makes|a flat ring|stable", stable),
            ("Rings with|nitrogen", with_n),
            ("The bases|of DNA", rungs),
        ],
        width=5.02,
        r=0.33,
    )
