"""F3, Chapter 1, fig:f3-01-four-bonds. Methane as balls and sticks, turned so that two bonds come to the reader and two
go back."""

import math

from _f3_01 import METHANE
from _f3_kit import CODE, f, inch, look, model  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-four-bonds", size=(3.15, 2.4),
        alt="A ball-and-stick model of methane. A grey carbon ball in the centre is joined by four sticks to four"
            " white hydrogen balls. Two bonds point up, one to each side, and two point down, one towards the"
            " reader and one away, so the four spread to the corners of a tetrahedron rather than lying flat. The"
            " angle between two bonds, 109.5 degrees, is marked, and the formula CH4 is printed below.")
def four_bonds(c):
    inch(c)
    xyz = look(METHANE, 24, 6)
    q = model(c, (0, 0), xyz, "CHHHH", [(0, 1), (0, 2), (0, 3), (0, 4)], scale=0.95, r={"C": 0.2, "H": 0.135}, stick=5)
    c.text(q[0], "C")
    for p in q[1:]:
        c.text(p, "H")
    a0, a1 = (math.degrees(math.atan2(*p[::-1])) for p in q[1:3])
    c.arc((0, 0), 0.42, a0, a1, color="accent", width=1.1)
    c.text((0, 0.45), "109.5°", pos="above", color="accent")
    c.label((0, -0.95), f("CH4"), pos="below")
