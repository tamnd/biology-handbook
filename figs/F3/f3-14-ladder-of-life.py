"""F3, Chapter 14, fig:f3-14-ladder-of-life. From alcohol to aldehyde to acid, and the pair of alkene and alkane."""

from _f3_kit import CODE, Mol, both, go, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-14-ladder-of-life",
    size=(5.29, 3.4),
    alt="Two rows. The top row shows the climb of a carbon from an alcohol to an acid: a carbon with an O H"
    " and two H labelled alcohol, an arrow to the right labelled minus two H, oxidation, leading to a"
    " carbon double-bonded to O labelled aldehyde, then an arrow labelled plus O, oxidation, leading to a"
    " carbon with a double-bonded O and an O H labelled carboxylic acid. Small numbers under each give the"
    " oxidation level, minus one, plus one and plus three. The bottom row shows an alkene, two carbons"
    " joined by a double bond, with a two-way arrow to an alkane, the two carbons each carrying an added H"
    " in the accent colour; the forward arrow is labelled plus two H, reduction and the back arrow minus"
    " two H, oxidation. A caption reads a cell climbs and descends these ladders step by step.")
def ladder_of_life(c):
    inch(c)
    b = 0.36
    y = 0.95
    Mol(c, (0.75, y), "C:C 0,0; R1:R C 180; O:OH C 90; H1:H C 0; H2:H C 270", b=b, width=1.2, hi="C")
    Mol(c, (2.72, y - 0.05), "C:C 0,0; R1:R C 210; O:O C 90 =; H1:H C 330", b=b, width=1.2, hi="C")
    Mol(c, (4.6, y - 0.05), "C:C 0,0; R1:R C 210; O:O C 90 =; O2:OH C 330", b=b, width=1.2, hi="C")
    for x, name, level in ((0.75, "alcohol", "-1"), (2.72, "aldehyde", "+1"), (4.6, "carboxylic acid", "+3")):
        c.text((x, y - 0.62), name, pos="center")
        c.label((x, y - 0.8), level, pos="center", color="accent")
    go(c, 1.4, 2.1, y, "$-2\\,\\mathrm{H}$", "oxidation", tone="accent")
    go(c, 3.32, 4.02, y, "$+\\mathrm{O}$", "oxidation", tone="accent")
    c.segment((0.1, -0.08), (5.15, -0.08), color="muted", width=0.7)
    y = -0.72
    Mol(
        c,
        (0.95, y),
        "C1:C 0,0; C2:C C1 0 =; R1:R C1 210; H1:H C1 150; R2:R C2 -30; H2:H C2 30",
        b=b,
        width=1.2,
        hi="C1 C2 C1=C2",
    )
    Mol(
        c,
        (3.95, y),
        "C1:C 0,0; C2:C C1 0; R1:R C1 180; H1:H C1 90; R2:R C2 0; H2:H C2 90; H3:H C1 270; H4:H C2 270",
        b=b,
        width=1.2,
        hi="H3 H4 C1-H3 C2-H4",
    )
    c.text((1.13, y - 0.6), "alkene", pos="center")
    c.text((4.13, y - 0.6), "alkane", pos="center")
    both(c, 2.0, 2.95, y, "$+2\\,\\mathrm{H}$", "$-2\\,\\mathrm{H}$", tone="accent")
    c.text((2.47, y + 0.34), "reduction", pos="center", color="dna")
    c.text((2.47, y - 0.34), "oxidation", pos="center", color="accent")
    c.text((2.63, -1.62), "a cell climbs and descends these ladders step by step", pos="center", color="muted")
