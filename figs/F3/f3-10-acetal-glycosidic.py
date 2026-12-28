"""F3, Chapter 10, fig:f3-10-acetal-glycosidic. A second alcohol takes the place of the last OH: an acetal, and between
two sugars the glycosidic bond."""

import numpy as np
from _f3_10 import sugar
from _f3_kit import CODE, Mol, f, go, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-acetal-glycosidic", size=(5.29, 3.4),
        alt="Two reactions, one above the other. The top reaction, left to right: a hemiacetal, a carbon carrying"
            " an O H and an O R, plus a second alcohol R prime O H, with a reaction arrow labelled lose water. The"
            " product on the right is an acetal, the carbon now carrying two groups from oxygen, O R and O R"
            " prime, and no O H, with water leaving. The bottom reaction shows the same step between two sugar"
            " rings: a glucose ring with an O H on its anomeric carbon, plus a second glucose ring offering one of"
            " its O H groups, joining through an oxygen to make a two-sugar molecule, labelled the glycosidic bond"
            " is an acetal. A note reads a hemiacetal plus a second alcohol, minus water, gives an acetal; between"
            " two sugars that acetal is the glycosidic bond.")
def acetal_glycosidic(c):
    inch(c)
    b = 0.36
    y = 0.85
    Mol(c, (0.7, y), "C:C 0,0; O:OR C 90; C1 C 180; C2 C 0; P1:OH C 270", b=b, width=1.2, hi="P1 C-P1")
    c.label((1.4, y), "+", pos="center")
    Mol(c, (1.75, y), "H:H 0,0; O:O H 30; Q1:R' O -30", b=b, width=1.2, hi="H H-O")
    go(c, 2.75, 3.35, y, over="lose water")
    Mol(c, (4.0, y), "C:C 0,0; O:OR C 90; C1 C 180; C2 C 0; P1:OR' C 270", b=b, width=1.2)
    c.label((4.6, y), r"+\;" + f("H2O"), pos="center", color="accent")
    c.text((0.7, y - 0.62), "hemiacetal", pos="center")
    c.text((4.0, y - 0.62), "acetal", pos="center")
    y = -0.62
    s = 0.32
    sugar(c, (0.4, y), s=s, one="down", hi="O1 C1-O1", link=0.25)
    c.label((1.02, y), "+", pos="center")
    sugar(c, (1.55, y), s=s, one="down", hi="O4", link=0.25)
    go(c, 2.2, 2.7, y, under="$" + f("-H2O") + "$")
    m = sugar(c, (3.2, y), s=s, one="", link=0.25)
    n = sugar(c, (4.3, y), s=s, one="down", link=0.25, four=False)
    o = np.array([3.75, y - 0.33])
    c.label(o, f("O"), pos="center", color="accent")
    for q in (m["C1"], n["C4"]):
        d = (q - o) / np.linalg.norm(q - o)
        c.segment(q, o + 0.085 * d, color="accent", width=1.1)
    c.text((0.4, y - 0.68), "glucose", pos="center")
    c.text((1.55, y - 0.68), "glucose", pos="center")
    c.text((3.75, y - 0.68), "glycosidic bond, an acetal", pos="center", color="accent")
    c.text((2.5, y - 1.0), "hemiacetal plus a second alcohol, minus water, gives an acetal", pos="center", color="muted")
