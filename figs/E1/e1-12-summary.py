"""E1, Chapter 12, fig:e1-12-summary (summary.md). The chapter in three pictures. Not to scale."""

from _e1_12 import CODE, FAINT, GREY, PALE, WARM, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure


@figure("e1-12-summary", size=(w(1), 9.0 / 2.54), aspect="equal",
        alt="Three pictures in two rows. Picture a, barriers in a row: a broad band that becomes thinner at each of four"
            " fences, named place, partner, pollen and hybrid. Picture b, where barriers come from: one circle that"
            " splits into two circles of different shade, with three short lines beside it: selection, chance, doubled"
            " chromosomes. Picture c, meeting again: two circles with a narrow belt between them, two circles that have"
            " become one, and two circles with a wall between them, with the words a belt stays, one again, stronger"
            " barrier.")
def summary(c):
    sheet(c, 13.4, 9.0)
    words(c, 0.05, 8.75, "(a) barriers in a row", pos="right")
    y = 6.75
    xs, hs = (0.6, 3.6, 6.6, 9.6, 12.8), (1.5, 0.9, 0.42, 0.16, 0.05)
    words(c, 0.05, 7.95 - 0.02, "mixing", pos="right")
    for k in range(5):
        x1 = xs[k + 1] if k < 4 else None
        if x1 is None:
            continue
        box(c, xs[k], y - hs[k] / 2, x1, y + hs[k] / 2, fill=WARM, edge=None)
    c.arrow((12.75, y), (13.3, y), color="accent", width=1.0)
    for k, name in enumerate(("place", "partner", "pollen", "hybrid")):
        x = xs[k + 1] if k < 3 else 12.1
        box(c, x - 0.09, y - 1.0, x + 0.09, y + 1.0, fill="ink", edge="ink")
        words(c, x, y - 1.32, name)
    c.segment((0, 4.95), (13.4, 4.95), color="light", width=0.8)
    c.segment((6.5, 0), (6.5, 4.95), color="light", width=0.8)
    words(c, 0.05, 4.6, "(b) where barriers come from", pos="right")
    c.circle((0.75, 2.0), 0.62, fill=PALE, width=0.9)
    for s, f in ((1, WARM), (-1, GREY)):
        c.arrow((1.42, 2.0 + 0.2 * s), (2.1, 2.0 + 0.75 * s), color="ink", width=1.1)
        c.circle((2.65, 2.0 + 0.98 * s), 0.56, fill=f, width=0.9)
    for k, s in enumerate(("selection", "chance", "doubled", "chromosomes")):
        words(c, 3.6, (3.1, 2.35, 1.6, 1.18)[k], s, pos="right")
    words(c, 6.7, 4.6, "(c) meeting again", pos="right")
    for y, name in ((3.6, "a belt stays"), (2.15, "one again"), (0.7, "stronger barrier")):
        words(c, 9.75, y, name, pos="right")
    c.circle((7.45, 3.6), 0.52, fill=WARM, width=0.8)
    c.circle((8.79, 3.6), 0.52, fill=GREY, width=0.8)
    box(c, 8.02, 3.05, 8.22, 4.15, fill="muted", edge=None)
    c.circle((8.12, 2.15), 0.6, fill="muted", width=0.8)
    c.circle((7.3, 0.7), 0.52, fill=WARM, width=0.8)
    c.circle((8.94, 0.7), 0.52, fill=GREY, width=0.8)
    c.segment((8.12, 0.12), (8.12, 1.28), color="ink", width=3.0)
