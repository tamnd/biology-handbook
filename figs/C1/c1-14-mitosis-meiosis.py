"""C1, Chapter 14, fig:mitosis-meiosis. Mitosis and meiosis side by side, from one diploid cell with two pairs.

Our own schematic drawing, not to scale. Mitosis keeps two sets and makes copies; meiosis gives one set and four
different cells. The real human number is 23 pairs, 46 in all (tjio1956); two pairs are drawn.
"""

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_14 import CODE, FATHER, LONG, MOTHER, SHORT, SWAPPED, cell, dyad, single, w  # noqa: F401

ALT = ("Two columns from one diploid cell with two pairs of chromosomes. The left column, mitosis, gives two cells"
       " each with two full pairs, the same as the start. The right column, meiosis, gives four cells each with one"
       " chromosome of each pair, and the chromosomes in them are mixtures of the two shades because pieces were"
       " swapped.")


@figure("c1-14-mitosis-meiosis", size=(w(1), 3.5), alt=ALT)
def mitosis_meiosis(c):
    inches(c, w(1), 3.5)
    top = (2.6, 3.0)
    cell(c, top, 0.46, 0.31)
    for x, long, col in ((-0.22, LONG, MOTHER), (-0.07, LONG, FATHER), (0.11, SHORT, MOTHER), (0.24, SHORT, FATHER)):
        single(c, (top[0] + x, top[1]), long, col)
    lines(c, (3.16, 3.05), r"one diploid cell,\\two pairs", pos="right", align="left")

    def copied(x, y):
        cell(c, (x, y), 0.6, 0.33)
        for q, long, col in ((-0.36, LONG, MOTHER), (-0.13, LONG, FATHER), (0.12, SHORT, MOTHER), (0.34, SHORT, FATHER)):
            dyad(c, (x + q, y), long, col)
    for x, s, words in ((1.3, -1, "mitosis"), (3.9, 1, "meiosis")):
        c.arrow((top[0] + s * 0.42, 2.76), (x - s * 0.42, 2.42))
        copied(x, 2.08)
        c.text((x + s * 0.15, 2.46), words, pos="above", color="accent" if s > 0 else "ink")
    # Mitosis: the copies part once.
    for s in (-1, 1):
        x = 1.3 + s * 0.6
        c.arrow((1.3 + s * 0.2, 1.72), (x - s * 0.06, 1.02))
        cell(c, (x, 0.66), 0.46, 0.31)
        for q, long, col in ((-0.22, LONG, MOTHER), (-0.07, LONG, FATHER), (0.11, SHORT, MOTHER), (0.24, SHORT, FATHER)):
            single(c, (x + q, 0.66), long, col)
    lines(c, (0.84, 1.42), r"copy,\\divide once", pos="left", align="right")
    c.text((1.3, 0.13), "2 cells, 2 sets each", pos="center")
    # Meiosis: the pairs part, then the sisters.
    for s, a, b in ((-1, SWAPPED[0], SWAPPED[1]), (1, SWAPPED[1], SWAPPED[0])):
        x = 3.9 + s * 0.6
        c.arrow((3.9 + s * 0.2, 1.72), (x - s * 0.2, 1.62))
        cell(c, (x, 1.36), 0.4, 0.27)
        dyad(c, (x - 0.12, 1.36), LONG, a)
        dyad(c, (x + 0.17, 1.36), SHORT, b)
        for j, t in enumerate((-1, 1)):
            q = x + t * 0.29
            c.arrow((x + t * 0.14, 1.07), (q - t * 0.05, 0.96))
            cell(c, (q, 0.63), 0.24, 0.31)
            single(c, (q - 0.07, 0.63), LONG, a[j])
            single(c, (q + 0.1, 0.63), SHORT, b[j])
    lines(c, (2.86, 1.36), r"copy,\\divide\\twice", pos="left", align="right")
    c.text((3.9, 0.13), "4 cells, 1 set each", pos="center")
