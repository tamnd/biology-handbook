"""C1, Chapter 14, fig:nondisjunction. A pair of chromosome 21 that fails to separate gives one gamete two copies.

Our own schematic drawing, not to scale. Only the chromosome 21 pair is drawn clearly; the rest is a faint
background. The accent marks the fault, where one gamete ends with two copies and the other with none.
"""

from _c1_kit import inches
from bhb.figlib import figure
from _c1_14 import CODE, FATHER, MOTHER, SPINDLE, cell, dyad, single, w  # noqa: F401

ALT = ("Two columns. The normal column: a pair separates, one homologue to each side, and each of the two gametes"
       " gets one copy. The fault column: the pair stays together and both homologues go to one side, so one gamete"
       " gets two copies and the other gets none.")


@figure("c1-14-nondisjunction", size=(w(0.8), 3.4), alt=ALT)
def nondisjunction(c):
    inches(c, w(0.8), 3.4)
    grey = "muted"
    for x, words, fault in ((1.0, "Normal", False), (3.1, "Fault", True)):
        y = 2.25
        c.text((x, 3.1), words, pos="center", color="accent" if fault else "ink")
        cell(c, (x, y), 0.86, 0.62)
        for s, col in ((-1, MOTHER), (1, FATHER)):
            for v in (0.33, -0.33):
                c.segment((x + s * 0.78, y), (x + s * 0.34, y + v), color=SPINDLE, width=0.7)
                dyad(c, (x + s * 0.34, y + v), 0.26, grey, s * 12)
            u = x + s * 0.3 if not fault else x - 0.42 + 0.24 * (s > 0)
            to = x + s * 0.78 if not fault else x - 0.78
            c.segment((to, y), (u, y), color=SPINDLE, width=0.7)
        for s, col in ((-1, MOTHER), (1, FATHER)):
            u = x + s * 0.3 if not fault else x - 0.42 + 0.24 * (s > 0)
            dyad(c, (u, y), 0.26, col)
        for s, col in ((-1, MOTHER), (1, FATHER)):
            q = x + s * 0.5
            c.arrow((x + s * 0.3, 1.58), (q - s * 0.04, 1.3))
            cell(c, (q, 0.86), 0.38)
            for v in (0.23, -0.23):
                single(c, (q, 0.86 + v), 0.2, grey, 90)
            if not fault:
                single(c, (q, 0.86), 0.2, col)
            elif s < 0:
                single(c, (q - 0.07, 0.86), 0.2, MOTHER)
                single(c, (q + 0.07, 0.86), 0.2, FATHER)
            n = 1 if not fault else (2 if s < 0 else 0)
            c.text((q, 0.3), {0: "none", 1: "1 copy", 2: "2 copies"}[n], pos="center", color="accent" if fault else "ink")
