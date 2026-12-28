"""F3, Chapter 13, fig:f3-13-summary. The imine, the flat aromatic ring, and the bases that pair and stack."""

from _f3_13 import base, bond_h
from _f3_kit import CODE, Mol, f, hexagon, inch, panels  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-summary",
    size=(5.13, 2.6),
    alt="Three panels. The left panel shows the imine: an amine adding to a carbonyl, water leaving, and a"
    " carbon-to-nitrogen double bond forming, labelled nitrogen adds and water leaves. The middle panel"
    " shows a flat hexagon with a circle inside for the shared ring of electrons, titled a flat ring, with"
    " the notes 4n plus 2 shared electrons and aromatic and steady. The right panel shows two flat bases"
    " paired across a ladder and stacked above another pair, labelled a purine pairs with a pyrimidine,"
    " and pairs stack.")
def summary(c):
    inch(c)

    def imine(p):
        Mol(p, (-0.45, 0.36), "C:C 0,0; O:O C 90 =; C1 C 210; C2 C 330", b=0.28, width=1.2)
        p.label((0.02, 0.36), "+", pos="center")
        Mol(p, (0.25, 0.36), "R1:R 0,0; N:NH2 R1 0", b=0.28, width=1.2, hi="N")
        p.arrow((0, 0.12), (0, -0.16), width=1.0)
        p.label((0.07, -0.02), f("-H2O"), pos="right", gap=0, color="dna")
        Mol(p, (-0.12, -0.45), "C:C 0,0; C1 C 150; C2 C 270; N:N C 30 =; R1:R N -30", b=0.28, width=1.2, hi="C N C=N")

    def flat(p):
        hexagon(p, (0, 0.18), 0.36, circle=True, width=1.4)
        p.label((0, -0.42), r"4n+2", pos="center", color="accent")
        p.text((0, -0.57), "shared electrons", pos="center", color="accent")

    def pairs(p):
        b = 0.13
        for y in (0.42, -0.22):
            u = base(p, (-0.18, y), "A" if y > 0 else "G", b, tail="", bare=True)
            v = base(p, (-0.18 + 4.07 * b, y), "T" if y > 0 else "C", b, tail="", bare=True)
            for i, j in (("N6", "O4"), ("N1", "N3")) if y > 0 else (("O6", "N4"), ("N1", "N3"), ("N2", "O2")):
                bond_h(p, u[i], v[j], 0.03)

    panels(
        c,
        [
            ("the imine", imine, "nitrogen adds,|water leaves"),
            ("a flat ring", flat, "aromatic|and steady"),
            ("the bases of DNA", pairs, "a purine pairs with a|pyrimidine, and pairs stack"),
        ],
        high=2.35,
        wide=[1.6, 1.4, 2.1],
        middle=0.05,
    )
