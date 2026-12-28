"""F3, Chapter 8, fig:f3-08-opening-plate. A methyl group moves from the sulfur of SAM to an oxygen, in a single
step."""

import numpy as np
from _f3_08 import sam
from _f3_kit import CODE, Mol, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-08-opening-plate",
    size=(5.29, 2.4),
    alt="On the left a molecule called S-adenosylmethionine, SAM, is drawn in outline. Its sulfur atom"
    " carries a positive charge and joins three groups: a methyl group drawn as a small carbon with three"
    " hydrogens, a large adenosyl group drawn as a box, and a chain drawn as a second box. A nucleophile,"
    " an oxygen with a lone pair and a minus charge on a small molecule, sits to the right of the methyl"
    " group, on the side opposite the sulfur. A curved arrow runs from the oxygen lone pair to the methyl"
    " carbon, and a second curved arrow runs from the carbon-to-sulfur bond onto the sulfur. On the right,"
    " after a reaction arrow, the products are drawn: the methyl group now joined to the oxygen of the"
    " small molecule, and the sulfur now neutral with only two groups, labelled S-adenosylhomocysteine. A"
    " caption reads one methyl group changes its owner, in a single step.")
def opening_plate(c):
    inch(c)
    m = sam(c, (0.85, 0.1), b=0.34)
    o = Mol(c, m["C"] + (0.78, 0), "O:O- 0,0; R:R O -30", b=0.34, width=1.2)
    q = o.lone("O", 110, color="dna")
    push(c, q + (-0.03, 0.045), m["C"] + (0.12, 0.1), bend=-0.1)
    push(c, m.mid("S", "C", 0.55) + (0, -0.04), m["S"] + (0.07, -0.1), bend=0.09)
    go(c, 2.55, 3.0, 0.1)
    m = Mol(c, (3.72, 0.1), "S:S 0,0", b=0.34)
    m.lone("S", 35, -35)
    for s, words in ((1, "adenosyl"), (-1, "methionine|chain")):
        q = np.array([3.45, 0.1 + 0.42 * s])
        c.segment((3.67, 0.1 + 0.08 * s), q, width=1.2)
        h = 0.12 if s > 0 else 0.2
        c.rounded_rect(
            q[0] - 0.38,
            q[1] - h + 0.1 * s,
            q[0] + 0.38,
            q[1] + h + 0.1 * s,
            0.05,
            fill=tint("dna", 0.8),
            color="ink",
            width=0.8,
        )
        lines(c, q + (0, 0.1 * s), words, pos="center")
    c.label((4.15, 0.1), "+", pos="center")
    m = Mol(c, (4.5, 0.1), "C:H3C 0,0; O:O C 0; R:R O -30", b=0.34, width=1.2, hi="C C-O")
    c.text((0.75, -0.8), "SAM", pos="center")
    c.text((3.5, -0.8), "S-adenosylhomocysteine", pos="center")
    c.text((2.55, -1.1), "one methyl group changes its owner, in a single step", pos="center", color="accent")
