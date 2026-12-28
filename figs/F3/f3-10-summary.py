"""F3, Chapter 10, fig:f3-10-summary. The addition, the way to the acetal, and the ring of glucose."""

from _f3_10 import carbonyl, sugar
from _f3_kit import CODE, Mol, f, inch, panels, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-summary",
    size=(5.13, 2.6),
    alt="Three panels. The left panel shows the carbonyl group: a carbon marked delta plus joined to an"
    " oxygen marked delta minus, with a nucleophile adding to the carbon and an arrow onto the oxygen,"
    " labelled the nucleophile adds to the carbon. The middle panel shows the stages: a carbonyl, then a"
    " hemiacetal with one O H and one O R, then an acetal with two O R groups, labelled add one alcohol,"
    " then a second. The right panel shows the ring of glucose, a six-membered ring closed at the"
    " carbonyl, labelled a hemiacetal glucose makes from its own groups, with the alpha and beta anomers"
    " marked.")
def summary(c):
    inch(c)

    def adds(p):
        m = carbonyl(p, (-0.2, -0.05), b=0.38)
        n = Mol(p, (-0.25, 0.62), "N:Nu- 0,0", base="dna")
        q = n.lone("N", -88, color="accent")
        push(p, q + (0.0, -0.04), m["C"] + (0.0, 0.12), bend=-0.04)
        push(p, m.mid("C", "O") + (0, -0.05), m["O"] + (0, -0.12), bend=-0.1)

    def stages(p):
        b, y = 0.24, 0.15
        Mol(p, (-0.86, y), "C:C 0,0; O:O C 90 =; C1 C 210; C2 C 330", b=b, width=1.1)
        p.arrow((-0.55, y), (-0.35, y), width=1.0)
        Mol(p, (0, y), "C:C 0,0; O:OH C 90; C1 C 180; C2 C 0; P1:OR C 270", b=b, width=1.1, hi="P1 C-P1")
        p.arrow((0.3, y), (0.49, y), width=1.0)
        Mol(p, (0.81, y), "C:C 0,0; O:OR' C 90; C1 C 180; C2 C 0; P1:OR C 270", b=b, width=1.1, hi="O C-O P1 C-P1")
        p.text((0, y - 0.55), "hemiacetal", pos="center")
        p.text((0.81, y - 0.55), "acetal", pos="center")

    def ring(p):
        m = sugar(p, (-0.18, 0.05), s=0.34, one="up", hi="O1 C1-O1", link=0.26)
        q = m["C1"]
        p.segment(q, q + (0, -0.19), color="accent", width=1.1, dash="dashed")
        p.label(q + (0, -0.26), f("OH"), pos="center", color="accent")
        p.text(q + (0.16, 0.27), "beta", pos="right", gap=0)
        p.text(q + (0.16, -0.27), "alpha", pos="right", gap=0)

    panels(
        c,
        [
            ("the addition", adds, "the nucleophile adds|to the carbon"),
            ("the way to an acetal", stages, "add one alcohol,|then a second"),
            ("the ring of glucose", ring, "a hemiacetal made|from its own groups"),
        ],
        high=2.3,
        wide=[1.42, 2.3, 1.45],
        middle=0.08,
    )
