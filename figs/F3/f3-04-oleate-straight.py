"""F3, Chapter 4, fig:f3-04-oleate-straight. Palmitate is a straight zigzag; oleate has a cis double bond and a bend."""

from _f3_kit import CODE, fatty, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-oleate-straight", size=(5.29, 2.3),
        alt="Two fatty-acid chains drawn as skeletal zigzags, one above the other. The top chain, palmitate, is a"
            " long straight zigzag with no double bond, labelled saturated, straight. The bottom chain, oleate, is"
            " the same kind of zigzag but with one cis double bond about halfway along, where the chain takes a"
            " clear bend, labelled one cis double bond, kinked. Both end on the left in a carboxylate group drawn"
            " as C O O with a minus sign.")
def oleate_straight(c):
    inch(c)
    m = fatty(c, (0.35, 0.4), 16, b=0.27)
    c.text((2.3, 0.85), "palmitate: saturated, straight", pos="center")
    m = fatty(c, (0.35, -0.9), 18, 9, b=0.27, hi="C9=C10")
    c.text((2.3, -0.08), "oleate: one cis double bond, kinked", pos="center", color="accent")
