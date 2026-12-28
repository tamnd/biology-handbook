"""C1, Chapter 14, fig:crossing-over. One crossover in a bivalent makes each inner chromatid part mother, part father.

Our own schematic drawing, not to scale. The two inner chromatids break at the same place and rejoin across, so each
is part mother and part father below the chiasma.
"""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure
from bhb.figlib.bio import shape
from _c1_14 import FATHER, MOTHER, lead, rope, w

ALT = ("Two drawings of a bivalent of four chromatids. Two inner chromatids, one from each homologue, cross"
       " each other at one point. In the second drawing, after the swap, each of the two chromatids carries a"
       " length of the other shade below the crossing point, so each is part mother and part father.")


@figure("c1-14-crossing-over", size=(w(0.8), 2.9), alt=ALT)
def crossing_over(c):
    inches(c, w(0.8), 2.9)
    top, low, mid = 2.3, 0.42, 1.0
    wide = 0.13
    for x0, joined in ((0.95, True), (3.15, False)):
        a, b, e, f = x0 - 0.37, x0 - 0.2, x0 + 0.2, x0 + 0.37
        rope(c, [(a, top), (a, 1.4), (a, low)], wide, MOTHER)
        rope(c, [(f, top), (f, 1.4), (f, low)], wide, FATHER)
        share = (top - mid) / (top - low)
        if joined:
            bend = [(0, top), (0, 1.9), (0, 1.5), (0.03, 1.3), (0.12, 1.12), (0.2, mid), (0.28, 0.88), (0.37, 0.72), (0.4, 0.6), (0.4, low)]
            down = shape.spline(np.array(bend), 8)
            rope(c, [(b + u, v) for u, v in down], wide, ((share, MOTHER), (1 - share, FATHER)))
            rope(c, [(e - u, v) for u, v in down], wide, ((share, FATHER), (1 - share, MOTHER)))
        else:
            rope(c, [(b, top), (b, 1.4), (b, low)], wide, ((share, MOTHER), (1 - share, FATHER)))
            rope(c, [(e, top), (e, 1.4), (e, low)], wide, ((share, FATHER), (1 - share, MOTHER)))
        for m in ((a + b) / 2, (e + f) / 2):
            c.circle((m, 1.95), 0.075, fill="ink", color=None)
        c.text((x0 - 0.285, top + 0.03), "mother", pos="above", color=MOTHER)
        c.text((x0 + 0.285, top + 0.03), "father", pos="above", color=FATHER)
        c.text((x0, 0.2), "at the crossing" if joined else "after the swap", pos="center")
    c.circle((0.95, mid), 0.17, color="accent", width=1.5)
    c.arrow((1.78, 1.35), (2.3, 1.35))
    lead(c, (1.52, mid), (1.13, mid))
    c.text((1.54, mid), "chiasma", pos="right", color="accent", gap=0)
