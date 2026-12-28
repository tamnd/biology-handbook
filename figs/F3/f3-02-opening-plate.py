"""F3, Chapter 2, fig:f3-02-opening-plate. One molecule of glucose, drawn in six ways."""

from _f3_kit import CODE, Part, ball, chem, inch, known, patch  # noqa: F401
from bhb.figlib import figure, mol


@figure("f3-02-opening-plate", size=(5.29, 3.4),
        alt="One molecule of glucose drawn six ways, in two rows of three. Top row, left to right: the molecular"
            " formula C6H12O6; the condensed formula HOCH2(CHOH)4CHO; and a skeletal formula, a six-membered ring"
            " of lines with O and OH letters at its corners and no carbon letters. Bottom row, left to right: the"
            " same skeletal ring with its hydroxyl groups shaded; a ball-and-stick model of grey carbon balls, red"
            " oxygen balls and small white hydrogen balls joined by rods; and a space-filling model, a solid blob"
            " of overlapping balls with its oxygens showing as red patches. A scale bar of 0.2 nanometres sits"
            " under the bottom row.")
def opening_plate(c):
    inch(c)
    s = 1500
    x, y = (0.8, 2.65, 4.5), (0.9, -0.75)
    chem(c, (x[0], y[0]), "C6H12O6")
    chem(c, (x[1], y[0]), "HOCH2(CHOH)4CHO")
    known(c, (x[2], y[0]), "glucose", b=0.28, width=1.1)
    m = known(c, (x[0], y[1]), "glucose", b=0.28, width=1.1)
    for g in m.groups["hydroxyl group"]:
        m.patch(g, r=0.1)
    mol.balls(Part(c, (x[1], y[1]), s), "glucose", sticks=True)
    mol.balls(Part(c, (x[2], y[1]), s), "glucose")
    for i, words in enumerate(("molecular formula", "condensed formula", "skeletal formula")):
        c.text((x[i], 0.12), words, color="muted")
    for i, words in enumerate(("hydroxyl groups shaded", "ball and stick", "space-filling")):
        c.text((x[i], -1.62), words, color="muted")
    c.segment((3.575 - 0.0001 * s, -1.42), (3.575 + 0.0001 * s, -1.42), width=1.6)
    c.label((3.575, -1.45), r"0.2\,\mathrm{nm}", pos="below")
