"""F3, Chapter 8, fig:f3-08-substitution-general. A nucleophile takes the place of the leaving group on a carbon."""

from _f3_kit import CODE, Mol, attack, go, inch, turned  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-substitution-general", size=(5.29, 1.9),
        alt="A single substitution step drawn left to right. On the left a nucleophile, drawn as Nu with a lone"
            " pair and a minus charge, sits beside a carbon joined to three hydrogens and to a leaving group"
            " written L. One curved arrow runs from the nucleophile lone pair to the carbon, making a new bond. A"
            " second curved arrow runs from the carbon-to-L bond onto the L, breaking that bond. On the right,"
            " after a reaction arrow, the products are drawn: the carbon now joined to the nucleophile, and the"
            " leaving group L minus carrying the pair and a negative charge. A note reads one bond made, one bond"
            " broken: the carbon keeps four bonds.")
def substitution_general(c):
    inch(c)
    attack(c, (0.2, 0), nu="Nu-", lg="L")
    go(c, 2.0, 2.6, 0)
    turned(c, (3.05, 0), nu="Nu", hi="N N-C")
    c.label((4.45, 0), "+", pos="center")
    m = Mol(c, (4.75, 0), "X:L- 0,0")
    m.lone("X", 90, color="ink")
    c.text((2.5, -0.68), "one bond made, one bond broken: the carbon keeps four bonds", pos="center", color="muted")
