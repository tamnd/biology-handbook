"""M2, Chapter 3, fig:m2-03-nad-ring. The ring of NAD, empty and full, and the lactate that gives the hydride."""

import numpy as np
from _m2_03 import RED, SUGAR, Mol, inch, nicotinamide
from bhb.figlib import BACK, figure, tint

LEFT, RIGHT = (0.62, 0.95), (3.95, 0.95)


@figure("m2-03-nad-ring", size=(5.29, 2.75),
        alt="Two rings of six atoms with a nitrogen at the bottom, joined by a pair of arrows. Left, the empty form: the"
            " ring has three double bonds, a plus sign on the nitrogen, and one hydrogen on carbon 4 at the top. Right,"
            " the full form: carbon 4, marked, has two hydrogens, one of them red; the ring has two double bonds and the"
            " plus sign is gone. The red hydrogen comes from a lactate molecule on the arrow.")
def draw(c):
    inch(c)
    for at, full in ((LEFT, False), (RIGHT, True)):
        m = nicotinamide(c, at, full=full, b=0.29)
        c.circle(m["C4"], 0.085, fill=tint("energy", 0.55), color=None, layer=BACK)
        c.text(m["C4"] + np.array([0.0, -0.10]), "4", pos="below", gap=0)
        c.text((at[0], 0.12), "empty" if not full else "full", pos="below", gap=0)
        c.label((at[0], -0.10), r"\mathrm{NADH}" if full else r"\mathrm{NAD^{+}}", pos="below", gap=0)
    a, b = 1.72, 3.18
    c.path([(a, 0.98), (b, 0.98)], color="ink", width=1.2, arrow="->")
    c.path([(b, 0.90), (a, 0.90)], color="ink", width=1.2, arrow="->")
    Mol(c, (1.76, 1.98), "C2 0,0; C3:H3C C2 180; C1:COO- C2 0; O2:HO C2 90; H2:H C2 270", b=0.27, base=SUGAR, width=1.1,
        hi="H2 C2-H2", tone=RED)
    Mol(c, (3.02, 1.98), "C2 0,0; C3:H3C C2 180; C1:COO- C2 0; O2:O C2 90 =", b=0.27, base=SUGAR, width=1.1)
    c.spline([(1.78, 1.55), (1.92, 1.20), (2.36, 1.06), (2.84, 1.20), (3.00, 1.74)], color="muted", width=1.1, arrow="->")
    c.text((1.80, 2.42), "lactate", pos="above", color=SUGAR)
    c.text((3.04, 2.42), "pyruvate", pos="above", color=SUGAR)
    c.label((3.22, 1.36), r"+\,\mathrm{H^{+}}", pos="center")
