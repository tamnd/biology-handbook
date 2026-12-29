"""L1, Chapter 1, fig:l1-01-summary. The chapter in three pictures: a pattern, three studies, four levels."""

import math

from _l1_01 import CODE, LEVELS, pins, plots, road, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-01-summary", size=(w(1), 2.7), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a: two small fields with the same number of dots, one even and one in clumps, with the words"
            " same mean. Panel b: three small drawings, a coast with pins named survey, a road with salt named natural"
            " experiment, and two squares named field experiment. Panel c: a ladder of four steps from bottom to top with"
            " the words conditions, numbers, food web, energy and matter.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(0, 4, 0, 5.3)
    even = [(0.25 + 0.5 * i, 0.25 + 0.5 * j) for i in range(4) for j in range(4)]
    clumps = [(0.5 + 0.13 * math.sqrt(k) * math.cos(2.4 * k), 1.45 + 0.13 * math.sqrt(k) * math.sin(2.4 * k))
              for k in range(9)] + [(1.5 + 0.13 * math.sqrt(k) * math.cos(2.4 * k), 0.5 + 0.13 * math.sqrt(k)
                                     * math.sin(2.4 * k)) for k in range(7)]
    assert len(even) == len(clumps) == 16
    for y, pts in ((3.1, even), (0.75, clumps)):
        slab(a, 1, 3, y, y + 2, tint("plastid", 0.9), width=1.0)
        for q in (1,):
            a.segment((1 + q, y), (1 + q, y + 2), color="muted", width=0.6)
            a.segment((1, y + q), (3, y + q), color="muted", width=0.6)
        for u, v in pts:
            a.circle((1 + u, y + v), 0.07, fill="ink", color=None)
    words(a, 2, 0.35, "same mean")
    a.caption = "the pattern"
    for y, icon, name in ((4.62, pins, "survey"), (2.92, road, "natural experiment"), (1.15, plots, "field experiment")):
        icon(b, 2, y, 1.15)
        words(b, 2, y - 0.74, name)
    b.caption = "three studies"
    for k, name in enumerate(LEVELS):
        slab(c, 0.0, 4.0, 0.25 + 1.22 * k, 1.17 + 1.22 * k, tint("accent", 0.92 - 0.12 * k), width=0.8)
        words(c, 2, 0.71 + 1.22 * k, name)
        if k:
            c.arrow((2, 1.19 + 1.22 * (k - 1)), (2, 1.45 + 1.22 * (k - 1)), color="ink", width=0.9)
    c.caption = "four levels"
