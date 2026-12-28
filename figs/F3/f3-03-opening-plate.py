"""F3, Chapter 3, fig:f3-03-opening-plate. Six molecules of the body, each with its functional group on a patch of
its own colour."""

from _f3_03 import CO, COOH, NH, OH, PO, SH
from _f3_kit import CODE, Mol, adenosine, inch, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-opening-plate",
    size=(5.29, 3.2),
    alt="A gallery of six molecules of the body, drawn as line structures at true size, in two rows of three."
    " On each molecule one small part, its functional group, is lit up on a coloured patch, and a"
    " different colour is used for each group. Ethanol has a blue hydroxyl group, labelled hydroxyl."
    " Pyruvate has a purple carbonyl group, labelled carbonyl. Acetate has a dark red carboxyl group,"
    " labelled carboxyl. Dopamine has a magenta amino group, labelled amino. Cysteine has an olive thiol"
    " group, labelled thiol. AMP has an orange phosphate group, labelled phosphate. The caption says the"
    " group is the part that does the work.")
def opening_plate(c):
    inch(c)
    b, y = 0.27, (0.75, -0.95)
    m = Mol(c, (0.35, y[0]), "C1 0,0; C2 C1 30; O:OH C2 -30", b=b)
    m.patch("O", OH)
    m = Mol(c, (2.25, y[0]), "C3 0,0; C2 C3 30; O2 C2 90 =; C1 C2 -30; O1 C1 -90 =; O3:O- C1 30", b=b)
    m.patch("C2 O2", CO)
    m = Mol(c, (4.25, y[0]), "C1 0,0; C2 C1 30; O1 C2 90 =; O2:O- C2 -30", b=b)
    m.patch("C2 O1 O2", COOH)
    m = Mol(
        c,
        (0.53, y[1]),
        "C1 0.866,0.5; C2 C1 -90 =; C3 C2 210; C4 C3 150 =; C5 C4 90; C6 C5 30 =; O4:HO C4 210; O3:HO C3 -90;"
        "C7 C1 30; C8 C7 -30; N:NH3+ C8 30",
        "C6-C1",
        b=b,
    )
    m.patch("N", NH)
    m = Mol(c, (2.4, y[1]), "CA 0,0; CB CA -30; S:SH CB 30; N:H3N+ CA 210 /; C CA 90; O1 C 150 =; O2:O- C 30", b=b)
    m.patch("S", SH)
    m = adenosine(c, (4.5, y[1] + 0.3), 1, b=0.22, extra="OA3:O- PA 180 - 1.4")
    m.patch("PA OA1 OA2 OA3", PO, r=0.11)
    for x, y1, name, group, color in (
        (0.6, 0.28, "ethanol", "hydroxyl", OH),
        (2.62, 0.28, "pyruvate", "carbonyl", CO),
        (4.5, 0.28, "acetate", "carboxyl", COOH),
        (0.75, -1.68, "dopamine", "amino", NH),
        (2.62, -1.68, "cysteine", "thiol", SH),
        (4.5, -1.68, "AMP", "phosphate", PO),
    ):
        c.text((x, y1), name, pos="center")
        c.text((x, y1 - 0.17), group, pos="center", color=color)
    c.text((2.6, -2.12), "the group is the part that does the work", pos="center", color="muted")
