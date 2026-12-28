"""C1, Chapter 14, fig:pairing. The two homologues pair band to band and a protein zip holds them as one bivalent.

Our own schematic drawing, not to scale. Pairing matches the two homologues band to band and holds them together as
one object of four chromatids.
"""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_14 import FATHER, MOTHER, cell, dyad, lead, w

ALT = ("Three steps. First, two homologous chromosomes, each already two joined sisters, lie apart in the"
       " nucleus. Second, they lie side by side, matching band to band. Third, a protein zip joins them along"
       " their whole length into a bivalent of four chromatids.")


@figure("c1-14-pairing", size=(w(0.8), 2.4), alt=ALT)
def pairing(c):
    inches(c, w(0.8), 2.4)
    y, long = 1.32, 0.72
    for k, words in enumerate(("1 Apart", "2 Side by side", "3 Zipped")):
        x = 0.68 + 1.37 * k
        c.text((x, 2.14), words, pos="center")
        cell(c, (x, y), 0.62, 0.62, color="membrane", fill=tint("membrane", 0.88))
        at = (((x - 0.24, y + 0.08), 20), ((x + 0.24, y - 0.07), -28)) if k == 0 else \
            (((x - 0.12 - 0.03 * (k == 1), y), 0), ((x + 0.12 + 0.03 * (k == 1), y), 0))
        if k == 2:
            for t in np.linspace(-0.46, 0.46, 13):
                c.segment((x - 0.055, y + t * long), (x + 0.055, y + t * long), color="accent", width=1.0)
            for s in (-1, 1):
                c.segment((x + s * 0.03, y - 0.48 * long), (x + s * 0.03, y + 0.48 * long), color="accent", width=1.0)
        for (p, a), col in zip(at, (MOTHER, FATHER)):
            dyad(c, p, long, col, a, open=0.0)
            for t in (0.3, 0.2, -0.12, -0.33):                       # the same bands on both
                for s in (-1, 1):
                    q = shape.place([(s * 0.0375 - 0.026, t * long), (s * 0.0375 + 0.026, t * long)], p, a)
                    c.segment(q[0], q[1], color="ink", width=1.3)
        if k < 2:
            c.arrow((x + 0.63, y), (x + 0.74, y), width=1.0)
    x = 0.68 + 2.74
    lead(c, (x - 0.28, 0.42), (x - 0.02, y - 0.3))
    c.text((x + 0.68, 0.4), "bivalent: 2 chromosomes, 4 chromatids", pos="below left")
