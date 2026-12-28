"""F2, Chapter 13, fig:le-chatelier. A system at equilibrium answers a push by shifting to reduce the change."""

from _f2_13 import CODE, balance, hand, one, w
from bhb.figlib import figure, tint

WIDE = 0.86          # the width of a gas cylinder
BEFORE = {"A": [(0.14, 0.2), (0.6, 0.3), (0.3, 0.62), (0.72, 0.86)], "B": [(0.4, 0.13), (0.72, 0.56), (0.13, 0.84), (0.46, 0.9)],
          "C": [(0.42, 0.42)]}
AFTER = {"A": [(0.12, 0.12), (0.74, 0.44)], "B": [(0.74, 0.12), (0.12, 0.44)], "C": [(0.43, 0.13), (0.4, 0.45), (0.43, 0.29)]}


def cylinder(c, x, y, face, gas):
    """A gas under a piston: the foot of the cylinder at (x, y), the face of the piston at the height `face`."""
    c.polygon([(x, y), (x + WIDE, y), (x + WIDE, y + face), (x, y + face)], fill=tint("water", 0.9), color=None)
    for kind, spots in gas.items():
        for a, b in spots:
            one(c, (x + a, y + b), kind, r=0.055)
    c.polygon([(x, y + face), (x + WIDE, y + face), (x + WIDE, y + face + 0.09), (x, y + face + 0.09)],
              fill=tint("ink", 0.6), width=0.8)
    c.segment((x + WIDE / 2, y + face + 0.09), (x + WIDE / 2, y + face + 0.24), width=2.2)
    c.path([(x, y + 1.22), (x, y), (x + WIDE, y), (x + WIDE, y + 1.22)], width=1.3)


@figure("f2-13-le-chatelier", size=(w(0.95), 2.95),
        alt="Two panels for the reaction A plus B gives C. In the left panel, labelled add reactant, a hand drops"
            " extra A and B onto the left pan of a balance beam; an arrow shows the beam tipping so the reaction runs"
            " to the right, making more C. In the right panel, labelled raise the pressure, a piston squeezes the gas"
            " into a smaller space, with nine molecules before and seven after; because the right side has fewer gas"
            " molecules, an arrow shows the reaction running to the right, towards the side with fewer molecules. A"
            " note under both reads the system shifts to reduce the change.")
def le_chatelier(c):
    # left: more A and B on the left pan
    c.text((0, 1.62), "add reactant", pos="above")
    left, right = balance(c, 0, 0.92, 0.76, 0.13)
    x, y = left
    one(c, (x - 0.16, y + 0.12), "A", letter=True)
    one(c, (x + 0.08, y + 0.12), "B", letter=True)
    one(c, (x - 0.2, y + 0.74), "A", letter=True)
    one(c, (x + 0.02, y + 0.68), "B", letter=True)
    c.arrow((x - 0.09, y + 0.55), (x - 0.09, y + 0.27), color="accent", width=1.3)
    hand(c, x - 0.03, y + 0.83)
    one(c, (right[0], right[1] + 0.12), "C")
    c.text((right[0] + 0.22, right[1] + 0.12), "C", pos="right")
    c.text((-0.62, -0.17), "A + B", pos="center")
    c.arrow((-0.32, -0.17), (0.32, -0.17), color="accent", width=2.0)
    c.text((0.4, -0.17), "more C", pos="right")
    # right: the same gas under a piston, before and after
    c.text((2.68, 1.62), "raise the pressure", pos="above")
    cylinder(c, 1.64, 0.1, 1.02, BEFORE)
    cylinder(c, 2.86, 0.1, 0.57, AFTER)
    c.arrow((2.55, 0.5), (2.81, 0.5), width=1.2)
    c.arrow((3.29, 1.33), (3.29, 0.95), color="accent", width=1.8)
    c.text((2.07, 0.06), "9 molecules", pos="below")
    c.text((3.29, 0.06), "7 molecules", pos="below")
    c.text((1.98, -0.25), "A + B", pos="center")
    c.arrow((2.28, -0.25), (2.8, -0.25), color="accent", width=2.0)
    c.text((2.88, -0.25), "more C", pos="right")
    c.text((1.3, -0.47), "the system shifts to reduce the change", pos="below", color="accent")
