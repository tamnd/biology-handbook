"""F3, Chapter 9, fig:f3-09-elimination. An elimination in three arrows: base to hydrogen, bond to gap, bond to leaving
group."""

from _f3_09 import alkene, gone, leave
from _f3_kit import CODE, go, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-elimination", size=(5.29, 2.4),
        alt="A single elimination step drawn left to right. On the left, a base drawn as B with a lone pair sits"
            " above a hydrogen on the first of two neighbouring carbons; the second carbon carries a leaving group"
            " written X. Three curved arrows are drawn: one from the base lone pair to the hydrogen, one from the"
            " carbon-to-hydrogen bond into the gap between the two carbons to make the double bond, and one from"
            " the carbon-to-leaving-group bond onto the X. On the right, after a reaction arrow, the product: the"
            " two carbons now joined by a double bond, a new bond from the base to the hydrogen, and the leaving"
            " group X minus gone with its pair. A note reads a hydrogen and a leaving group leave; a double bond"
            " is left behind.")
def elimination(c):
    inch(c)
    leave(c, (1.0, 0), b=0.45)
    go(c, 2.3, 2.9, 0)
    alkene(c, (3.45, 0), b=0.45)
    gone(c, 4.65, 0)
    c.text((2.6, -0.85), "a hydrogen and a leaving group leave; a double bond is left behind", pos="center", color="accent")
