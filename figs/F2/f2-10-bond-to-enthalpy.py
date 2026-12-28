"""F2, Chapter 10, fig:bond-to-enthalpy. Burning methane as a climb (break) and a longer fall (make)."""

from _f2_10 import CODE, level, w
from _f2_kit import lines
from bhb.figlib import figure

KJ = 1.8 / 2648                      # inches for one kilojoule per mole
START, ATOMS, END = 0.0, 2648 * KJ, -802 * KJ


@figure("f2-10-bond-to-enthalpy", size=(w(0.9), 3.1),
        alt="An energy diagram with three levels for burning methane. The level on the left is the reactants, methane"
            " and oxygen. An upward arrow climbs to a high middle level, the free atoms, labelled break all bonds,"
            " costs 2648 kilojoules per mole. A longer downward arrow falls from the high level to a low right level,"
            " the products carbon dioxide and water, labelled make all bonds, gives back 3450 kilojoules per mole."
            " The products end lower than the reactants by 802 kilojoules per mole, marked as the enthalpy change"
            " delta H.")
def bond_to_enthalpy(c):
    c.arrow((-0.1, END - 0.15), (-0.1, ATOMS + 0.25), width=0.9)
    c.text((-0.1, ATOMS + 0.28), "energy", pos="above")
    level(c, 0.05, 1.7, START)
    c.text((0.85, START), "methane + oxygen", pos="below")
    level(c, 1.35, 2.85, ATOMS)
    c.text((2.1, ATOMS), "free atoms", pos="above")
    level(c, 2.45, 4.0, END)
    c.text((3.2, END), "carbon dioxide + water", pos="below")
    c.arrow((1.5, START), (1.5, ATOMS - 0.02), color="muted", width=1.2)
    lines(c, (1.42, ATOMS * 0.5), r"break all bonds:\\costs\\2648 kJ/mol", pos="left", align="right", color="muted")
    c.arrow((2.7, ATOMS), (2.7, END + 0.02), color="accent", width=1.2)
    lines(c, (2.79, ATOMS * 0.5), r"make all bonds:\\gives back\\3450 kJ/mol", pos="right", align="left", color="accent")
    c.helper((1.7, START), (3.75, START))
    c.arrow((3.6, START), (3.6, END + 0.02), width=1.2)
    c.text((3.67, (START + END) / 2), r"$\Delta H = -802$ kJ/mol", pos="right")
