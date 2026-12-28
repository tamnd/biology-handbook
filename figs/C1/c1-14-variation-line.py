"""C1, Chapter 14, fig:variation-line. One mixing seen at five scales, from a cut DNA strand to a whole population.

Our own schematic drawing, not to scale. Each stop is the one before it seen one scale up: a cut strand, a patchwork
chromosome, a mixed gamete, a group of children who differ, and a population that selection then acts on.
"""

import numpy as np

from _c1_kit import inches
from bhb.figlib import bio, figure
from _c1_14 import CODE, FATHER, MOTHER, cell, crowd, rope, w  # noqa: F401

ALT = ("Five stops on a line from small to large. First, a DNA strand cut and rejoined. Second, a single chromosome"
       " drawn as a patchwork of two colours. Third, one gamete carrying a new mix of chromosomes. Fourth, a group of"
       " children who all differ. Fifth, a population with a spread of forms, and an arrow marking selection acting on"
       " the spread.")


@figure("c1-14-variation-line", size=(w(1), 1.95), alt=ALT)
def variation_line(c):
    inches(c, w(1), 1.95)
    y = 0.92
    for k, words in enumerate(("1 DNA strand", "2 Chromosome", "3 Gamete", "4 Children", "5 Population")):
        x = 0.5 + 1.045 * k
        c.text((x, 1.68), words, pos="center")
        if k < 4:
            c.arrow((x + 0.44, y), (x + 0.6, y), width=1.0)
        if k == 0:                                      # a double helix, cut and joined to another
            t = np.linspace(-1, 1, 81)
            strand = [np.stack([x + s * 0.11 * np.sin(t * 7.5), y + 0.52 * t], axis=1) for s in (-1, 1)]
            for i in range(4, 81, 6):
                if abs(strand[0][i][0] - strand[1][i][0]) > 0.05:
                    c.segment(strand[0][i], strand[1][i], color="muted", width=0.6)
            for p in strand:
                c.polyline(p[40:], color=MOTHER, width=1.8)
                c.polyline(p[:41], color=FATHER, width=1.8)
            c.segment((x - 0.2, y), (x + 0.2, y), color="accent", width=1.0, dash="dashed")
        elif k == 1:
            rope(c, [(x, y + 0.52), (x, y), (x, y - 0.52)], 0.15, ((0.3, MOTHER), (0.45, FATHER), (0.25, MOTHER)))
            c.circle((x, y + 0.12), 0.035, fill="ink", color=None)
        elif k == 2:
            cell(c, (x, y), 0.38)
            crowd(c, (x, y), 0.3, (MOTHER,), "mix", patch=True)
        elif k == 3:
            for u, tall in ((-0.25, 0.78), (0.03, 0.98), (0.29, 0.62)):
                bio.person(c, (x + u, y - 0.54), long=tall, level=1)
        else:
            for i, u in enumerate((-0.3, -0.1, 0.1, 0.3)):
                for v, tall in ((0.12, (0.4, 0.46, 0.36, 0.43)[i]), (-0.42, (0.44, 0.34, 0.47, 0.38)[i])):
                    bio.person(c, (x + u, y + v), long=tall, level=1)
            c.arrow((x - 0.38, 0.3), (x + 0.38, 0.3), color="accent", width=1.3)
            c.text((x, 0.26), "selection", pos="below", color="accent")
