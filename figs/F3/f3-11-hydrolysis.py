"""F3, Chapter 11, fig:f3-11-hydrolysis. Water adds to the carbonyl carbon of an ester, and the alcohol leaves."""

from _f3_11 import acyl
from _f3_kit import CODE, Mol, go, inch, lines, push  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-11-hydrolysis",
    size=(5.29, 2.3),
    alt="A reaction drawn left to right. On the left, an ester R-C double bond O joined to O-R prime, with a"
    " water molecule below carrying a lone pair and a curved arrow from the water oxygen up to the"
    " carbonyl carbon, and a second curved arrow from the double bond onto its oxygen. A reaction arrow"
    " labelled water adds, old group leaves points right. On the right, two products: the carboxylic acid"
    " R-C double bond O joined to O H, and the alcohol H-O-R prime released to one side. A note reads"
    " water cuts the ester: the acyl group ends on the water oxygen as an acid, and the alcohol leaves.")
def hydrolysis(c):
    inch(c)
    b = 0.42
    m = acyl(c, (0.75, 0.2), "OR'", b, shade=False)
    n = Mol(c, m["C"] + (0.0, -0.62), "O:O 0,0; H1:H O 210; H2:H O 330", b=0.28, base="dna")
    q = n.lone("O", 90, color="accent")
    push(c, q + (-0.03, 0.04), m["C"] + (-0.03, -0.1), bend=0.05)
    push(c, m.mid("C", "O", 0.5) + (0.05, 0), m["O"] + (0.11, -0.02), bend=-0.12)
    c.text((0.3, -0.8), "an ester", pos="center")
    go(c, 1.65, 2.55, 0.1, over="water adds,", under="old group leaves")
    m = acyl(c, (3.25, 0.2), "OH", b, shade=False)
    c.circle(m["X"], 0.105, color=None, fill=tint("dna", 0.75), width=0, layer=BACK)
    c.text((3.3, -0.8), "the acid", pos="center")
    c.label((4.05, 0.1), "+", pos="center")
    Mol(c, (4.45, 0.02), "H:H 0,0; O:O H 30; R1:R' O -30", b=b, width=1.2)
    c.text((4.8, -0.8), "the alcohol", pos="center")
    lines(
        c,
        (2.6, -1.0),
        "water cuts the ester: the acyl group ends on the water oxygen|as an acid, and the alcohol leaves",
        pos="below",
        gap=0,
        color="muted",
    )
