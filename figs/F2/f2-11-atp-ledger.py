"""F2, Chapter 11, fig:atp-ledger. The ledger of ATP breakdown, with water and all bonds counted."""

from _f2_11 import CODE, level, w
from _f2_kit import lines
from bhb.figlib import figure, tint


def phosphates(c, x, y, n, r=0.15, pitch=0.42):
    """A chain of n phosphate groups; the first has its middle at (x, y)."""
    if n > 1:
        c.segment((x, y), (x + (n - 1) * pitch, y), width=1.2)
    for i in range(n):
        c.circle((x + i * pitch, y), r, fill=tint("energy", 0.6), width=1.0)
        c.text((x + i * pitch, y), "P")


@figure("f2-11-atp-ledger", size=(w(0.9), 3.1),
        alt="A ledger in two columns with an energy diagram beside it. On the left, the reactants: ATP drawn as a"
            " chain of three linked phosphate circles, plus a water molecule H O H. On the right, the products: ADP"
            " drawn as two linked phosphate circles, plus a free phosphate group with an O H, and the broken-off"
            " hydrogen of water joined on. Between them, a note lists bonds broken, the phosphate to phosphate link"
            " and an O H of water, and bonds made, the O H of water on the phosphate and its H on the ADP. To the"
            " side, an energy diagram shows the reactants high and the products lower by about 30 kilojoules per"
            " mole, marked delta G negative, with a caption that the products are more stable, not that the broken"
            " bond released energy.")
def atp_ledger(c):
    c.text((0.42, 0.24), "ATP", pos="above")
    phosphates(c, 0, 0, 3)
    c.text((1.13, 0), "+")
    c.label((1.5, 0), r"\mathrm{H{-}O{-}H}", pos="center")
    c.text((1.5, 0.24), "water", pos="above")
    c.arrow((1.86, 0), (2.26, 0), width=1.2)
    c.text((2.68, 0.24), "ADP", pos="above")
    phosphates(c, 2.45, 0, 2)
    c.segment((3.02, 0), (3.12, 0), width=1.2)
    c.label((3.1, 0), r"\mathrm{H}", pos="right")
    c.text((3.4, 0), "+")
    c.text((4.0, 0.205), "phosphate", pos="above")
    c.label((3.76, 0), r"\mathrm{HO}", pos="left")
    c.segment((3.75, 0), (3.85, 0), width=1.2)
    phosphates(c, 4.0, 0, 1)
    lines(c, (-0.15, -0.62), r"bonds broken:\\the link of the last phosphate,\\an OH bond of water", pos="right", align="left",
          color="muted")
    lines(c, (-0.15, -1.32), r"bonds made:\\the OH joins the phosphate,\\the H joins the ADP", pos="right", align="left")
    level(c, 2.0, 3.0, -0.65)
    c.text((2.5, -0.65), "ATP + water", pos="above")
    level(c, 3.05, 4.4, -1.45)
    c.text((3.72, -1.45), "ADP + phosphate", pos="below")
    c.arrow((2.85, -0.65), (2.85, -1.43), color="accent", width=1.3)
    level(c, 2.7, 3.05, -1.45, color="muted", dash="dashed", width=0.8)
    lines(c, (2.94, -1.02), r"$\Delta G$ negative,\\about $-30$ kJ/mol", pos="right", align="left", color="accent")
    c.text((2.12, -1.9), "the products are more stable; no broken bond gives the energy", pos="below", color="accent")
