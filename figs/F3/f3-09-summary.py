"""F3, Chapter 9, fig:f3-09-summary. The two moves, the water that leaves and returns, and the rule for which end."""

from _f3_kit import CODE, Mol, f, inch, panels  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-summary",
    size=(5.13, 2.4),
    alt="Three panels. The left panel shows the two moves on one double bond: an arrow labelled elimination"
    " points from an alcohol to an alkene plus water, and an arrow labelled addition points back, with the"
    " note each other's reverse. The middle panel shows the water that leaves and returns: a double bond"
    " with a water molecule leaving above it, labelled dehydration, and a water molecule arriving below"
    " it, labelled hydration. The right panel shows the rule for the direction: a double bond with the O H"
    " landing on the carbon that has more carbon neighbours, labelled the O H goes to the more substituted"
    " carbon.")
def summary(c):
    inch(c)

    def moves(p):
        p.text((0, 0.42), "alcohol", pos="center")
        p.text((0, -0.42), "alkene + water", pos="center")
        p.arrow((-0.1, 0.28), (-0.1, -0.28), width=1.2)
        p.arrow((0.1, -0.28), (0.1, 0.28), width=1.2, color="accent")
        p.text((-0.17, 0), "elimination", pos="left", gap=0)
        p.text((0.17, 0), "addition", pos="right", gap=0, color="accent")

    def flow(p):
        Mol(
            p,
            (-0.19, 0),
            "C1:C 0,0; C2:C C1 0 = 1.2; C3 C1 150; C4 C1 210; C5 C2 30; C6 C2 -30",
            b=0.32,
            width=1.2,
            hi="C1=C2",
        )
        p.label((0.5, 0.45), f("H2O"), pos="center", color="accent")
        p.arrow((0.08, 0.12), (0.34, 0.38), width=1.0, color="accent")
        p.text((0.22, 0.45), "dehydration", pos="left", gap=0)
        p.label((0.5, -0.45), f("H2O"), pos="center", color="accent")
        p.arrow((0.34, -0.38), (0.08, -0.12), width=1.0, color="accent")
        p.text((0.22, -0.45), "hydration", pos="left", gap=0)

    def rule(p):
        Mol(
            p,
            (-0.33, -0.1),
            "C1:H3C 0,0; C3:CH C1 0 - 1.2; C2:CH3 C3 0 - 1.35; O:OH C3 90",
            b=0.32,
            width=1.2,
            hi="O C3-O",
        )
        p.text((0, -0.42), "propan-2-ol", pos="center")

    panels(
        c,
        [
            ("the two moves", moves, "each other's reverse"),
            ("water in and out", flow, "it leaves|and it returns"),
            ("which end", rule, "the OH goes to the|more substituted carbon"),
        ],
        high=2.2,
        wide=[1.75, 1.65, 1.75],
        middle=0.08,
    )
