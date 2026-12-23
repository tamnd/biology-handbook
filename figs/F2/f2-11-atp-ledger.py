"""F2, Chapter 11, fig:atp-ledger. The ledger of ATP breakdown, with water and all bonds counted."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure


def phosphate(c, x, y, fill="light"):
    c.circle((x, y), 0.2, color="ink", width=0.9, fill=fill)
    c.text((x, y), "P", pos="center", size="footnotesize", color="ink")


@figure("f2-11-atp-ledger", size=(w(0.9), 3.3), aspect="auto",
        alt="A ledger in two columns with an energy diagram beside it. On the left, the reactants: ATP drawn as a"
            " chain of three linked phosphate circles, plus a water molecule H O H. On the right, the products: ADP"
            " drawn as two linked phosphate circles, plus a free phosphate group with an O H, and the broken-off"
            " hydrogen of water joined on. Between them, a note lists bonds broken, the phosphate to phosphate link"
            " and an O H of water, and bonds made, a new O H on the phosphate and a new O H on the ADP. To the side,"
            " an energy diagram shows the reactants high and the products lower by about 30 kilojoules per mole,"
            " marked delta G negative, with a caption that the products are more stable.")
def atp_ledger(c):
    # reactants: ATP chain of three phosphates + water
    yr = 2.6
    for i in range(3):
        phosphate(c, 0.8 + i * 0.5, yr)
        if i > 0:
            c.segment((0.8 + (i - 1) * 0.5 + 0.2, yr), (0.8 + i * 0.5 - 0.2, yr), color="ink", width=0.9)
    c.text((1.3, yr + 0.4), "ATP", pos="center", size="footnotesize", color="ink")
    c.text((1.3, yr - 0.45), "+  H2O  (water)", pos="center", size="footnotesize", color="mutedtext")
    c.arrow((2.6, yr), (3.2, yr), color="ink", width=0.9)
    # products: ADP (two phosphates) + free phosphate
    for i in range(2):
        phosphate(c, 3.6 + i * 0.5, yr)
        if i > 0:
            c.segment((3.6 + (i - 1) * 0.5 + 0.2, yr), (3.6 + i * 0.5 - 0.2, yr), color="ink", width=0.9)
    c.text((3.85, yr + 0.4), "ADP", pos="center", size="footnotesize", color="ink")
    phosphate(c, 5.0, yr, fill="white")
    c.text((5.3, yr), "OH", pos="right", size="footnotesize", color="ink")
    c.text((5.1, yr - 0.45), "free phosphate", pos="center", size="footnotesize", color="mutedtext")
    # the ledger note
    c.text((2.0, 1.55), "bonds broken: P to P link, and O-H of water", pos="center",
           size="footnotesize", color="ink")
    c.text((2.0, 1.25), "bonds made: new O-H on phosphate and on ADP", pos="center",
           size="footnotesize", color="ink")
    # energy diagram below
    c.path([(0.7, 0.85), (1.7, 0.85)], color="ink", width=1.0)
    c.text((1.2, 1.0), "ATP + water", pos="center", size="footnotesize", color="ink")
    c.path([(2.3, 0.35), (3.3, 0.35)], color="ink", width=1.0)
    c.text((2.8, 0.18), "ADP + phosphate", pos="center", size="footnotesize", color="ink")
    c.arrow((2.0, 0.85), (2.0, 0.35), color="accent", width=1.0)
    c.label((2.2, 0.6), r"\Delta G < 0", pos="right", size="footnotesize", color="accent")
    c.text((4.6, 0.6), "products more stable,", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.6, 0.32), "not a bond set free", pos="center", size="footnotesize", color="mutedtext")
