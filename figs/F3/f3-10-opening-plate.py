"""F3, Chapter 10, fig:f3-10-opening-plate. A nucleophile comes to the carbonyl carbon, and the ring of glucose
opens and shuts there."""

from _f3_10 import carbonyl, sugar
from _f3_kit import CODE, Mol, both, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-opening-plate",
    size=(5.29, 2.7),
    alt="On the left a carbonyl group, a carbon joined to an oxygen by a double bond. The carbon carries a"
    " small delta plus sign and is coloured as electron-poor; the oxygen carries a small delta minus sign"
    " and two lone pairs and is coloured as electron-rich. A nucleophile, drawn with a lone pair,"
    " approaches the carbon from above, and a curved arrow runs from the nucleophile to the carbon. On the"
    " right a ring of glucose is drawn, with a double reaction arrow to the open chain, whose carbonyl"
    " carbon is the old carbon one of the ring. A caption reads the carbonyl group: a carbon poor in"
    " electrons, an oxygen rich in electrons, and the hinge on which the ring of glucose opens and shuts.")
def opening_plate(c):
    inch(c)
    m = carbonyl(c, (0.65, 0), b=0.5)
    n = Mol(c, (0.5, 0.92), "N:Nu- 0,0", base="dna")
    q = n.lone("N", -85, color="accent")
    push(c, q + (0.01, -0.05), m["C"] + (0.0, 0.13), bend=-0.06)
    c.text((0.9, -0.85), "the carbonyl group", pos="center")
    sugar(c, (2.65, 0), one="up", hi="O1 C1-O1")
    both(c, 3.3, 3.65, 0)
    sugar(c, (4.35, 0), one="open", hi="O1 C1=O1")
    c.text((3.6, -0.85), "the ring of glucose opens and shuts", pos="center")
    lines(
        c,
        (2.6, -1.1),
        "a carbon poor in electrons, an oxygen rich in electrons,|and the hinge on which the ring of glucose opens and shuts",
        pos="below",
        gap=0,
        color="muted",
    )
