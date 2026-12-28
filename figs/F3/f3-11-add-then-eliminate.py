"""F3, Chapter 11, fig:f3-11-add-then-eliminate. The nucleophile adds to the carbonyl carbon, rests in the tetrahedral
intermediate, and the group leaves."""

from _f3_11 import acyl, comes, halfstep
from _f3_kit import CODE, Mol, card, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-add-then-eliminate", size=(5.29, 2.6),
        alt="A reaction drawn left to right in three frames. Frame one, a carboxylic acid derivative: a carbonyl"
            " carbon with a chain R, a double bond up to oxygen, and a leaving group written L to the right. A"
            " nucleophile Nu with a lone pair sits below, and two curved arrows are drawn, one from the"
            " nucleophile up to the carbonyl carbon and one from the carbon-to-oxygen double bond up onto the"
            " oxygen. Frame two, the tetrahedral intermediate: the carbon now has four single bonds, to R, to the"
            " nucleophile Nu, to the leaving group L, and up to an oxygen that carries a single bond and a minus"
            " charge; the carbon is drawn tetrahedral and labelled tetrahedral intermediate. Two more curved"
            " arrows are drawn, one from the oxygen minus back down to remake the double bond and one from the"
            " carbon-to-L bond onto L. Frame three, the product: a new carbonyl, R-C double bond O joined to the"
            " nucleophile, with the leaving group L gone with its pair. A note reads add to the carbonyl, rest at"
            " the tetrahedral intermediate, then eliminate the leaving group.")
def add_then_eliminate(c):
    inch(c)
    b = 0.42
    for x0, x1 in ((0, 1.55), (1.87, 3.45), (3.77, 5.2)):
        card(c, x0, -0.95, x1, 0.95)
    for x in (1.71, 3.61):
        c.arrow((x - 0.13, 0), (x + 0.13, 0), width=1.1)
    comes(c, (0.75, 0.12), b)
    halfstep(c, (2.65, 0.05), b, arrows=True)
    lines(c, (2.66, -0.7), "tetrahedral|intermediate", pos="center", color="accent")
    acyl(c, (4.4, 0.12), "Nu", b, shade=False, hi="X C-X")
    m = Mol(c, (4.4, -0.62), "L:L- 0,0")
    m.lone("L", 180)
    c.text((4.5, -0.62), "leaves", pos="right")
    c.text((2.6, -1.13), "add to the carbonyl, rest at the intermediate, then eliminate the leaving group", pos="center", color="muted")
