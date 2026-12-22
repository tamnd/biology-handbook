"""C1, Chapter 14, fig:independent-assortment. Two layouts of the same two pairs send different mixes to the poles.

Our own schematic drawing, not to scale. Each pair settles its orientation on its own, so different layouts send
different mixes to the gametes. The real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn.
"""

from _c1_14 import CODE, FATHER, MOTHER, cell, dyad, rod, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two pairs of chromosomes at the middle of a cell, a long pair and a short pair, mother's copies in one shade"
       " and father's in another. Two layouts are drawn. In the first, both mother's chromosomes face the top. In the"
       " second, mother's long and father's short face the top. Arrows show that each layout sends a different mix to"
       " each end.")

PLATE = 6.0
LONG, SHORT = 1.9, 1.1


def bivalent(c, cx, top_color, bot_color, length):
    dyad(c, cx, PLATE + length / 2 + 0.4, length, top_color)
    dyad(c, cx, PLATE - length / 2 - 0.4, length, bot_color)


def mini(c, cx, cy, long_color, short_color):
    """A small gamete: one long and one short single chromosome in the two chosen shades."""
    rod(c, cx - 0.4, cy, 1.1, long_color)
    rod(c, cx + 0.4, cy, 0.7, short_color)


def layout(c, cx, title, short_top, short_bot):
    cell(c, cx, PLATE, 2.4, 2.7)
    c.segment((cx - 2.2, PLATE), (cx + 2.2, PLATE), color="muted", width=0.8, dash="dashed")
    bivalent(c, cx - 1.1, MOTHER, FATHER, LONG)     # long pair: mother always on top here
    bivalent(c, cx + 1.1, short_top, short_bot, SHORT)
    c.text((cx, 11.4), title, pos="above")
    c.arrow((cx, 9.0), (cx, 9.9))
    mini(c, cx, 10.6, MOTHER, short_top)
    c.arrow((cx, 3.0), (cx, 2.1))
    mini(c, cx, 1.4, FATHER, short_bot)


@figure("c1-14-independent-assortment", size=(w(0.8), 3.5), alt=ALT)
def independent_assortment(c):
    layout(c, 3.3, "Layout A", MOTHER, FATHER)
    layout(c, 10.3, "Layout B", FATHER, MOTHER)
    c.text((6.8, -0.3), "2 pairs: 2 x 2 = 4 ways", pos="below")
    c.text((6.8, -1.3), "23 pairs: 2 to the 23", pos="below")
