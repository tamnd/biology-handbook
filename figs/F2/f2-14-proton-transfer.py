"""F2, Chapter 14, fig:proton-transfer. A proton changes hands: water as base, then as acid."""

from _f2_14 import CODE, proton, w  # noqa: F401
from bhb.figlib import figure


def mol(c, x, y, name, color="ink"):
    c.circle((x, y), 0.3, color=color, width=0.9, fill="light")
    c.label((x, y), name, pos="center", size="footnotesize", color=color)


@figure("f2-14-proton-transfer", size=(w(0.9), 2.9), aspect="auto",
        alt="Two rows, each showing a proton change hands. In the top row, a hydrogen chloride molecule, drawn as H"
            " joined to Cl, meets a water molecule. A small circle marked H plus, the proton, leaves the chlorine and"
            " joins the water. The products are a chloride ion, Cl minus, and a hydronium ion, H3O plus. A curved"
            " arrow follows the proton. In the bottom row, an ammonia molecule takes a proton from a water molecule:"
            " the products are an ammonium ion, NH4 plus, and a hydroxide ion, OH minus. In the top row water takes"
            " the proton and acts as the base; in the bottom row water gives a proton and acts as the acid.")
def proton_transfer(c):
    # top row: HCl + H2O -> H3O+ + Cl-
    y = 2.3
    mol(c, 0.9, y, r"\mathrm{HCl}")
    mol(c, 2.3, y, r"\mathrm{H_2O}")
    c.text((0.9, y - 0.5), "acid", pos="center", size="footnotesize", color="accent")
    c.text((2.3, y - 0.5), "base", pos="center", size="footnotesize", color="muted")
    proton(c, 1.6, y + 0.45)
    c.arrow((1.1, y + 0.4), (2.1, y + 0.4), color="accent", width=0.8)
    c.arrow((3.0, y), (3.9, y), color="ink", width=1.0)
    mol(c, 4.5, y, r"\mathrm{H_3O^+}")
    mol(c, 5.9, y, r"\mathrm{Cl^-}")
    # bottom row: NH3 + H2O -> NH4+ + OH-
    y2 = 0.7
    mol(c, 0.9, y2, r"\mathrm{NH_3}")
    mol(c, 2.3, y2, r"\mathrm{H_2O}")
    c.text((0.9, y2 - 0.5), "base", pos="center", size="footnotesize", color="muted")
    c.text((2.3, y2 - 0.5), "acid", pos="center", size="footnotesize", color="accent")
    proton(c, 1.6, y2 + 0.45)
    c.arrow((2.1, y2 + 0.4), (1.1, y2 + 0.4), color="accent", width=0.8)
    c.arrow((3.0, y2), (3.9, y2), color="ink", width=1.0)
    mol(c, 4.5, y2, r"\mathrm{NH_4^+}")
    mol(c, 5.9, y2, r"\mathrm{OH^-}")
