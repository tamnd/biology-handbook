"""F2, Chapter 6, fig:ion-shell. The shell of water around each kind of ion: oxygen ends inward around a positive
sodium ion (left), hydrogen ends inward around a negative chloride ion (right)."""

import math

from _f2_06 import CODE, WATER, ion_ball, water_molecule, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-06-ion-shell", size=(w(0.85), 2.6), aspect="auto",
        alt="Two ions side by side, each ringed by water molecules. On the left, a small positive sodium ion with"
            " about six water molecules around it, each turned so its negative oxygen end points in toward the ion and"
            " its hydrogen atoms point out. On the right, a larger negative chloride ion with water molecules around"
            " it, each turned so its positive hydrogen atoms point in toward the ion and its oxygen points out. Labels"
            " mark oxygen in toward the positive ion and hydrogen in toward the negative ion.")
def ion_shell(c):
    R = 0.72
    # LEFT: sodium, a small positive ion, oxygen ends turned inward
    left = (2.1, 1.4)
    ion_ball(c, left, 0.17, "+", color="accent")
    for k in range(6):
        ang = 60 * k + 15
        p = (left[0] + R * math.cos(math.radians(ang)), left[1] + R * math.sin(math.radians(ang)))
        # oxygen points toward the ion
        water_molecule(c, p, r=0.11, angle=ang + 180, color=WATER, charges=(k == 0))
    c.text((left[0], left[1] - R - 0.45), "oxygen ends in, toward the + ion",
           pos="below", size="footnotesize", color="mutedtext")
    c.label((left[0], left[1] + R + 0.45), r"\mathrm{Na}^{+}", pos="above", size="footnotesize")

    # RIGHT: chloride, a larger negative ion, hydrogen ends turned inward
    right = (6.6, 1.4)
    ion_ball(c, right, 0.25, "-", color="protein")
    for k in range(6):
        ang = 60 * k + 15
        p = (right[0] + R * math.cos(math.radians(ang)), right[1] + R * math.sin(math.radians(ang)))
        # oxygen points away, so the hydrogen atoms turn inward
        water_molecule(c, p, r=0.11, angle=ang, color=WATER, charges=(k == 0))
    c.text((right[0], right[1] - R - 0.45), "hydrogen ends in, toward the - ion",
           pos="below", size="footnotesize", color="mutedtext")
    c.label((right[0], right[1] + R + 0.45), r"\mathrm{Cl}^{-}", pos="above", size="footnotesize")
