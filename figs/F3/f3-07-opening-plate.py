"""F3, Chapter 7, fig:f3-07-opening-plate. Methylamine takes a proton: one curved arrow, one pair of electrons."""

from _f3_07 import amine, ammonium
from _f3_kit import CODE, go, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-opening-plate", size=(5.29, 2.1),
        alt="On the left, a molecule of methylamine is drawn with a nitrogen that carries a lone pair of two"
            " dots, joined to a methyl group and to two hydrogens. A proton, written H plus, sits to its right. A"
            " single curved arrow runs from the lone pair on the nitrogen to the proton. On the right, after a"
            " reaction arrow, the product is drawn: a methylammonium ion, with the nitrogen now joined to the new"
            " hydrogen and carrying a positive charge. A caption reads one arrow, one pair of electrons: this is"
            " the move the rest of the volume is built from.")
def opening_plate(c):
    inch(c)
    amine(c, (0.8, 0.1), b=0.48)
    go(c, 2.15, 2.95, 0.1)
    ammonium(c, (3.95, 0.1), b=0.48)
    c.text((0.85, -0.6), "methylamine", pos="center")
    c.text((3.95, -0.6), "methylammonium", pos="center")
    c.text((2.4, -0.95), "one arrow, one pair of electrons", pos="center", color="accent")
