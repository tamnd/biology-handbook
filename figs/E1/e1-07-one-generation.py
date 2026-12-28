"""E1, Chapter 7, fig:e1-07-one-generation. One generation of a cup with ten beads in four panels. The draws are made
up: the filled beads are taken 2, 0, 3 and 1 times, the hollow ones 1, 0, 2, 0, 1 and 0 times."""

from _e1_07 import CODE, FULL, HOLLOW, bead, cup_of, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4
TAKEN = [2, 0, 3, 1, 1, 0, 2, 0, 1, 0]
STEP, R, TOP = 0.215, 0.082, 2.2


def column(c, x, full):
    for k in range(10):
        bead(c, x, TOP - STEP * k, R, FULL if k < full else HOLLOW)


@figure("e1-07-one-generation", size=(w(1), 3.05), panels=4, cols=4, aspect="equal",
        alt="Four panels from left to right. Panel a, the parents: ten beads in a column, four filled ones for red and"
            " six hollow ones for white, with the number 4 of 10. Panel b, the draws: the same column with short lines"
            " to the right, and beside each bead the number of times it was taken: 2, 0, 3, 1 for the filled beads and"
            " 1, 0, 2, 0, 1, 0 for the hollow ones. Panel c, the young: ten beads, six filled and four hollow, with the"
            " number 6 of 10. Panel d, the new cup: a cup with six filled and four hollow beads, and the words draw"
            " again.")
def one_generation(a, b, c, d):
    for p in (a, b, c, d):
        p.view(0, 1.14, -0.05, 2.35)
    column(a, 0.57, 4)
    words(a, 0.57, 0.02, "4 of 10")
    a.caption = "the parents"
    column(b, 0.32, 4)
    for k, n in enumerate(TAKEN):
        y = TOP - STEP * k
        for j in range(n):
            q = y + (j - (n - 1) / 2) * 0.055
            b.segment((0.45, q), (0.72, q), color="accent" if k < 4 else "ink", width=1.0)
        words(b, 0.9, y, str(n), color="ink" if n else "muted")
    b.caption = "the draws"
    column(c, 0.57, 6)
    words(c, 0.57, 0.02, "6 of 10")
    c.caption = "the young"
    cup_of(d, 0.57, 0.95, 6, r=0.092, wide=1.08, high=0.86)
    words(d, 0.57, 0.65, "draw again")
    d.caption = "the new cup"
