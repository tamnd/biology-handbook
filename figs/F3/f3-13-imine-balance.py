"""F3, Chapter 13, fig:f3-13-imine-balance. The imine beside the carbonyl group, and the balance between them."""

from _f3_kit import CODE, Mol, both, f, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-imine-balance", size=(4.75, 3.1),
        alt="At the top, two groups side by side for comparison: a carbonyl group, a carbon double-bonded to an"
            " oxygen with two lone pairs, and an imine, a carbon double-bonded to a nitrogen that carries one lone"
            " pair and an R group. A note reads an imine is a carbonyl with a nitrogen in place of the oxygen."
            " Below, a reaction drawn with a double reaction arrow for a balance: on the left a carbonyl group"
            " plus an amine R-N H 2, on the right an imine C double bond N-R plus water. The forward direction is"
            " labelled lose water, the reverse labelled add water, hydrolysis. A caption reads the imine forms"
            " with the loss of water and breaks with its return.")
def imine_balance(c):
    inch(c)
    b = 0.42
    m = Mol(c, (1.0, 0.75), "C:C 0,0; O:O C 90 =; C1 C 210; C2 C 330", b=b, width=1.2)
    m.lone("O", 45, 135, color="accent")
    m = Mol(c, (3.3, 0.75), "C:C 0,0; N:N C 90 =; C1 C 210; C2 C 330; R1:R N 30", b=b, width=1.2, hi="N C=N")
    m.lone("N", 135, color="accent")
    c.text((1.0, 0.32), "carbonyl", pos="center")
    c.text((3.3, 0.32), "imine", pos="center", color="accent")
    c.text((2.3, 0.04), "an imine is a carbonyl with a nitrogen in place of the oxygen", pos="center", color="muted")
    c.segment((0.1, -0.16), (4.6, -0.16), color="muted", width=0.7)
    y = -0.88
    b = 0.38
    Mol(c, (0.45, y), "C:C 0,0; O:O C 90 =; C1 C 210; C2 C 330", b=b, width=1.2)
    c.label((0.98, y), "+", pos="center")
    Mol(c, (1.25, y), "R1:R 0,0; N:NH2 R1 0", b=0.33, width=1.2, hi="N")
    both(c, 2.05, 2.75, y, over="lose water", under="add water,|hydrolysis")
    Mol(c, (3.3, y), "C:C 0,0; N:N C 90 =; C1 C 210; C2 C 330; R1:R N 30", b=b, width=1.2, hi="N C=N")
    c.label((3.95, y), r"+\;" + f("H2O"), pos="center", color="dna")
    c.text((2.3, -1.65), "the imine forms with the loss of water and breaks with its return", pos="center", color="muted")
