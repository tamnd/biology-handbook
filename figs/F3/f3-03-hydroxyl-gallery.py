"""F3, Chapter 3, fig:f3-03-hydroxyl-gallery. Ethanol, glycerol and glucose with one, three and five hydroxyl groups."""

from _f3_03 import OH
from _f3_kit import CODE, Mol, inch, known, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-hydroxyl-gallery", size=(5.29, 1.9),
        alt="Three line structures in a row, each with every hydroxyl group lit on a blue patch. Ethanol, on the"
            " left, has one hydroxyl, labelled one. Glycerol, in the middle, has three hydroxyls, labelled three."
            " Glucose, a six-sided ring on the right, has five hydroxyls, labelled five. A note says the more"
            " hydroxyl groups, the more the molecule mixes with water.")
def hydroxyl_gallery(c):
    inch(c)
    m = Mol(c, (0.25, -0.05), "C1 0,0; C2 C1 30; O:OH C2 -30", b=0.3, width=1.1)
    m.patch("O", OH)
    m = Mol(c, (1.75, -0.05), "O1:HO 0,0; C1 O1 30; C2 C1 -30; C3 C2 30; O3:OH C3 -30; O2:OH C2 -90", b=0.3, width=1.1)
    for a in ("O1", "O2", "O3"):
        m.patch(a, OH)
    m = known(c, (4.4, 0.02), "glucose", b=0.3, width=1.1)
    for g in m.groups["hydroxyl group"]:
        m.patch(g, OH)
    for x, words in ((0.55, "ethanol|one"), (2.27, "glycerol|three"), (4.4, "glucose|five")):
        lines(c, (x, -0.72), words, pos="below", gap=0)
    c.text((2.5, -1.2), "the more hydroxyl groups, the more the molecule mixes with water", pos="center", color="muted")
