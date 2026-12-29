"""F11, Chapter 15, fig:price-of-a-report. What 105 people said who had reported misconduct in science
[@lubalin1995]."""

from _f11_15 import CODE, mid, w, walker, words  # noqa: F401
from bhb.figlib import figure

GROUPS = [(21, "none", 0.85), (19, "one", 0.65), (10, "two", 0.5), (8, "3 to 5", 0.35), (10, "6 or more", 0.15)]
SILENT = 37
S, DX, DY = 0.33, 0.155, 0.29           # size of a person, and the steps to the next
BASE = 1.02


def crowd(c, x0, n, wide, **kw):
    for k in range(n):
        walker(c, x0 + DX * (k % wide), BASE + DY * (k // wide), S, **kw)


@figure("f11-15-price-of-a-report", size=(w(1), 3.1), aspect="equal",
        alt="105 small figures of people in groups, by the number of bad effects on their work: none, 21; "
            "one, 19; two, 10; three to five, 8; six or more, 10; and 37 pale dashed figures: no answer. A "
            "bracket reads: 47 of the 68 who answered. Below: 13 of the 68 lost their position.")
def price(c):
    words(c, 0.02, 2.98, "bad effects on the work of 105 people who had reported misconduct")
    x = 0.2
    edges = []
    for n, name, cloth in GROUPS:
        crowd(c, x, n, 4, cloth=cloth)
        m = x + 1.5 * DX
        mid(c, m, 0.9, str(n))
        mid(c, m, 0.73, name)
        edges.append(m)
        x += 4 * DX + 0.155
    x += 0.07
    crowd(c, x, SILENT, 7, pale=True)
    mid(c, x + 3 * DX, 0.9, str(SILENT))
    mid(c, x + 3 * DX, 0.73, "no answer")
    c.brace((edges[4] + 0.32, 0.58), (edges[1] - 0.32, 0.58), "47 of the 68 who answered", math=False)
    mid(c, (edges[1] + edges[4]) / 2, 0.08, "13 of the 68 lost their position")
