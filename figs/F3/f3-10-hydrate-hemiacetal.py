"""F3, Chapter 10, fig:f3-10-hydrate-hemiacetal. Water makes a hydrate of a carbonyl group, an alcohol makes a
hemiacetal."""

from _f3_kit import CODE, Mol, both, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-hydrate-hemiacetal", size=(5.29, 2.9),
        alt="Two reactions drawn one above the other, each left to right with a double reaction arrow for a"
            " balance. The top reaction: a carbonyl group plus H O H, water, on the left, and on the right a"
            " carbon carrying two O H groups, labelled a hydrate. The bottom reaction: the same carbonyl group"
            " plus R O H, an alcohol, on the left, and on the right a carbon carrying one O H group and one O R"
            " group, labelled a hemiacetal. The word reversible stands over each arrow.")
def hydrate_hemiacetal(c):
    inch(c)
    b = 0.36
    for y, who, low, name in ((0.0, "H", "OH", "a hydrate:|two OH groups"), (-1.35, "R", "OR", "a hemiacetal:|one OH, one OR")):
        Mol(c, (0.45, y), "C:C 0,0; O:O C 90 =; C1 C 210; C2 C 330", b=b, width=1.2)
        c.label((1.1, y), "+", pos="center")
        Mol(c, (1.45, y), f"H:H 0,0; O:O H 30; Q1:{who} O -30", b=b, width=1.2, hi="O H Q1 O-H O-Q1")
        both(c, 2.42, 2.98, y, over="reversible")
        Mol(c, (3.6, y), f"C:C 0,0; O:OH C 90; C1 C 180; C2 C 0; P1:{low} C 270", b=b, width=1.2, hi="P1 C-P1")
        lines(c, (4.35, y), name, pos="right", align="left", gap=0)
