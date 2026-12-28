"""F3, Chapter 13, fig:f3-13-nitrogen-amine. A nitrogen atom with its lone pair as a base and as a nucleophile, and
three amines."""

from _f3_kit import CODE, Mol, f, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-nitrogen-amine",
    size=(4.75, 3.2),
    alt="On the left, a nitrogen atom with three bonds and one lone pair drawn as two dots, labelled the lone"
    " pair. Below it two uses of the pair: a curved arrow from the lone pair to a proton, labelled a base,"
    " and a curved arrow from the lone pair to a carbonyl carbon marked delta plus, labelled a"
    " nucleophile. On the right, three amines, one below the other: a primary amine with one carbon and"
    " the group N H 2, a secondary amine with two carbons and N H, and a tertiary amine with three carbons"
    " and N. A note reads the lone pair is a base and a nucleophile; the count of carbons names the amine.")
def nitrogen_amine(c):
    inch(c)
    b = 0.4
    m = Mol(c, (0.75, 0.85), "N:N 0,0; H1:H N 210; H2:H N 330; R1:R N 270", b=b, width=1.2)
    m.lone("N", 90, color="accent")
    c.segment((0.82, 0.99), (1.12, 1.14), color="accent", width=0.8)
    c.text((1.16, 1.16), "the lone pair", pos="right", gap=0, color="accent")

    def amine(x, y):
        m = Mol(c, (x, y), "R1:R -1,0; N:N 0,0; H1:H N 110; H2:H N 250", "R1-N", b=0.36, width=1.2)
        return m, m.lone("N", 0, color="accent")

    m, q = amine(0.45, -0.2)
    c.label((1.3, -0.2), f("H+"), pos="center", color="dna")
    push(c, q + (0.04, 0.02), (1.18, -0.14), bend=0.12)
    c.text((0.75, -0.72), "a base", pos="center")
    m, q = amine(0.45, -1.3)
    n = Mol(c, (1.4, -1.3), "C:C 0,0; O:O C 60 =; C1 C -60", b=0.36, width=1.2)
    c.label(n["C"] + (0.17, 0.0), r"\delta^{+}", pos="center", color="accent")
    push(c, q + (0.04, 0.02), n["C"] + (-0.1, 0.03), bend=0.12)
    c.text((0.85, -1.82), "a nucleophile", pos="center")
    c.segment((2.35, 1.25), (2.35, -1.9), color="muted", width=0.7)
    for y, name, spec, hi in (
        (0.85, "primary", "C1:H3C 0,0; N:NH2 C1 0", "C1"),
        (-0.2, "secondary", "N:N 0,0; H1:H N 90; C1:H3C N 210; C2:CH3 N 330", "C1 C2"),
        (-1.3, "tertiary", "N:N 0,0; C3:CH3 N 90; C1:H3C N 210; C2:CH3 N 330", "C1 C2 C3"),
    ):
        Mol(c, (2.95 if "0,0; N" in spec else 3.2, y), spec, b=0.4, width=1.2, hi=hi)
        c.text((3.95, y), name, pos="right", gap=0)
    lines(
        c,
        (2.35, -2.02),
        "the lone pair is a base and a nucleophile;|the count of carbons on the nitrogen names the amine",
        pos="below",
        gap=0,
        color="muted",
    )
