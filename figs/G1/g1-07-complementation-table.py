"""G1, Chapter 7, fig:complementation-table. A worked complementation table for six mutants (an illustration, not real

data). Every pair was tested in trans and scored plus for complement or minus for fail. The rows and columns are
ordered so the two blocks of minus signs sit together: m1, m3 and m5 fail among themselves, and m2, m4 and m6 fail
among themselves, while every pair across the two blocks complements. Six mutants, two complementation groups, two
genes.
"""

from _g1_07 import CODE, w  # noqa: F401
from bhb.figlib import figure

ORDER = ["m1", "m3", "m5", "m2", "m4", "m6"]
CELL = 0.5
X0, Y1 = 1.4, 4.2   # left edge of the grid, top edge of the grid


def group(k):
    return "A" if k < 3 else "B"


@figure("g1-07-complementation-table", size=(w(0.72), 3.3), aspect="auto",
        alt="A six by six grid, with mutants m1 to m6 labelling the rows and the same mutants labelling the columns."
            " Each cell holds a plus or a minus. The diagonal is all minus. The cells for the pairs among m1, m3 and"
            " m5 are minus; the cells for the pairs among m2, m4 and m6 are minus; every cell between the first set"
            " and the second set is plus. A key reads minus is fail to complement, same gene; plus is complement,"
            " different genes. The rows and columns have been grouped so the two blocks of minus signs sit together,"
            " and two braces on the right mark group A, from m1, m3 and m5, and group B, from m2, m4 and m6.")
def complementation_table(c):
    for k in range(7):
        c.segment((X0 + k * CELL, Y1 - 6 * CELL), (X0 + k * CELL, Y1), color="muted", width=0.8)
        c.segment((X0, Y1 - k * CELL), (X0 + 6 * CELL, Y1 - k * CELL), color="muted", width=0.8)
    for j, name in enumerate(ORDER):
        c.text((X0 + (j + 0.5) * CELL, Y1 + 0.22), name, pos="center", size="footnotesize")
    for i, name in enumerate(ORDER):
        c.text((X0 - 0.28, Y1 - (i + 0.5) * CELL), name, pos="center", size="footnotesize")
    for i in range(6):
        for j in range(6):
            mark = "$-$" if group(i) == group(j) else "$+$"
            c.text((X0 + (j + 0.5) * CELL, Y1 - (i + 0.5) * CELL), mark, pos="center", size="footnotesize")

    xb = X0 + 6 * CELL + 0.25
    c.brace((xb, Y1), (xb, Y1 - 3 * CELL), "group A", math=False, size="footnotesize")
    c.brace((xb, Y1 - 3 * CELL), (xb, Y1 - 6 * CELL), "group B", math=False, size="footnotesize")

    c.text((X0, 0.65), "minus: fail to complement, same gene", pos="right", size="footnotesize", color="mutedtext")
    c.text((X0, 0.25), "plus: complement, different genes", pos="right", size="footnotesize", color="mutedtext")
