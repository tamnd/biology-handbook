"""F3, Chapter 15, fig:f3-15-summary. One pair of reactions, and the four bonds that it builds and breaks."""

from _f3_15 import pent, ring
from _f3_kit import CODE, Mol, Part, ball, both, card, f, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-15-summary",
    size=(5.13, 3.1),
    alt="One picture in two parts. At the top, the one plan: two units, 1 and 2, a double arrow labelled"
    " condensation, lose water to the right and hydrolysis, add water to the left, and the two units"
    " joined with a water molecule beside them. Below it, four small panels in a row, one per family: a"
    " glycosidic bond between two sugar rings labelled an acetal; an ester labelled an acyl transfer; a"
    " peptide bond labelled an amide; and a phosphodiester bond between two sugars labelled a double"
    " ester. A note across the foot reads one pair of reactions, four bonds, each a group from an earlier"
    " chapter.")
def summary(c):
    inch(c)
    y = 0.95

    def two(x, d):
        for k, s in ((1, -1), (2, 1)):
            c.circle((x + s * d, y), 0.17, fill=tint("protein", 0.7), color="ink", width=1.0)
            c.label((x + s * d, y), str(k), pos="center")

    two(1.0, 0.27)
    both(c, 1.75, 3.3, y, "condensation: lose water", "hydrolysis: add water")
    c.segment((3.85, y), (4.1, y), color="accent", width=2.0)
    two(3.95, 0.24)
    c.label((4.65, y), r"+\;" + f("H2O"), pos="center", color="water")

    def sugars(p):
        for x in (-0.3, 0.3):
            ring(p, (x, 0.06), 0.18)
        p.label((0, -0.14), f("O"), pos="center", color="accent")
        p.segment((-0.125, 0.05), (-0.055, -0.08), color="accent", width=1.3)
        p.segment((0.125, 0.05), (0.055, -0.08), color="accent", width=1.3)

    def ester(p):
        Mol(
            p,
            (0.02, 0.0),
            "C:C 0,0; O1:O C 90 =; O2:O C -30; C5 O2 30; C1 C 210; C2 C1 150; C3 C2 210",
            b=0.21,
            width=1.1,
            hi="C O2 C-O2",
        )

    def amide(p):
        Mol(
            p,
            (-0.1, 0.02),
            "C:C 0,0; O:O C 90 =; N:N C -30; H1:H N 270; C1 C 210; C2 N 30; C3 C1 150; C4 C2 -30",
            b=0.23,
            width=1.1,
            hi="C N C-N",
        )

    def double(p):
        for x in (-0.36, 0.36):
            pent(p, (x, 0), 0.14)
        p.segment((-0.23, 0.03), (0.23, 0.03), color="accent", width=1.5)
        ball(p, (0, 0.03), 0.11, "P", "energy", 0.7)

    for i, (pic, name, note) in enumerate(
        (
            (sugars, "glycosidic|bond", "an acetal"),
            (ester, "ester", "an acyl transfer"),
            (amide, "peptide|bond", "an amide"),
            (double, "phosphodiester|bond", "a double ester"),
        )
    ):
        x = 0.625 + 1.275 * i
        card(c, x - 0.605, -1.12, x + 0.605, 0.38)
        pic(Part(c, (x, 0.0)))
        lines(c, (x, -0.58), name, pos="center")
        c.text((x, -0.97), note, pos="center", color="accent")
    c.text(
        (2.54, -1.3),
        "one pair of reactions, four bonds, each a group from an earlier chapter",
        pos="center",
        color="muted",
    )
