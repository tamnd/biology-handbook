"""C1, Chapter 14, fig:summary. Copy once, divide twice, to four haploid cells; fertilisation remakes the diploid set.

Our own schematic drawing, not to scale. A side note marks the one pair that can fail to separate (Section 6). The
real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn.
"""

from _c1_14 import (CODE, FATHER, MOTHER, cell, centromere, chromatid,  # noqa: F401
                    dyad, rod, w)
from bhb.figlib import figure

ALT = ("A strip from left to right. A diploid cell with 23 pairs, an arrow marked copy once, an arrow marked divide"
       " twice, four haploid cells each with 23 single chromosomes drawn as patchworks of two colours. Below, two of"
       " the cells join at fertilisation to remake a diploid cell. A side note marks the one pair that can fail to"
       " separate.")


def two_pairs(c, cx, cy):
    rod(c, cx - 0.9, cy, 1.6, MOTHER)
    rod(c, cx - 0.4, cy, 1.6, FATHER)
    rod(c, cx + 0.4, cy, 0.9, MOTHER)
    rod(c, cx + 0.9, cy, 0.9, FATHER)


def haploid(c, cx, cy, long_pieces, short_color):
    cell(c, cx, cy, 0.95, 1.5)
    chromatid(c, cx - 0.35, cy - 0.8, cy + 0.8, long_pieces[0], hw=0.16,
              swap_to=long_pieces[1], swap_frac=0.45)
    centromere(c, cx - 0.35, cy, r=0.1)
    rod(c, cx + 0.35, cy, 0.9, short_color)


@figure("c1-14-summary", size=(w(0.95), 2.9), alt=ALT)
def summary(c):
    # The diploid cell, copied once and divided twice.
    cell(c, 2.3, 8.6, 2.0, 1.6)
    two_pairs(c, 2.3, 8.6)
    c.label((2.3, 6.6), r"\textrm{23 pairs, }46", pos="below", math=True)

    c.arrow((4.5, 8.6), (5.7, 8.6))
    c.text((5.1, 9.2), "copy once", pos="above")
    cell(c, 7.2, 8.6, 2.0, 1.6)
    dyad(c, 6.5, 8.6, 1.6, MOTHER)
    dyad(c, 6.9, 8.6, 1.6, FATHER)
    dyad(c, 7.6, 8.6, 0.9, MOTHER)
    dyad(c, 7.9, 8.6, 0.9, FATHER)
    c.arrow((9.4, 8.6), (10.6, 8.6))
    c.text((10.0, 9.2), "divide twice", pos="above")

    # Four haploid cells, each a new patchwork mix.
    specs = [((MOTHER, FATHER), FATHER), ((MOTHER, MOTHER), MOTHER),
             ((FATHER, MOTHER), FATHER), ((FATHER, FATHER), MOTHER)]
    xs = (12.2, 14.2, 16.2, 18.2)
    for x, (lp, sc) in zip(xs, specs):
        haploid(c, x, 8.6, lp, sc)
    c.text((15.2, 10.6), "four haploid cells, each 23", pos="above")

    # Fertilisation remakes the diploid set from two of the cells.
    c.arrow((12.2, 6.9), (14.2, 4.0))
    c.arrow((14.2, 6.9), (14.4, 4.0))
    cell(c, 14.3, 2.9, 2.0, 1.5)
    two_pairs(c, 14.3, 2.9)
    c.label((14.3, 1.1), "46", pos="below")
    c.text((11.2, 3.4), "fertilisation", pos="left")

    # The side note: the one pair that can fail to separate.
    c.circle((7.75, 8.6), 0.7, color="accent", width=1.4)
    c.arrow((7.75, 7.7), (6.0, 5.2), color="accent")
    c.text((6.0, 5.2), "this pair can fail to separate (Section 6)", pos="below", color="accent")
