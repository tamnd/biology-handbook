"""C1, Chapter 14, fig:independent-assortment. Two layouts of the same two pairs send different mixes to the poles.

Our own schematic drawing, not to scale. Each pair settles its orientation on its own, so different layouts send
different mixes to the gametes. The real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn.
"""

from _c1_kit import inches
from bhb.figlib import figure
from _c1_14 import CODE, FATHER, LONG, MOTHER, SHORT, SPINDLE, cell, dyad, w  # noqa: F401

ALT = ("Two pairs of chromosomes at the middle of a cell, a long pair and a short pair, mother's copies in one shade"
       " and father's in another. Two layouts are drawn. In the first, both mother's chromosomes face the top. In the"
       " second, mother's long and father's short face the top. Arrows show that each layout sends a different mix to"
       " each end.")


@figure("c1-14-independent-assortment", size=(w(0.8), 3.5), alt=ALT)
def independent_assortment(c):
    inches(c, w(0.8), 3.5)
    y = 1.86
    for x, words, short in ((1.0, "Layout A", (MOTHER, FATHER)), (3.1, "Layout B", (FATHER, MOTHER))):
        c.text((x, 3.27), words, pos="center")
        cell(c, (x, y), 0.72, 0.56)
        for s, long, sh in ((1, MOTHER, short[0]), (-1, FATHER, short[1])):
            for q, size, col in ((x - 0.28, LONG, long), (x + 0.3, SHORT, sh)):
                c.segment((x, y + s * 0.5), (q, y + s * 0.13), color=SPINDLE, width=0.7)
                dyad(c, (q, y + s * 0.09), size, col, 90)
            c.arrow((x, y + s * 0.6), (x, y + s * 0.78))
            cell(c, (x, y + s * 1.02), 0.38, 0.23)
            dyad(c, (x - 0.12, y + s * 1.02), LONG * 0.8, long)
            dyad(c, (x + 0.15, y + s * 1.02), SHORT, sh)
    c.text((2.05, 0.36), r"2 pairs: $2 \times 2 = 4$ kinds of gamete", pos="center", math=False)
    c.text((2.05, 0.1), r"23 pairs: $2^{23}$, more than 8 million", pos="center", math=False)
