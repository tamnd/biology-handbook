"""F3, Chapter 10, fig:f3-10-carbonyl-polarity. The oxygen pulls the electrons of the double bond; the two resonance
pictures of a carbonyl group."""

from _f3_10 import carbonyl
from _f3_kit import CODE, Mol, both, dots, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-10-carbonyl-polarity", size=(5.29, 2.2),
        alt="On the left, a carbonyl group: a carbon joined to an oxygen by a double bond. The carbon is marked"
            " with a small delta plus and coloured as electron-poor; the oxygen is marked with a small delta"
            " minus, carries two lone pairs, and is coloured as electron-rich. An arrow along the double bond"
            " points from the carbon to the oxygen, showing the pull of the electrons. On the right, the two"
            " resonance pictures joined by a double-headed resonance arrow: first the plain double bond, then a"
            " picture with a single bond, a full negative charge and a third lone pair on the oxygen, and a full"
            " positive charge on the carbon. A note reads the oxygen pulls the electrons, so the carbon is poor in"
            " electrons and acts as an electrophile.")
def carbonyl_polarity(c):
    inch(c)
    m = carbonyl(c, (0.75, 0.0), b=0.5)
    c.arrow(m["C"] + (0.02, 0.2), m["O"] + (-0.12, 0.2), color="dna", width=1.1)
    c.text(m.mid("C", "O") + (0.16, 0.26), "the oxygen pulls", pos="above", gap=0, color="dna")
    lines(c, (0.5, -0.6), "poor in|electrons", pos="below", gap=0, color="accent")
    lines(c, (1.4, -0.6), "rich in|electrons", pos="below", gap=0, color="dna")
    carbonyl(c, (2.95, 0.0), b=0.42, delta=False)
    c.arrow((3.72, 0), (4.12, 0), width=1.0, both=True)
    c.text((3.92, 0.05), "resonance", pos="above", color="muted")
    m = Mol(c, (4.55, 0), "C:C+ 0,0; O:O- C 0; C1 C 120; C2 C 240", b=0.42, width=1.2)
    for n, col in (("C", "accent"), ("O", "dna")):
        c.circle(m[n], 0.105, color=None, fill=tint(col, 0.72), width=0, layer=BACK)
    m.lone("O", 90, -90, color="dna")
    dots(c, m["O"] + (0.17, -0.01), 0, "dna")
    lines(c, (2.6, -1.1), "the oxygen pulls the electrons, so the carbon is poor in electrons|and acts as an electrophile", pos="below", gap=0, color="muted")
