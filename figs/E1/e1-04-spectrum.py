"""E1, Chapter 4, fig:e1-04-spectrum (06-what-random-means.md). The six kinds of base-pair change among 233 mutations in
Escherichia coli (lee2012), against six equal kinds."""

from _e1_04 import CODE, GREY, bar, num, sheet, w, words  # noqa: F401
from bhb.figlib import figure

CASES = [("G:C", "A:T", 82), ("A:T", "G:C", 49), ("A:T", "C:G", 38), ("G:C", "T:A", 30), ("A:T", "T:A", 17),
         ("G:C", "C:G", 17)]
X0, X1, Y0, Y1 = 1.0, 12.6, 1.3, 5.6


def y(v):
    return Y0 + (Y1 - Y0) * v / 90


@figure("e1-04-spectrum", size=(w(0.95), 6.4 / 2.54), aspect="equal",
        alt="A bar chart of six kinds of base-pair change with the number of cases. From left to right: G:C to A:T 82,"
            " A:T to G:C 49, A:T to C:G 38, G:C to T:A 30, A:T to T:A 17, G:C to C:G 17. A dashed line at 39 marks the"
            " height that all bars would have if the kinds were equally frequent. The first bar stands far above the"
            " line and the last two far below it.")
def spectrum(c):
    sheet(c, w(0.95) * 2.54, 6.4)
    words(c, 0.0, 6.1, "cases", pos="right")
    c.segment((X0, Y0), (X1, Y0), color="ink", width=1.0)
    c.segment((X0, Y0), (X0, y(88)), color="ink", width=1.0)
    for v in (0, 20, 40, 60, 80):
        c.tick((X0, y(v)), (1, 0))
        num(c, X0 - 0.1, y(v), v, pos="left")
    step = (X1 - X0) / 6
    mean = sum(n for *_, n in CASES) / 6
    gap = X0 + step * 3.5  # the line leaves room for the number of the fourth bar
    c.segment((X0, y(mean)), (gap - 0.35, y(mean)), color="ink", width=0.9, dash="dashed")
    c.segment((gap + 0.35, y(mean)), (X1, y(mean)), color="ink", width=0.9, dash="dashed")
    for i, (a, b, n) in enumerate(CASES):
        x = X0 + step * (i + 0.5)
        bar(c, x, y(0), y(n), 1.1, fill="accent" if i < 2 else GREY)
        num(c, x, y(n) + (0.18 if n == 38 else 0.03), n, pos="above")
        words(c, x, 0.95, a)
        c.arrow((x - 0.28, 0.62), (x + 0.28, 0.62), color="ink", width=0.8)
        words(c, x, 0.28, b)
    words(c, X1, y(mean) + 0.28, "if all six were equal", pos="left")
