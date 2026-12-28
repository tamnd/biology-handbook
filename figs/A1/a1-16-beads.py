"""A1, Chapter 16, fig:a1-16-beads (05-seen-only-once.md). Thirty draws from a bag, sorted by sign. Made-up numbers."""

import numpy as np

from _a1_16 import CODE, bag, bead, w  # noqa: F401
from bhb.figlib import figure

COLUMNS = (6, 4, 4, 3, 3, 2, 2, 2, 1, 1, 1, 1)      # how often each of the 12 colours came
assert sum(COLUMNS) == 30 and COLUMNS.count(1) == 4 and COLUMNS.count(2) == 3
H = 2.0


@figure("a1-16-beads", size=(w(1), 2.45), panels=2, ratios=(1.0, 3.6),
        alt="Two panels. Panel a, the bag: a cloth bag with a few beads beside its opening. Panel b, 30 draws: 12 columns of"
            " beads, sorted by how often each colour came. One column has 6 beads, two columns have 4, two have 3, three have 2"
            " and four have 1. A bracket under the three columns of two reads seen twice: 3, and a bracket under the four"
            " columns of one reads seen once: 4. On the right stand empty rings with the label not seen: at least about 3.")
def beads(a, b):
    a.view(0, 1.1, 0, H)
    bag(a, 0.55, 0.35, 1.05)
    for x, y, k in ((0.2, 1.52, 1), (0.42, 1.68, 7), (0.68, 1.55, 3), (0.92, 1.7, 9)):
        bead(a, x, y, 0.09, k)
    a.caption = "the bag"
    b.view(0, 4.0, 0, H)
    d, x0, y0 = 0.255, 0.14, 0.55
    for k, n in enumerate(COLUMNS):
        for j in range(n):
            bead(b, x0 + d * k, y0 + 0.235 * j, 0.1, k)
    for first, last, words in ((5, 7, ("seen", "twice: 3")), (8, 11, ("seen", "once: 4"))):
        p, q = x0 + d * first - 0.1, x0 + d * last + 0.1
        b.path([(p, y0 - 0.13), (p, y0 - 0.19), (q, y0 - 0.19), (q, y0 - 0.13)], color="accent", width=1.0)
        for j, one in enumerate(words):
            b.text(((p + q) / 2, y0 - 0.29 - 0.16 * j), "\\strut " + one)
    for j in range(3):
        b.path([(3.52 + 0.1 * np.cos(t), y0 + 0.235 * j + 0.1 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 30)], color="ink", width=0.8, dash="dashed")
    for j, one in enumerate(("not seen:", "at least", "about 3")):
        b.text((3.52, y0 + 1.12 - 0.16 * j), "\\strut " + one)
    b.caption = "30 draws"
