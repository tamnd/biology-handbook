"""F3, Chapter 12, fig:f3-12-alpha-carbon. Three carbonyl compounds with their alpha carbons, and a ladder of acid
strength."""

from _f3_kit import CODE, Mol, inch, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-alpha-carbon",
    size=(5.02, 3.2),
    alt="Three carbonyl compounds on the left, each with its carbonyl group and its alpha carbon marked."
    " Acetaldehyde, with one alpha carbon carrying three alpha hydrogens. Acetone, with an alpha carbon on"
    " each side of the carbonyl. Pyruvate, with one alpha carbon, the methyl group, next to its ketone. On"
    " the right a vertical ladder of acid strength, strongest acid at the bottom, marked in pKa. An"
    " ordinary carbon-to-hydrogen bond sits high at about 50. Water sits at about 16. An alpha hydrogen"
    " sits at about 20, far below the ordinary carbon-to-hydrogen bond. A note reads the alpha hydrogen"
    " comes off about thirty powers of ten more readily than an ordinary one.")
def alpha_carbon(c):
    inch(c)
    b = 0.36
    rows = (
        (
            "acetaldehyde",
            "C1:C 0,0; O1:O C1 90 =; H1:H C1 330; C2:C C1 210; H2:H C2 120; H3:H C2 210; H4:H C2 300",
            "C2 H2 H3 H4 C2-H2 C2-H3 C2-H4",
        ),
        ("acetone", "C1:C 0,0; O1:O C1 90 =; C2:H3C C1 210; C3:CH3 C1 330", "C2 C3"),
        ("pyruvate", "C1:C 0,0; O1:O C1 90 =; C2:H3C C1 210; C3:COO- C1 330", "C2"),
    )
    for (name, spec, hi), y in zip(rows, (0.95, -0.1, -1.08), strict=False):
        m = Mol(c, (0.85, y), spec, b=b, width=1.2, hi=hi)
        m.patch("C1 O1", "dna", k=0.8, r=0.11)
        c.text((1.72, y + 0.05), name, pos="right", gap=0)

    def at(v):
        return -1.3 + (v - 10) * 0.056

    c.arrow((3.55, at(8)), (3.55, at(56)), color="muted", width=1.1)
    c.text((3.55, at(56) + 0.03), "pKa", pos="above")
    for v in (10, 20, 30, 40, 50):
        c.segment((3.5, at(v)), (3.6, at(v)), color="muted", width=0.9)
        c.label((3.46, at(v)), str(v), pos="left", gap=0, color="muted")
    for v, words, col in (
        (50, "ordinary C{-}H|about 50", "ink"),
        (20, "alpha H|about 20", "accent"),
        (15.7, "water|about 16", "ink"),
    ):
        c.point((3.55, at(v)), color=col, r=3.4)
        y = at(v) + (0.17 if v == 20 else -0.13 if v < 20 else 0)
        c.segment((3.62, at(v)), (3.77, y), color=col, width=0.8)
        lines(c, (3.82, y), words, pos="right", align="left", gap=0, color=col)
    c.arrow((3.1, at(44)), (3.1, at(16)), color="accent", width=1.4)
    lines(c, (3.02, at(30)), "stronger|acid", pos="left", align="right", gap=0, color="accent")
    c.text(
        (2.5, -1.68),
        "the alpha H comes off about thirty powers of ten more readily than an ordinary one",
        pos="center",
        color="muted",
    )
