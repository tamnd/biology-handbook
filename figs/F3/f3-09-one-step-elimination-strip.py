"""F3, Chapter 9, fig:f3-09-one-step-elimination-strip. The three arrows of the one-step elimination move together."""

from _f3_09 import alkene, gone, leave
from _f3_kit import CODE, card, go, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-one-step-elimination-strip", size=(5.29, 2.4),
        alt="A single panel read left to right. On the left, a base drawn as B with a lone pair sits above a"
            " hydrogen on the first of two neighbouring carbons; the second carbon carries a leaving group written"
            " X. Three curved arrows are drawn together: one from the base lone pair to the hydrogen, one from the"
            " carbon-to-hydrogen bond into the gap between the two carbons, and one from the"
            " carbon-to-leaving-group bond onto the X. After a reaction arrow, the product on the right: the two"
            " carbons joined by a double bond, a new bond from the base to the hydrogen, and the leaving group"
            " gone with its pair. A caption reads the three arrows move in one pass; nothing rests in the middle.")
def one_step_elimination_strip(c):
    inch(c)
    card(c, 0, -0.75, 5.2, 1.15)
    leave(c, (1.0, 0), b=0.42)
    go(c, 2.25, 2.85, 0)
    alkene(c, (3.4, 0), b=0.42)
    gone(c, 4.6, 0)
    c.text((2.6, -0.95), "the three arrows move in one pass; nothing rests in the middle", pos="center", color="accent")
