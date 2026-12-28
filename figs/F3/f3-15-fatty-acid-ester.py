"""F3, Chapter 15, fig:f3-15-fatty-acid-ester. A straight and a bent fatty acid, and three of them that join one
glycerol to a fat."""

import numpy as np
from _f3_15 import tails
from _f3_kit import CODE, Mol, f, fatty, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-15-fatty-acid-ester", size=(5.29, 3.5),
        alt="Two drawings. On the left, one fatty acid: a long zigzag hydrocarbon chain with a carboxyl group"
            " drawn at the right end, labelled greasy chain that water pushes away and charged end that mixes with"
            " water. A second fatty acid below it has a kink in the chain labelled a cis double bond. On the"
            " right, a reaction: three fatty acids and one glycerol, a three-carbon alcohol with three O H groups,"
            " join through three ester bonds with three water molecules leaving, making a fat, a triglyceride; the"
            " arrow is labelled three acyl transfers, lose three waters, and the reverse arrow is labelled"
            " hydrolysis. A caption reads a fatty acid has two ends; three of them on a glycerol make a fat,"
            " joined by esters.")
def fatty_acid_ester(c):
    inch(c)
    m = fatty(c, (1.7, 1.12), 10, b=0.18, flip=True, width=1.2, hi="O1 O2 C1=O1 C1-O2")
    lines(c, (0.68, 0.82), "a greasy chain:|water pushes it away", pos="below", gap=0)
    lines(c, (1.75, 0.6), "a charged end:|it mixes|with water", pos="below", gap=0, color="accent")
    fatty(c, (1.65, -0.52), 11, cis=5, b=0.18, flip=True, width=1.2, hi="C5=C6")
    c.text((1.0, -0.12), "a cis double bond", pos="center", color="accent")
    c.text((1.0, -1.0), "a bent chain", pos="center")
    c.segment((2.38, 1.5), (2.38, -1.65), color="muted", width=0.7)
    gap = 0.4
    def glycerol(x, y, join=False):
        spec = f"C1 0,0; C2 0,-{gap / 0.2:.3f}; C3 0,-{2 * gap / 0.2:.3f}; "
        spec += "; ".join(f"O{i}:{'O' if join else 'OH'} C{i} 0" for i in (1, 2, 3))
        return Mol(c, (x, y), spec, "C1-C2 C2-C3", b=0.2, width=1.2, hi="O1 O2 O3 C1-O1 C2-O2 C3-O3")

    glycerol(2.72, 1.35)
    c.label((3.25, 0.95), "+", pos="center", color="muted")
    tails(c, (3.8, 1.38), acid=True, n=9, b=0.17, hi="O2 C1-O2", side=None)
    c.text((2.8, 0.26), "glycerol", pos="center")
    c.text((4.3, 0.26), "three fatty acids", pos="center")
    c.arrow((3.72, 0.1), (3.72, -0.27), width=1.1)
    c.arrow((3.82, -0.27), (3.82, 0.1), width=1.1)
    lines(c, (3.64, -0.09), "3 acyl transfers,|lose 3 waters", pos="left", align="right", gap=0, color="muted")
    c.text((3.9, -0.09), "hydrolysis", pos="right", gap=0, color="muted")
    g = glycerol(2.95, -0.62, True)
    u = tails(c, (3.38, -0.55), n=9, b=0.17)
    for i, m in enumerate(u):
        v = m["C1"] - g[f"O{i + 1}"]
        c.segment(g[f"O{i + 1}"] + 0.085 * v / np.linalg.norm(v), m["C1"], color="accent", width=1.1)
    c.label((5.05, -0.98), r"+\,3\," + f("H2O"), pos="center", color="water")
    c.text((3.6, -1.66), "a fat, a triglyceride", pos="center")
