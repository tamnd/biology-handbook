"""C1, Chapter 14, fig:variation-line. One mixing seen at five scales, from a cut DNA strand to a whole population.

Our own schematic drawing, not to scale. Each stop is the one before it seen one scale up: a cut strand, a patchwork
chromosome, a mixed gamete, a group of children who differ, and a population that selection then acts on.
"""

from _c1_14 import (CODE, FATHER, MOTHER, cell, centromere, chromatid,  # noqa: F401
                    patchwork, person, rod, w)
from bhb.figlib import figure

ALT = ("Five stops on a line from small to large. First, a DNA strand cut and rejoined. Second, a single chromosome"
       " drawn as a patchwork of two colours. Third, one gamete carrying a new mix of chromosomes. Fourth, a group of"
       " children who all differ. Fifth, a population with a spread of forms, and an arrow marking selection acting on"
       " the spread.")


def rail(c, last=False):
    if last:
        c.arrow((0.3, 0.6), (5.9, 0.6), color="muted")
    else:
        c.segment((0.3, 0.6), (6.0, 0.6), color="muted", width=1.0)


@figure("c1-14-variation-line", size=(w(1), 2.4), panels=5, alt=ALT)
def variation_line(p1, p2, p3, p4, p5):
    # Stop 1: a DNA strand cut and rejoined, the two shades swapping at the cut.
    chromatid(p1, 2.7, 3.0, 7.2, MOTHER, hw=0.1, swap_to=FATHER, swap_frac=0.5)
    chromatid(p1, 3.3, 3.0, 7.2, FATHER, hw=0.1, swap_to=MOTHER, swap_frac=0.5)
    for i in range(5):
        p1.segment((2.7, 3.4 + i * 0.9), (3.3, 3.4 + i * 0.9), color="muted", width=0.7)
    p1.text((3.0, 8.4), "1 DNA strand", pos="above")
    rail(p1)

    # Stop 2: a single chromosome, a patchwork of the two shades.
    patchwork(p2, 3.0, 2.6, 7.6, [(0.3, MOTHER), (0.4, FATHER), (0.3, MOTHER)], hw=0.26)
    centromere(p2, 3.0, 5.1, r=0.16)
    p2.text((3.0, 8.4), "2 Chromosome", pos="above")
    rail(p2)

    # Stop 3: one gamete carrying a new mix of whole chromosomes.
    cell(p3, 3.0, 5.0, 1.9, 2.4)
    rod(p3, 2.3, 5.0, 2.6, MOTHER)
    chromatid(p3, 3.0, 3.7, 6.3, FATHER, swap_to=MOTHER, swap_frac=0.4)
    centromere(p3, 3.0, 5.0, r=0.12)
    rod(p3, 3.7, 5.0, 1.8, FATHER)
    p3.text((3.0, 8.4), "3 Gamete", pos="above")
    rail(p3)

    # Stop 4: a group of children who all differ.
    for x, h in [(1.2, 3.6), (2.6, 3.0), (4.0, 3.9), (5.3, 3.2)]:
        person(p4, x, 2.0, h)
    p4.text((3.0, 8.4), "4 Children", pos="above")
    rail(p4)

    # Stop 5: a population with a spread of forms, and selection acting on it.
    for x, y in [(0.9, 5.4), (1.9, 6.3), (2.9, 5.6), (3.9, 6.4), (1.3, 4.3),
                 (2.4, 4.6), (3.4, 4.2), (4.3, 5.1), (1.7, 3.2), (3.0, 3.0)]:
        person(p5, x, y, 1.4, color="muted")
    p5.arrow((0.8, 8.1), (4.8, 8.1), color="accent")
    p5.text((2.8, 8.2), "selection", pos="above", color="accent")
    rail(p5, last=True)
