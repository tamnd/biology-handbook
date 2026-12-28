"""F3, Chapter 12, fig:f3-12-summary. The alpha carbon becomes a nucleophile, the aldol reaction joins and cuts, and
the Claisen condensation joins two acetyl groups."""

import numpy as np
from _f3_12 import beads, takes
from _f3_kit import CODE, Mol, inch, panels  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-12-summary",
    size=(5.13, 2.6),
    alt="Three panels. The left panel shows a carbonyl with its alpha carbon; a base lifts the alpha hydrogen"
    " to give an enolate, whose alpha carbon carries a lone pair in the accent colour; the title reads"
    " make it a nucleophile. The middle panel shows two three-carbon pieces above and a six-carbon sugar"
    " below: a downward arrow, the aldol reaction, joins them with a new bond, which is ringed, and an"
    " upward arrow, the retro-aldol, cuts the sugar into the two pieces. The right panel shows two"
    " acetyl-CoA, each a two-carbon unit joined to S CoA, running a Claisen condensation to a four-carbon"
    " chain; a note reads joins carbon to carbon.")
def summary(c):
    inch(c)

    def make(p):
        m = Mol(
            p,
            (-0.36, 0.42),
            "C1:C 0,0; O1:O C1 90 =; C3 C1 210; C2:C C1 330; H1:H C2 30",
            b=0.32,
            width=1.2,
            hi="H1 C2-H1",
        )
        m.at = np.array([-0.36, 0.42])
        takes(p, m, "H1", "C2", (0.6, 0.42), 180, bend=0.05)
        p.arrow((0, 0.1), (0, -0.1), width=1.0)
        m = Mol(p, (-0.2, -0.35), "C1:C 0,0; O1:O C1 90 =; C3 C1 210; C2:C C1 330", b=0.27, width=1.2, hi="C2")
        m.lone("C2", 30, color="accent")
        p.label(m["C2"] + (0.0, 0.15), "-", pos="center", color="accent")
        p.text((0.0, -0.66), "the enolate", pos="center", color="muted")

    def both_ways(p):
        beads(p, -0.6, 0.4, 3, 0.18, 0.055, "l")
        beads(p, 0.24, 0.4, 3, 0.18, 0.055, "r")
        p.arrow((-0.12, 0.2), (-0.12, -0.25), color="accent", width=1.2)
        p.arrow((0.12, -0.25), (0.12, 0.2), width=1.2)
        p.text((-0.18, -0.02), "aldol", pos="left", gap=0, color="accent")
        p.text((0.18, -0.02), "retro-aldol", pos="right", gap=0)
        p.circle((0, -0.45), 0.1, color="accent", fill=tint("accent", 0.85), width=0.9, layer=BACK)
        beads(p, -0.5, -0.45, 6, 0.2, 0.055, "lr")

    def claisen(p):
        y = 0.4
        for x in (-0.6, 0.22):
            Mol(p, (x, y), "C1 0,0; O1:O C1 90 =; S1:SCoA C1 330; C2 C1 210", b=0.22, width=1.2)
        p.label((-0.03, y + 0.08), "+", pos="center")
        p.arrow((0, 0.12), (0, -0.1), width=1.0)
        Mol(
            p,
            (0.1, -0.42),
            "C1 0,0; O1:O C1 90 =; S1:SCoA C1 330; C2 C1 210; C3 C2 150; O3:O C3 90 =; C4 C3 210",
            b=0.24,
            width=1.2,
            hi="C2-C3",
        )

    panels(
        c,
        [
            ("make it a nucleophile", make, "a base lifts|the alpha H"),
            ("join and cut", both_ways, "the aldol reaction,|forward and back"),
            ("the Claisen", claisen, "joins carbon|to carbon"),
        ],
        high=2.35,
        wide=[1.52, 1.86, 1.72],
        middle=0.07,
    )
