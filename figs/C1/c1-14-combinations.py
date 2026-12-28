"""C1, Chapter 14, fig:combinations. The line-up and the swap multiply: independent assortment beside crossing over.

Our own schematic drawing, not to scale. The line-up chooses whole chromosomes and the swap cuts within them, so
their effects multiply. The real human number is 23 pairs, 46 in all (tjio1956); three pairs are drawn on the left.
"""

from _c1_kit import inches
from bhb.figlib import figure
from _c1_14 import FATHER, MOTHER, rope, single, w

ALT = ("Two boxes. The left box, independent assortment, shows three pairs giving eight columns of outcomes"
       " like a small tree. The right box, crossing over, shows one chromosome cut and rejoined at two points"
       " into many patterns. A times sign stands between them, and a line beneath says that the two together"
       " give far more than either one.")


@figure("c1-14-combinations", size=(w(0.7), 2.6), alt=ALT)
def combinations(c):
    inches(c, w(0.7), 2.6)
    c.rounded_rect(0.02, 0.42, 2.08, 2.46, 0.07, color="ink", width=0.9)
    c.rounded_rect(2.4, 0.42, 3.54, 2.46, 0.07, color="ink", width=0.9)
    c.text((1.05, 2.3), "Independent assortment", pos="center")
    c.text((2.97, 2.3), "Crossing over", pos="center")
    # Three pairs: at each step the mother's or the father's chromosome.
    xs = [[1.05]]
    for k in range(3):
        xs.append([x + s * 0.94 / 2 ** (k + 1) for x in xs[-1] for s in (-1, 1)])
    ys = (2.12, 1.86, 1.6, 1.34)
    for k in range(3):
        for i, x in enumerate(xs[k + 1]):
            c.segment((xs[k][i // 2], ys[k]), (x, ys[k + 1]), color=(MOTHER, FATHER)[i % 2], width=1.0)
    for i, x in enumerate(xs[3]):
        v = 1.28
        for k, long in enumerate((0.2, 0.15, 0.1)):
            single(c, (x, v - long / 2), long, (MOTHER, FATHER)[(i >> (2 - k)) & 1], dot=False)
            v -= long + 0.03
    c.label((1.05, 0.58), r"2 \times 2 \times 2 = 8", pos="center")
    patterns = (MOTHER, ((0.45, FATHER), (0.55, MOTHER)), ((0.25, MOTHER), (0.4, FATHER), (0.35, MOTHER)),
                ((0.3, FATHER), (0.45, MOTHER), (0.25, FATHER)))
    for x, p in zip((2.61, 2.85, 3.09, 3.33), patterns):
        rope(c, [(x, 2.08), (x, 1.4), (x, 0.76)], 0.11, p)
    c.text((2.97, 0.58), "many patterns", pos="center")
    c.label((2.24, 1.44), r"\times", pos="center")
    c.text((1.78, 0.17), "the two together: far more than either one", pos="center")
