"""C1, Chapter 14, fig:opening-plate. Why a cell must halve its chromosomes before it makes an egg or a sperm.

Our own schematic drawing, not to scale. On the left the real path keeps 46; on the right a wrong path doubles the
number every generation.
"""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import bio, figure
from _c1_14 import CODE, FATHER, MOTHER, cell, crowd, lead, w  # noqa: F401

ALT = ("On the left, a child between two parents. An arrow from the mother carries an egg with 23 single chromosomes,"
       " and an arrow from the father carries a sperm with 23. The two meet in a cell that now holds 46, drawn as 23"
       " pairs. On the right, a wrong path: an egg and a sperm that each kept 46 give a child with 92, and the next"
       " child 184.")


@figure("c1-14-opening-plate", size=(w(1), 3.1), alt=ALT)
def opening_plate(c):
    inches(c, w(1), 3.1)
    m = (1.72, 1.55)
    for x, u, col, who, words in ((0.32, 1.02, MOTHER, "mother", "egg, 23"), (3.12, 2.42, FATHER, "father", "sperm, 23")):
        bio.person(c, (x, 1.35), long=1.45, level=1)
        c.text((x, 1.3), who, pos="below")
        s = np.sign(m[0] - x)
        at = (u, 2.42)
        if col == FATHER:
            c.spline([(at[0] + 0.14, at[1] + 0.27), (at[0] + 0.19, at[1] + 0.38), (at[0] + 0.14, at[1] + 0.46), (at[0] + 0.24, at[1] + 0.54)], color="ink", width=1.2)
        cell(c, at, 0.31)
        crowd(c, at, 0.24, (col,), who)
        c.arrow((x + s * 0.24, 2.42), (u - s * 0.34, 2.42))
        c.arrow((u + s * 0.2, 2.14), (m[0] - s * 0.3, m[1] + 0.36))
        c.text((u - (0.05 if col == MOTHER else 0.34), 2.85), words, pos="center")
    cell(c, m, 0.44)
    crowd(c, m, 0.36, (MOTHER, FATHER), "child")
    c.text((2.22, 1.1), "23 pairs, 46", pos="right", color="accent", gap=0)
    lead(c, (2.24, 1.14), (2.05, 1.3))
    c.arrow((m[0], 1.08), (m[0], 0.92))
    bio.person(c, (m[0], 0.05), long=0.82, level=1)
    c.text((m[0] + 0.25, 0.4), "child", pos="right")
    # The wrong path, in grey.
    x = 4.45
    c.segment((3.62, 0.1), (3.62, 2.9), color="light", width=0.8)
    lines(c, (x + 0.1, 2.72), r"if nothing\\were halved", color="accent")
    for s, words in ((-1, "egg"), (1, "sperm")):
        q = (x + s * 0.4, 1.95)
        cell(c, q, 0.23, color="muted")
        c.label(q, "46", pos="center")
        c.text((q[0], q[1] + 0.22), words, pos="above", color="mutedtext")
        c.arrow((q[0] - s * 0.13, q[1] - 0.22), (x + s * 0.15, 1.4), color="muted")
    for y, r, n, words in ((1.15, 0.27, "92", "child"), (0.4, 0.31, "184", "next child")):
        cell(c, (x, y), r, color="muted")
        c.label((x, y), n, pos="center")
    c.arrow((x, 0.87), (x, 0.73), color="muted")
    c.text((x + 0.27, 1.15), "child", pos="right", color="mutedtext")
    lines(c, (x + 0.31, 0.4), r"next\\child", pos="right", align="left", color="mutedtext")
