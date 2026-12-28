"""F3, Chapter 9, fig:f3-09-fumarate-malate. Water adds across the double bond of fumarate and gives malate."""

from _f3_kit import CODE, Mol, dots, f, go, inch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-fumarate-malate",
    size=(5.29, 2.6),
    alt="The fumarase reaction drawn left to right. On the left, fumarate: a carbon-to-carbon double bond"
    " with a carboxylate group, written COO minus, on each end carbon. A water molecule with a lone pair"
    " sits below the double bond, and two curved arrows show the oxygen of the water adding to one carbon"
    " and the pair of the double bond taking a hydrogen, written H plus, for the other carbon. After a"
    " reaction arrow labelled fumarase, on the right malate is drawn: the two carbons now joined by a"
    " single bond, one carrying a new O H group, each end still carrying a carboxylate. A note reads water"
    " adds across the double bond; fumarate becomes malate.")
def fumarate_malate(c):
    inch(c)
    b = 0.42
    y = 0.25
    m = Mol(
        c,
        (0.35, y),
        "R:-OOC 0,0; C1:C R -30 - 1.2; C2:C C1 30 = 1.15; S:COO- C2 -30 - 1.2; H1:H C1 -150; H2:H C2 90",
        b=b,
        width=1.2,
    )
    q = m["C1"] + (0.1, -0.72)
    c.label(q, f("H2O"), pos="center", color="dna")
    dots(c, q + (0.03, 0.14), 90, "dna")
    push(c, q + (0.04, 0.2), m["C1"] + (0.02, -0.11), bend=-0.06)
    h = m["C2"] + (-0.52, 0.42)
    c.label(h, f("H+"), pos="center", color="accent")
    push(c, m.mid("C1", "C2", 0.5) + (-0.03, 0.06), h + (0.0, -0.1), bend=0.05)
    go(c, 2.15, 2.95, y, over="fumarase")
    Mol(
        c,
        (3.35, y),
        "R:-OOC 0,0; C1:C R -30 - 1.2; C2:C C1 30 - 1.15; S:COO- C2 -30 - 1.2; H1:H C1 -150 >; O:OH C1 -90 /; H2:H C2 120; H3:H C2 60",
        b=b,
        width=1.2,
        hi="O C1/O H3 C2-H3",
    )
    c.text((1.55, -0.45), "fumarate", pos="center")
    c.text((4.55, -0.45), "malate", pos="center")
    c.text((2.5, -0.85), "water adds across the double bond; fumarate becomes malate", pos="center", color="muted")
