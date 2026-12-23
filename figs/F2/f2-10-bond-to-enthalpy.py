"""F2, Chapter 10, fig:bond-to-enthalpy. Burning methane as a climb (break) and a longer fall (make)."""

from _f2_10 import CODE, level, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-10-bond-to-enthalpy", size=(w(0.9), 3.0), aspect="auto",
        alt="An energy diagram with three levels for burning methane. The lowest left level is the reactants, methane"
            " and oxygen. An upward arrow climbs to a high middle level, the free atoms, labelled break all bonds,"
            " costs 2648 kilojoules per mole. A longer downward arrow falls from the high level to a low right level,"
            " the products carbon dioxide and water, labelled make all bonds, gives back 3450 kilojoules per mole."
            " The products end lower than the reactants by 802 kilojoules per mole, marked as the enthalpy change"
            " delta H.")
def bond_to_enthalpy(c):
    c.arrow((0.6, 0.2), (0.6, 3.5), color="ink", width=0.8)
    c.text((0.5, 3.5), "energy", pos="left", size="footnotesize", color="ink")
    yR, yA, yP = 1.3, 3.1, 0.5
    level(c, 1.0, 2.2, yR, color="ink", width=1.0)
    level(c, 3.1, 4.3, yA, color="ink", width=1.0)
    level(c, 5.2, 6.4, yP, color="ink", width=1.0)
    c.text((1.6, yR + 0.22), "methane + oxygen", pos="center", size="footnotesize", color="ink")
    c.text((3.7, yA + 0.22), "free atoms", pos="center", size="footnotesize", color="ink")
    c.text((5.8, yP - 0.24), "carbon dioxide + water", pos="center", size="footnotesize", color="ink")
    # climb: break all bonds
    c.arrow((2.3, yR), (3.0, yA), color="muted", width=1.0)
    c.text((2.15, 2.4), "break all bonds", pos="left", size="footnotesize", color="mutedtext")
    c.text((2.15, 2.15), "costs 2648 kJ/mol", pos="left", size="footnotesize", color="mutedtext")
    # fall: make all bonds
    c.arrow((4.4, yA), (5.1, yP), color="accent", width=1.0)
    c.text((4.5, 2.1), "make all bonds", pos="right", size="footnotesize", color="accent")
    c.text((4.5, 1.85), "gives back 3450 kJ/mol", pos="right", size="footnotesize", color="accent")
    # net drop
    c.path([(2.2, yR), (6.4, yR)], color="muted", width=0.5, dash="dashed")
    c.arrow((6.5, yR), (6.5, yP), color="ink", width=0.9)
    c.label((6.65, 0.9), r"\Delta H", pos="right", size="footnotesize", color="ink")
    c.text((6.65, 0.55), "-802 kJ/mol", pos="right", size="footnotesize", color="ink")
