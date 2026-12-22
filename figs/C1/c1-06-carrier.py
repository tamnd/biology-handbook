"""C1, Chapter 6, fig:carrier. One carrier protein (GLUT1) moving glucose into a cell in four steps: open out and bind, close around it, open in and let go, reset. It binds and turns rather than staying open, which is why its rate has a ceiling. The panels are numbered to match mech:carrier. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import MEMBRANE, PROTEIN, SOLUTE, bilayer

CODE = "C1"


def hexagon(c, p, r=0.42):
    t = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6
    c.polygon(np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1),
              fill=tint(SOLUTE, 0.4), color=SOLUTE)


def carrier_body(c, opening):
    """A carrier straddling the oil. opening is "out", "closed" or "in": the mouth faces that way."""
    bilayer(c, -3.2, 3.2, 0, h=2.2)
    c.rounded_rect(-1.3, -1.5, 1.3, 1.5, 0.4, fill=tint(PROTEIN, 0.5), color=PROTEIN)
    if opening == "out":
        c.arc((0, 1.5), 0.75, 200, 340, color="white", width=6)
    elif opening == "in":
        c.arc((0, -1.5), 0.75, 20, 160, color="white", width=6)


PANELS = 4


@figure("c1-06-carrier", size=(5.1, 1.82), panels=4,
        alt="Four panels of one carrier protein in a lipid bilayer, numbered. Panel 1: open to the outside, a glucose hexagon entering and binding. Panel 2: closed around the glucose. Panel 3: open to the inside, glucose leaving into the cell. Panel 4: empty and open to the outside again. A downhill arrow runs across the panels and a curved arrow returns from panel 4 to panel 1.")
def carrier(p1, p2, p3, p4):
    carrier_body(p1, "out")
    hexagon(p1, (0, 2.1))
    p1.arrow((0, 2.6), (0, 1.1), color=SOLUTE, width=1.2)
    p1.caption = "open out, glucose binds"
    carrier_body(p2, "closed")
    hexagon(p2, (0, 0.0))
    p2.caption = "closed around glucose"
    carrier_body(p3, "in")
    hexagon(p3, (0, -2.1))
    p3.arrow((0, -1.1), (0, -2.6), color=SOLUTE, width=1.2)
    p3.caption = "open in, glucose leaves"
    carrier_body(p4, "out")
    p4.caption = "empty, resets"
