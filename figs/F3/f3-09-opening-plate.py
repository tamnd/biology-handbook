"""F3, Chapter 9, fig:f3-09-opening-plate. One double bond: elimination makes it and addition uses it."""

from _f3_kit import CODE, Mol, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-opening-plate",
    size=(5.29, 2.3),
    alt="A single double bond at the centre of the plate, read two ways. On the left an alcohol is drawn: a"
    " short carbon chain with an O H group on one carbon and a hydrogen on the next. A curved reaction"
    " arrow points right and is labelled elimination, loses water; above it a small water molecule leaves."
    " In the middle the product is drawn, the same chain now with a carbon-to-carbon double bond and no O"
    " H. A second curved reaction arrow points back to the left and is labelled addition, takes on water."
    " A caption reads one double bond: elimination makes it, addition uses it, and water is what leaves"
    " and returns.")
def opening_plate(c):
    inch(c)
    b = 0.45
    Mol(
        c,
        (0.55, 0),
        "C1:C 0,0; C2:C C1 0 - 1.2; O:OH C1 90; H1:H C1 180; H2:H C1 -90; H3:H C2 90; H4:H C2 0; H5:H C2 -90",
        b=b,
        width=1.2,
        hi="O C1-O H3 C2-H3",
    )
    Mol(
        c,
        (3.95, 0),
        "C1:C 0,0; C2:C C1 0 = 1.2; H1:H C1 120; H2:H C1 -120; H4:H C2 60; H5:H C2 -60",
        b=b,
        width=1.2,
        hi="C1=C2",
    )
    c.text((0.8, -0.7), "an alcohol", pos="center")
    c.text((4.2, -0.7), "an alkene", pos="center")
    c.spline([(1.8, 0.17), (2.55, 0.35), (3.3, 0.17)], width=1.2, arrow="->")
    c.spline([(3.3, -0.17), (2.55, -0.35), (1.8, -0.17)], width=1.2, arrow="->")
    c.spline([(2.62, 0.36), (2.95, 0.48), (3.05, 0.7)], width=1.0, arrow="->", color="accent")
    c.label((3.07, 0.82), f("H2O"), pos="center", color="accent")
    c.spline([(3.05, -0.7), (2.95, -0.48), (2.62, -0.36)], width=1.0, color="accent")
    c.label((3.07, -0.82), f("H2O"), pos="center", color="accent")
    lines(c, (2.3, 0.45), "elimination,|loses water", pos="above", gap=0)
    lines(c, (2.3, -0.45), "addition,|takes on water", pos="below", gap=0)
    lines(
        c,
        (2.55, -1.05),
        "one double bond: elimination makes it, addition uses it;|water is what leaves and returns",
        pos="below",
        gap=0,
        color="muted",
    )
