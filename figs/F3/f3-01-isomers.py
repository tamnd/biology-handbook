"""F3, Chapter 1, fig:f3-01-isomers. The two forms of four carbon atoms, and how fast the number of frames grows.

Boiling points and counts as in the caption (mcmurry2023).
"""

import math

import numpy as np

from _f3_01 import COS30, zigzag
from _f3_kit import CODE, chem, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-isomers", size=(5.29, 1.9),
        alt="On the left, two skeletal drawings labelled with the formula C4H10. The first is a straight zigzag"
            " of four carbon atoms, labelled butane, boils at minus 1 degree. The second is a central carbon with"
            " three lines out to carbon atoms, a branched shape, labelled isobutane, boils at minus 12 degrees. On"
            " the right, a small table headed carbon atoms and number of skeletons, with rows: 4 gives 2, 5 gives"
            " 3, 6 gives 5, 7 gives 9. A note says both molecules on the left share the formula C4H10 but differ"
            " in how the atoms are joined.")
def isomers(c):
    inch(c)
    r = 0.32
    zigzag(c, (0.05, 0), 4, r)
    m = np.array([2.1, 0.1])
    for a in (90, 210, 330):
        c.segment(m, m + r * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]), width=1.2)
    lines(c, (0.05 + 1.5 * r * COS30, -0.3), "butane|boils at $-1$ °C", pos="below", gap=0)
    lines(c, (2.1, -0.3), "isobutane|boils at $-12$ °C", pos="below", gap=0)
    chem(c, (1.27, 0.5), "C4H10", pos="above")
    lines(c, (1.27, -0.76), "the same formula,|the atoms joined in another way", pos="below", gap=0, color="accent")
    x0, x1, xm, y0 = 3.25, 5.2, 4.2, 0.62
    lines(c, (3.7, y0 + 0.02), "carbon|atoms", pos="above", gap=1)
    lines(c, (4.7, y0 + 0.02), "number of|skeletons", pos="above", gap=1)
    c.segment((x0, y0), (x1, y0), width=1.0)
    for i, (n, k) in enumerate(((4, 2), (5, 3), (6, 5), (7, 9))):
        y = y0 - 0.19 - 0.29 * i
        c.label((3.7, y), str(n), pos="center")
        c.label((4.7, y), str(k), pos="center", color="accent")
        c.segment((x0, y - 0.145), (x1, y - 0.145), color="light" if i < 3 else "ink", width=0.7)
