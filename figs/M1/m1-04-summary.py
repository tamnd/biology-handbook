"""M1, Chapter 4, fig:m1-04-summary (summary.md). The plate and the three shapes that a chain makes from it."""

from _m1_04 import head, inch, paper, say, small_helix, small_sheet, small_turn
from bhb.figlib import figure

W, H = 5.29, 1.95
E = [(0.02, 1.27), (1.35, 2.60), (2.68, 3.93), (4.01, W - 0.02)]


@figure("m1-04-summary", size=(W, H), alt="Four panels. Plate: two flat plates of a chain that meet at a crease, flat and trans. Helix: a coiled ribbon, bond from residue 5 to residue 1, 3.6 "
        "residues in a turn. Sheet: three flat arrows side by side, bonds from strand to strand, 0.33 nanometres for a residue. Turn: a short loop of four residues that joins two arrows, bond from residue 4 to "
        "residue 1.")
def summary(c):
    inch(c)
    c.view(0, W, 0, H)
    words = [("Plate", "flat, trans", "two hinges each"), ("Helix", "3.6 in a turn", "bond 5 to 1"), ("Sheet", "0.33 nm a residue", "strand to strand"), ("Turn", "4 residues", "bond 4 to 1")]
    for (x0, x1), (name, one, two) in zip(E, words, strict=True):
        x = (x0 + x1) / 2
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, x, H - 0.17, name)
        say(c, x, 0.40, one)
        say(c, x, 0.19, two)
    y = 1.10
    paper(c, (E[0][0] + 0.14, y - 0.16), 0.137, 2, half=2.0, width=1.5, dot=0.045)
    small_helix(c, ((E[1][0] + E[1][1]) / 2, y), 0.058)
    small_sheet(c, ((E[2][0] + E[2][1]) / 2, y), 0.055)
    small_turn(c, ((E[3][0] + E[3][1]) / 2, y), 0.86)
