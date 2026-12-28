"""E1, Chapter 11, fig:e1-11-units (07-groups-and-new-units.md). Two ways to a group of cells: loose cells come together,
or cells stay together after they divide. Not to scale."""

import math

from _e1_11 import CODE, FAINT, WARM, sheet, w, words  # noqa: F401
from bhb.figlib import figure

DARK = "accent"


def cell(c, x, y, r=0.15, dark=False, fill=None):
    c.circle((x, y), r, fill=fill or (DARK if dark else "white"), width=0.8)


@figure("e1-11-units", size=(w(1), 8.9 / 2.54), aspect="equal",
        alt="Two rows. Upper row, coming together: scattered cells of two kinds, white and dark; then a mound with both"
            " kinds; then a stalk made mostly of white cells with a ball of spores that are mostly dark. Lower row,"
            " staying together: one cell; then a cluster of eight like cells; then a larger body with a few cells marked"
            " as egg cells, and an arrow from one egg cell back to a single cell.")
def units(c):
    sheet(c, 13.4, 8.9)
    words(c, 0.0, 8.55, "coming together", pos="right")
    c.segment((0, 4.35), (13.4, 4.35), color="light", width=1.0)
    loose = [(0.5, 6.0), (1.1, 7.2), (1.5, 6.2), (0.8, 5.45), (2.1, 7.4), (2.3, 5.6), (2.8, 6.6), (3.3, 7.3), (3.2, 5.9),
             (1.9, 6.75), (0.35, 6.75), (2.75, 5.3)]
    for k, (x, y) in enumerate(loose):
        cell(c, x, y, 0.17, dark=k % 3 == 1)
    c.arrow((3.95, 6.35), (5.15, 6.35), width=1.4)
    # the mound: rows of cells, one in three dark
    k = 0
    for row, n in enumerate((8, 7, 6, 4, 2)):
        for i in range(n):
            cell(c, 7.0 + (i - (n - 1) / 2) * 0.33, 5.45 + 0.29 * row, 0.165, dark=k % 3 == 1)
            k += 1
    c.arrow((8.85, 6.35), (10.05, 6.35), width=1.4)
    for i in range(7):
        for s in (-1, 1):
            cell(c, 11.6 + s * 0.15, 5.42 + 0.285 * i, 0.15, dark=(i, s) == (3, 1))
    white = {4, 9, 13}
    for i in range(19):
        q, t = 0.64 * math.sqrt((i + 0.5) / 19), 2.39996 * i
        cell(c, 11.6 + q * math.cos(t), 7.88 + q * math.sin(t), 0.145, dark=i not in white)
    words(c, 11.95, 6.2, "stalk", pos="right")
    words(c, 12.45, 7.88, "spores", pos="right")
    for x, name in ((1.8, "two kinds of cells"), (7.0, "a mound"), (11.6, "a stalk with spores")):
        words(c, x, 4.8, name)

    words(c, 0.0, 3.95, "staying together", pos="right")
    cell(c, 1.8, 2.35, 0.24, fill=WARM)
    c.arrow((2.6, 2.35), (5.15, 2.35), width=1.4)
    for x, y in ((0, 0), (0.36, 0), (-0.36, 0), (0.18, 0.31), (-0.18, 0.31), (0.18, -0.31), (-0.18, -0.31), (0, 0.62)):
        cell(c, 7.0 + x, 2.25 + y, 0.18, fill=WARM)
    c.arrow((8.1, 2.35), (9.75, 2.35), width=1.4)
    eggs = {(0, 2), (0, 3)}
    for row in range(5):
        n = (6, 7, 8, 7, 6)[row]
        for i in range(n):
            x, y = 11.6 + (i - (n - 1) / 2) * 0.33, 1.7 + 0.29 * row
            egg = (row, i) in eggs
            cell(c, x, y, 0.165, fill="white" if egg else WARM)
            if egg:
                c.point((x, y), r=1.4)
    words(c, 1.8, 1.75, "one cell")
    words(c, 7.0, 1.4, "a cluster")
    words(c, 11.75, 3.4, "a body with egg cells")
    c.path([(11.435, 1.53), (11.435, 0.45), (1.8, 0.45)], width=1.1)
    c.arrow((1.8, 0.45), (1.8, 1.42), width=1.1)
    words(c, 6.5, 0.75, "the next generation starts from one cell")
