"""F2, Chapter 14, fig:proton-transfer. A proton changes hands: water as base, then as acid."""

from _f2_14 import CODE, hop, molecule, proton, w
from bhb.figlib import figure


def row(c, y, giver_left, left, right, one, two, words):
    """One reaction in a row. `left` and the other three are (heavy atom, angles of its hydrogen atoms, the angle of the
    proton that moves); `words` are the formulas and the two roles."""
    spots = []
    for x, (heart, angles, moved) in zip((0, 1.0, 2.65, 3.75), (left, right, one, two)):
        spots.append(molecule(c, x, y, heart, angles, moved))
    if giver_left:
        p, q = spots[0][0], (1.0 - 0.12, y + 0.12)
    else:
        p, q = spots[1][180], (0.12, y + 0.12)
    hop(c, (p[0], p[1] + 0.1), q, high=0.2)
    proton(c, 0.5, y + 0.45)
    for x in (0.52, 3.2):
        c.text((x, y), "+")
    c.arrow((1.45, y), (2.15, y), width=1.2)
    for x, word in zip((0, 1.0, 2.65, 3.75), words):
        c.label((x, y - 0.3), word, pos="below")
    for x, role in ((0, "acid" if giver_left else "base"), (1.0, "base" if giver_left else "acid")):
        c.text((x, y - 0.48), role, pos="below", color="accent" if role == "acid" else "ink")


@figure("f2-14-proton-transfer", size=(w(0.9), 2.7),
        alt="Two rows, each showing a proton change hands. In the top row, a hydrogen chloride molecule, drawn as H"
            " joined to Cl, meets a water molecule. A small circle marked H plus, the proton, leaves the chlorine and"
            " joins the water. The products are a chloride ion, Cl minus, and a hydronium ion, H3O plus. A curved"
            " arrow follows the proton. In the bottom row, an ammonia molecule takes a proton from a water molecule:"
            " the products are an ammonium ion, NH4 plus, and a hydroxide ion, OH minus. In the top row water takes"
            " the proton and acts as the base; in the bottom row water gives a proton and acts as the acid.")
def proton_transfer(c):
    row(c, 1.35, True, ("Cl", (0,), 0), ("O", (52, -52), None), ("Cl", (), None), ("O", (180, 60, -60), 180),
        (r"\mathrm{HCl}", r"\mathrm{H_2O}", r"\mathrm{Cl^-}", r"\mathrm{H_3O^+}"))
    row(c, 0, False, ("N", (110, 180, 250), None), ("O", (180, 75), 180), ("N", (90, 180, 270, 0), 0), ("O", (75,), None),
        (r"\mathrm{NH_3}", r"\mathrm{H_2O}", r"\mathrm{NH_4^+}", r"\mathrm{OH^-}"))
