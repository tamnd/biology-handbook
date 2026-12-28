"""F3, Chapter 8, fig:f3-08-summary. The swap of a group, its two paths, and SAM."""

from _f3_08 import cation
from _f3_kit import CODE, Mol, attack, both, inch, lines, panels  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-summary",
    size=(5.13, 2.5),
    alt="Three panels. The left panel shows the one move: a nucleophile Nu with a lone pair sends a curved"
    " arrow to a carbon that carries a leaving group L, and a second arrow runs from the carbon-to-L bond"
    " onto L, labelled one group for another. The middle panel shows the two paths: an upper row with a"
    " backside attack and the words one step, inversion, rate on both; and a lower row with a flat"
    " plus-charged carbon and the words two steps, carbocation, rate on the carbon. The right panel shows"
    " SAM, a methyl group on a plus-charged sulfur, with an arrow to a target and SAH left behind,"
    " labelled the methyl donor of the cell.")
def summary(c):
    inch(c)

    def one(p):
        attack(p, (-0.48, 0), b=0.31, nu="Nu-", lg="L", far=2.1)

    def two(p):
        attack(p, (-0.38, 0.62), b=0.24, nu="Nu-", lg="L", far=2.0, arms="H H H")
        lines(p, (0, 0.2), "one step: inversion,|rate on both", pos="center")
        cation(p, (-0.02, -0.28), b=0.28, lobes=False)
        lines(p, (0, -0.72), "two steps: carbocation,|rate on the carbon", pos="center")

    def three(p):
        Mol(p, (-0.52, 0.2), "S:S+ 0,0; C:CH3 S 0; C1 S 120; C2 S 240", b=0.32, width=1.2, hi="C S-C")
        p.arrow((0.04, 0.2), (0.32, 0.2), color="accent", width=1.1)
        p.text((0.55, 0.2), "target", pos="center")
        p.text((0, -0.3), "SAH is left behind", pos="center")

    panels(
        c,
        [
            ("one group|for another", one, "one bond made,|one bond broken"),
            ("the two paths", two, ""),
            ("SAM", three, "the methyl donor|of the cell"),
        ],
        high=2.55,
        wide=[1.62, 1.82, 1.72],
        middle=0.05,
    )
