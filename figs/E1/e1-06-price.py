"""E1, Chapter 6, fig:e1-06-price (07-prices-equation.md). Four parents and their eight young, and the two parts of the
change of the mean. Made-up numbers."""

from _e1_06 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure

Z, W, D = [2, 4, 6, 8], [0, 2, 2, 4], [0, 0, -1, -1]


@figure("e1-06-price", size=(w(1), 6.6 / 2.54), aspect="equal",
        alt="Two panels. Panel a: a scale of spots from 2 to 8 with four parents in the upper row at 2, 4, 6 and 8, and"
            " lines from each parent to the mean of its young in the lower row: no young for the first, 2 young at 4, 2"
            " young at 5, 4 young at 7. Panel b: three arrows on a scale of the mean: from 5 up to 6.5, labelled"
            " selection plus 1.5; from 6.5 down to 5.75, labelled passing on minus 0.75; and the total from 5 to 5.75,"
            " labelled plus 0.75.")
def price(c):
    zm, wm = sum(Z) / 4, sum(W) / 4
    cov = sum((w_ - wm) * (z - zm) for w_, z in zip(W, Z)) / 4
    sel, on = cov / wm, sum(w_ * d for w_, d in zip(W, D)) / 4 / wm
    young = sum(w_ * (z + d) for w_, z, d in zip(W, Z, D)) / sum(W)
    assert (zm, sel, on, young) == (5, 1.5, -0.75, 5.75) and abs(zm + sel + on - young) < 1e-9
    sheet(c, 13.4, 6.6)
    words(c, 0.0, 6.25, "(a) four parents and their young", pos="right")

    def x(z):
        return 0.75 + 0.78 * (z - 1.5)

    c.segment((x(1.5), 1.35), (x(8.6), 1.35), width=0.9)
    for z in range(2, 9):
        c.tick((x(z), 1.35), (0, 1))
        c.label((x(z), 1.35), str(z), pos="below", size="footnotesize", gap=2.6, tick=True)
    words(c, x(5), 0.5, "number of spots")
    words(c, 0.0, 5.55, "parents", pos="right")
    words(c, 0.0, 3.1, "young", pos="right")
    for z, n, d in zip(Z, W, D):
        if n:
            c.segment((x(z), 4.72), (x(z + d), 2.65), color="muted", width=0.9)
        c.circle((x(z), 4.9), 0.2, fill="accent" if n else "white", color="accent", width=1.1)
        for k in range(n):
            c.circle((x(z + d) + 0.2 * (k % 2 - 0.5) * (1.1 if n > 1 else 0), 2.45 - 0.24 * (k // 2)), 0.09,
                     fill="ink", width=0.5)
    c.segment((7.0, 0.3), (7.0, 6.4), color="light", width=1.0)
    words(c, 7.25, 6.25, "(b) the change of the mean", pos="right")

    def m(v):
        return 7.9 + 2.55 * (v - 5)

    c.segment((m(4.85), 1.35), (m(6.95), 1.35), width=0.9)
    for v, t in ((5, "5"), (5.5, "5.5"), (6, "6"), (6.5, "6.5")):
        c.tick((m(v), 1.35), (0, 1))
        c.label((m(v), 1.35), t, pos="below", size="footnotesize", gap=2.6, tick=True)
    words(c, m(5.85), 0.5, "mean number of spots")
    for v, top in ((5, 5.1), (6.5, 5.1), (5.75, 2.1)):
        c.segment((m(v), 1.35), (m(v), top), color="light", width=0.9)
    c.segment((m(5.75), 2.85), (m(5.75), 3.6), color="light", width=0.9)
    c.arrow((m(5), 4.85), (m(6.5), 4.85), color="accent", width=2.0)
    words(c, m(5.75), 5.2, "selection, $+1.5$", color="accent")
    c.arrow((m(6.5), 3.6), (m(5.75), 3.6), color="ink", width=2.0)
    words(c, m(6.5) - 0.05, 3.95, "passing on, $-0.75$", pos="left")
    c.arrow((m(5), 2.15), (m(5.75), 2.15), color="ink", width=2.0)
    words(c, m(5) + 0.05, 2.5, "together, $+0.75$", pos="right")
