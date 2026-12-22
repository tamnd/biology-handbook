"""C1, Chapter 14, fig:combinations. The line-up and the swap multiply: independent assortment beside crossing over.

Our own schematic drawing, not to scale. The line-up chooses whole chromosomes and the swap cuts within them, so
their effects multiply. The real human number is 23 pairs, 46 in all (tjio1956); three pairs are drawn on the left.
"""

from _c1_14 import CODE, FATHER, MOTHER, patchwork, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two boxes. The left box, independent assortment, shows three pairs giving eight columns of outcomes like a"
       " small tree. The right box, crossing over, shows one chromosome cut and rejoined at two points into many"
       " patterns. A plus sign between them and a large number beneath: the two together give far more than either"
       " alone.")

ROWS = [[5.75], [3.4, 8.1], [2.2, 4.6, 6.9, 9.3], [1.3, 2.6, 3.9, 5.2, 6.5, 7.8, 9.1, 10.4]]
ROWY = [15.5, 13.0, 10.5, 8.0]


@figure("c1-14-combinations", size=(w(0.7), 2.6), alt=ALT)
def combinations(c):
    # Left box: independent assortment, a tree of three choices giving 2 x 2 x 2 = 8 outcomes.
    c.rounded_rect(0.3, 6.1, 11.1, 17.0, 0.3, color="ink", width=1.1)
    c.text((5.7, 16.4), "Independent assortment", pos="center")
    for r in range(len(ROWS) - 1):
        for i, x in enumerate(ROWS[r]):
            for child in (ROWS[r + 1][2 * i], ROWS[r + 1][2 * i + 1]):
                c.segment((x, ROWY[r]), (child, ROWY[r + 1]), color="muted", width=0.8)
    for r, xs in enumerate(ROWS):
        for i, x in enumerate(xs):
            col = MOTHER if (r == len(ROWS) - 1 and i % 2 == 0) else FATHER if r == len(ROWS) - 1 else "ink"
            c.circle((x, ROWY[r]), 0.13, fill=col, color=col)
    c.label((5.7, 7.0), r"2 \times 2 \times 2 = 8", pos="center")

    # Right box: crossing over, one chromosome cut and rejoined into many patchwork patterns.
    c.rounded_rect(12.3, 6.1, 18.0, 17.0, 0.3, color="ink", width=1.1)
    c.text((15.1, 16.4), "Crossing over", pos="center")
    patterns = [[(1.0, MOTHER)], [(0.55, MOTHER), (0.45, FATHER)],
                [(0.35, MOTHER), (0.4, FATHER), (0.25, MOTHER)],
                [(0.25, FATHER), (0.45, MOTHER), (0.3, FATHER)]]
    for x, pat in zip((13.2, 14.5, 15.8, 17.1), patterns):
        patchwork(c, x, 8.2, 14.4, pat, hw=0.2)
    c.text((15.1, 7.2), "many patterns", pos="center")

    # The two together.
    c.label((11.7, 11.5), "+", pos="center")
    c.text((9.0, 4.8), "the two together: far more than either alone", pos="below")
