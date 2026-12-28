"""E1, Chapter 12, fig:e1-12-dodd (04-flies-on-two-foods.md). Mating counts and isolation indices of Dodd 1989
(refs/dodd1989.yaml)."""

import math

from _e1_12 import CODE, FAINT, GREY, box, w, words  # noqa: F401
from bhb.figlib import figure

TABLES = [("different food", ("starch", "maltose"), ((22, 9), (8, 20))),
          ("same food", ("starch 1", "starch 2"), ((18, 15), (12, 15)))]
RANGES = [("different food", 0.18, 0.33, 0.49), ("both starch", -0.06, 0.05, 0.15), ("both maltose", -0.21, -0.01, 0.18)]


@figure("e1-12-dodd", size=(w(1), 3.3), panels=2, aspect="equal", share=False, ratios=(1, 1.22),
        alt="Two panels. Panel a: two tables of four squares each, with the area of a filled circle in each square for"
            " the number of matings. In the upper table, starch and maltose flies, the circles on the diagonal are"
            " large, 22 and 20, and the other two are small, 9 and 8. In the lower table, two cages of starch flies, the"
            " four circles are nearly the same, 18, 15, 12 and 15. Panel b: a scale of the isolation index from minus"
            " 0.3 to 0.6. A bar for pairs of cages with different food runs from 0.18 to 0.49 with a mark at 0.33. A bar"
            " for two starch cages runs from minus 0.06 to 0.15 with a mark at 0.05. A bar for two maltose cages runs"
            " from minus 0.21 to 0.18 with a mark at minus 0.01. A line marks 0, no preference.")
def dodd(a, b):
    a.view(0, 5.9, 0, 7.4)
    for top, (name, kinds, counts) in zip((7.2, 3.3), TABLES):
        words(a, 3.75, top - 0.05, name)
        words(a, 1.65, top - 0.5, "females", pos="left")
        for j, k in enumerate(kinds):
            words(a, 2.55 + 1.75 * j, top - 0.5, k)
        for i, k in enumerate(kinds):
            y = top - 1.38 - 1.24 * i
            words(a, 1.65, y, k, pos="left")
            for j in range(2):
                x = 2.55 + 1.75 * j
                box(a, x - 0.875, y - 0.62, x + 0.875, y + 0.62, edge="muted", width=0.6)
                n = counts[i][j]
                a.circle((x - 0.25, y), 0.115 * math.sqrt(n), fill=FAINT if i != j else "accent", color="ink", width=0.7)
                words(a, x + 0.6, y, str(n))
    a.caption = "matings in two boxes"
    b.view(0, 7.2, 0, 7.4)

    def x(v):
        return 0.35 + (v + 0.3) * 6.5 / 0.9
    b.segment((x(0), 0.95), (x(0), 6.75), color="muted", width=0.8, dash="dashed")
    words(b, x(0), 7.05, "no preference")
    for k, (name, lo, mid, hi) in enumerate(RANGES):
        y = 5.3 - 1.75 * k
        box(b, x(lo), y - 0.2, x(hi), y + 0.2, fill="accent" if k == 0 else FAINT)
        b.segment((x(mid), y - 0.36), (x(mid), y + 0.36), color="ink", width=2.0)
        words(b, x(hi) + 0.15 if k else x(lo), y + (0 if k else 0.66), name, pos="right")
    b.segment((x(-0.3), 0.95), (x(0.6), 0.95), color="ink", width=0.9)
    for v, s in ((-0.2, "-0.2"), (0, "0"), (0.2, "0.2"), (0.4, "0.4"), (0.6, "0.6")):
        b.segment((x(v), 0.95), (x(v), 0.84), color="ink", width=0.8)
        words(b, x(v), 0.56, f"${s}$")
    words(b, x(0.15), 0.1, "isolation index")
    b.caption = "all pairs of cages"
