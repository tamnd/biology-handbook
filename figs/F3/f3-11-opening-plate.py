"""F3, Chapter 11, fig:f3-11-opening-plate. Aspirin gives one acetyl group to a serine in the pocket of an enzyme."""

from _f3_11 import aspirin, enzyme, salicylate
from _f3_kit import CODE, Mol, go, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-11-opening-plate",
    size=(5.29, 2.6),
    alt="Aspirin at work, drawn left to right. On the left, a molecule of aspirin is shown as a six-membered"
    " ring carrying two groups: a carboxylic acid and, above it, an acetyl ester, a short group written"
    " CH3-C with a double-bonded oxygen joined through an oxygen to the ring. A curved reaction arrow"
    " points right to an enzyme, drawn as a rounded shape with a serine side chain reaching into a pocket"
    " and ending in an O H group. A second drawing shows the result: the acetyl group now sits on the"
    " serine oxygen, the ring has left as salicylate carrying a free O H, and the pocket is blocked. A"
    " caption reads aspirin hands one acetyl group to a serine of the enzyme, and the enzyme stops.")
def opening_plate(c):
    inch(c)
    aspirin(c, (0.62, -0.2), b=0.26)
    c.text((0.65, -0.7), "aspirin", pos="center")
    enzyme(c, 1.68, -0.8, 2.45, 1.05, 1.95, 0.02, 0.8)
    Mol(c, (2.1, 0.33), "C1 0,0; O:HO C1 180", b=0.3, width=1.2)
    c.text((2.18, 0.12), "Ser", pos="center")
    c.text((2.07, -0.4), "enzyme", pos="center", color="protein")
    c.spline([(1.2, 0.68), (1.42, 0.84), (1.63, 0.74), (1.76, 0.45)], color="accent", width=1.3, arrow="->")
    go(c, 2.52, 2.76, 0.1)
    enzyme(c, 3.27, -0.8, 4.04, 1.05, 3.54, 0.02, 0.8)
    Mol(
        c,
        (3.69, 0.33),
        "C1 0,0; O:O C1 180; C:C O 150; O1:O C 90 =; M:H3C C 210",
        b=0.27,
        width=1.2,
        hi="C O1 M C=O1 C-M O-C",
    )
    c.text((3.77, 0.12), "Ser", pos="center")
    c.text((3.66, -0.4), "blocked", pos="center", color="accent")
    salicylate(c, (4.85, 0.0), b=0.23)
    c.text((4.8, -0.7), "salicylate", pos="center")
    c.text(
        (2.6, -1.08), "aspirin hands one acetyl group to a serine, and the enzyme stops", pos="center", color="muted"
    )
