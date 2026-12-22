"""C1, Chapter 14, fig:opening-plate. Why a cell must halve its chromosomes before it makes an egg or a sperm.

Our own schematic drawing, not to scale. On the left the real path keeps 46; on the right a wrong path doubles the
number every generation.
"""

from _c1_14 import CODE, FATHER, MOTHER, cell, dyad, person, rod, w  # noqa: F401
from bhb.figlib import bio, figure

ALT = ("On the left, a child between two parents. An arrow from the mother carries an egg with 23 single chromosomes,"
       " and an arrow from the father carries a sperm with 23. The two meet in a cell that now holds 46, drawn as 23"
       " pairs. On the right, a wrong path: an egg and a sperm that each kept 46 give a child with 92, and the next"
       " child 184.")


def few_single(c, cx, cy, color, n=5):
    """A handful of single chromosomes inside a gamete."""
    for i in range(n):
        rod(c, cx - 0.9 + 0.45 * i, cy, 1.1, color, p=0.5)


def few_pairs(c, cx, cy, n=4):
    """A handful of chromosome pairs: one mother rod and one father rod side by side."""
    for i in range(n):
        x = cx - 1.4 + 0.8 * i
        rod(c, x - 0.17, cy, 1.1, MOTHER, p=0.5)
        rod(c, x + 0.17, cy, 1.1, FATHER, p=0.5)


@figure("c1-14-opening-plate", size=(w(1), 3.0), alt=ALT)
def opening_plate(c):
    # The real path, on the left.
    person(c, 0.8, 3.1, 2.4)
    person(c, 6.2, 3.1, 2.4)
    person(c, 3.5, 0.0, 1.8)
    c.text((0.8, 3.1), "mother", pos="below")
    c.text((6.2, 3.1), "father", pos="below")
    c.text((3.5, 0.0), "child", pos="below")
    cell(c, 1.3, 2.4, 1.2, 0.9)
    few_single(c, 1.3, 2.4, MOTHER, 5)
    c.text((1.3, 1.5), "egg 23", pos="below")
    cell(c, 5.7, 2.4, 1.2, 0.9)
    few_single(c, 5.7, 2.4, FATHER, 5)
    c.text((5.7, 1.5), "sperm 23", pos="below")
    cell(c, 3.5, 2.5, 1.5, 1.2)
    few_pairs(c, 3.5, 2.5, 4)
    c.arrow((2.3, 2.3), (2.4, 2.5))
    c.arrow((4.7, 2.3), (4.6, 2.5))
    c.label((3.5, 3.7), r"\textrm{23 pairs, }46", pos="above", math=True, color="accent")
    c.arrow((3.5, 1.3), (3.5, 0.8))

    # The wrong path, on the right, in grey, set off by a cross.
    gx = 9.4
    cell(c, gx, 3.0, 0.95, 0.75, color="muted")
    c.text((gx, 3.0), "46", pos="center", color="muted")
    c.text((gx, 2.1), "egg 46", pos="below", color="muted")
    cell(c, gx + 3.0, 3.0, 0.95, 0.75, color="muted")
    c.text((gx + 3.0, 3.0), "46", pos="center", color="muted")
    c.text((gx + 3.0, 2.1), "sperm 46", pos="below", color="muted")
    cell(c, gx + 1.5, 1.1, 1.05, 0.85, color="muted")
    c.text((gx + 1.5, 1.1), "92", pos="center", color="muted")
    cell(c, gx + 1.5, -0.9, 1.15, 0.95, color="muted")
    c.text((gx + 1.5, -0.9), "184", pos="center", color="muted")
    c.arrow((gx + 0.5, 2.5), (gx + 1.1, 1.7), color="muted")
    c.arrow((gx + 2.5, 2.5), (gx + 1.9, 1.7), color="muted")
    c.arrow((gx + 1.5, 0.2), (gx + 1.5, -0.3), color="muted")
    c.segment((gx - 0.6, 3.9), (gx + 3.6, -1.7), color="muted", width=2.2)
    c.segment((gx + 3.6, 3.9), (gx - 0.6, -1.7), color="muted", width=2.2)
    bio.not_to_scale(c, (3.5, -1.5))
