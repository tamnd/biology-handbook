"""C1, Chapter 14, fig:mitosis-meiosis. Mitosis and meiosis side by side, from one diploid cell with two pairs.

Our own schematic drawing, not to scale. Mitosis keeps two sets and makes copies; meiosis gives one set and four
different cells. The real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn.
"""

from _c1_14 import CODE, FATHER, MOTHER, cell, centromere, chromatid, dyad, rod, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two columns from one diploid cell with two pairs of chromosomes. The left column, mitosis, gives two cells"
       " each with two full pairs, the same as the start. The right column, meiosis, gives four cells each with one"
       " chromosome of each pair, and the chromosomes in them are mixtures of the two shades because pieces were"
       " swapped.")

LONG, SHORT = 1.5, 0.85


def single(c, cx, cy, length, color, patch=None):
    y0, y1 = cy - 0.5 * length, cy + 0.5 * length
    chromatid(c, cx, y0, y1, color, hw=0.18, swap_to=patch, swap_frac=0.42)
    centromere(c, cx, cy, r=0.1)


def two_pairs(c, cx, cy):
    """Two full pairs (long and short), one mother rod and one father rod each: a diploid set."""
    rod(c, cx - 1.0, cy, LONG, MOTHER)
    rod(c, cx - 0.5, cy, LONG, FATHER)
    rod(c, cx + 0.5, cy, SHORT, MOTHER)
    rod(c, cx + 1.0, cy, SHORT, FATHER)


def two_pairs_copied(c, cx, cy):
    """Two full pairs after the copy: each chromosome is now two joined sister chromatids."""
    dyad(c, cx - 1.9, cy, LONG, MOTHER)
    dyad(c, cx - 0.6, cy, LONG, FATHER)
    dyad(c, cx + 1.0, cy, SHORT, MOTHER)
    dyad(c, cx + 2.3, cy, SHORT, FATHER)


@figure("c1-14-mitosis-meiosis", size=(w(1), 3.5), alt=ALT)
def mitosis_meiosis(c):
    # The one diploid cell at the top.
    cell(c, 7, 12.6, 2.6, 1.3)
    two_pairs(c, 7, 12.6)
    c.text((7, 14.2), "one diploid cell, two pairs", pos="above")

    c.arrow((5.6, 11.4), (3.6, 10.0))
    c.text((3.0, 10.9), "mitosis", pos="left")
    c.arrow((8.4, 11.4), (10.4, 10.0))
    c.text((11.0, 10.9), "meiosis", pos="right")

    # Left column: mitosis. Copy once, one division, two cells each a full diploid set.
    cell(c, 3.5, 8.7, 3.1, 1.2)
    two_pairs_copied(c, 3.5, 8.7)
    c.text((3.5, 7.3), "copy, divide once", pos="below")
    c.arrow((3.5, 6.6), (1.5, 5.2))
    c.arrow((3.5, 6.6), (5.5, 5.2))
    cell(c, 1.5, 3.9, 1.5, 1.2)
    two_pairs(c, 1.5, 3.9)
    cell(c, 5.5, 3.9, 1.5, 1.2)
    two_pairs(c, 5.5, 3.9)
    c.text((3.5, 1.7), "2 cells, 2 sets each", pos="below")

    # Right column: meiosis. Copy once, two divisions, four cells each one set, shades mixed, some patchwork.
    cell(c, 11.5, 8.7, 3.1, 1.2)
    two_pairs_copied(c, 11.5, 8.7)
    c.text((11.5, 7.3), "copy, divide twice", pos="below")
    c.arrow((11.5, 6.6), (9.0, 5.3))
    c.arrow((11.5, 6.6), (14.0, 5.3))
    mix = [(8.2, 3.9, MOTHER, FATHER, None), (10.4, 3.9, MOTHER, MOTHER, FATHER),
           (12.6, 3.9, FATHER, MOTHER, None), (14.8, 3.9, FATHER, FATHER, MOTHER)]
    for cx, cy, lc, sc, patch in mix:
        cell(c, cx, cy, 0.85, 1.2)
        single(c, cx - 0.28, cy, LONG, lc, patch=patch)
        single(c, cx + 0.32, cy, SHORT, sc)
    c.text((11.5, 1.7), "4 cells, 1 set each", pos="below")
