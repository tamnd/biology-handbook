"""E1, Chapter 4, fig:e1-04-summary (summary.md). What each account predicts for three cultures of sixteen cells: a few
scattered changes in each on contact, and none, one or a whole branch when the change came first."""

from _e1_04 import CODE, num, sheet, tree, w, words  # noqa: F401
from bhb.figlib import figure

X = [(1.2, 5.0), (5.3, 9.1), (9.4, 13.2)]


@figure("e1-04-summary", size=(w(1), 7.6 / 2.54), aspect="equal",
        alt="Two rows, each with three family trees of cells side by side, sixteen cells at the foot of each tree. The"
            " upper row is headed if contact made the change, and marked with a cross: all branches are open until the"
            " last line, where one or two filled cells stand at scattered places, with the counts 1, 2 and 1. The"
            " lower row is headed if the change came first, and marked with a tick: one tree has no filled cell, one"
            " has a single filled cell, and one has a whole filled branch in the accent colour, with the counts 0, 1"
            " and 8.")
def summary(c):
    sheet(c, 13.4, 7.6)
    rows = ((7.35, "if contact made the change", [dict(last=(5,)), dict(last=(2, 11)), dict(last=(13,))], (1, 2, 1)),
            (3.45, "if the change came first", [{}, dict(born=(4, 9)), dict(born=(1, 1))], (0, 1, 8)))
    for top, title, trees, counts in rows:
        words(c, 1.2, top, title, pos="right")
        for (x0, x1), kw, n in zip(X, trees, counts, strict=True):
            tree(c, x0, x1, top - 0.4, top - 2.5, 4, r=0.095, **kw)
            num(c, (x0 + x1) / 2, top - 2.92, n)
    y = 7.35 - 1.5
    c.segment((0.25, y - 0.25), (0.75, y + 0.25), color="ink", width=2.0)
    c.segment((0.25, y + 0.25), (0.75, y - 0.25), color="ink", width=2.0)
    y = 3.45 - 1.5
    c.polyline([(0.2, y), (0.42, y - 0.25), (0.85, y + 0.3)], color="accent", width=2.2)
