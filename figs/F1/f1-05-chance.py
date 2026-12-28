"""F1, Chapter 5, fig:chance. Two fields of cells side by side. On the left an average of one copy each, a ragged
field with some cells empty and some with two or three. On the right a large average, where every cell looks the
same. A small count scatters from cell to cell; a large count looks uniform.
"""

import random

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

COLS, ROWS = 4, 4
CELL = 0.62
GAP = 0.12
# counts for the left field, an average of one copy, six of sixteen empty
LEFT_COUNTS = [0, 1, 0, 2, 1, 0, 1, 3, 0, 2, 1, 0, 3, 0, 1, 1]


def dot_spots(n, seed):
    rng = random.Random(seed)
    half = CELL / 2 - 0.1
    return [(rng.uniform(-half, half), rng.uniform(-half, half)) for _ in range(n)]


def field(c, x0, y0, counts, title):
    for i in range(COLS * ROWS):
        col, row = i % COLS, i // COLS
        cx = x0 + col * (CELL + GAP) + CELL / 2
        cy = y0 + row * (CELL + GAP) + CELL / 2
        empty = counts[i] == 0
        c.rounded_rect(cx - CELL / 2, cy - CELL / 2, cx + CELL / 2, cy + CELL / 2, 0.06,
                       color="muted", width=0.7, fill=tint("ink", 0.97) if empty else tint("accent", 0.9))
        for dx, dy in dot_spots(counts[i], i):
            c.point((cx + dx, cy + dy), color="ink", r=1.4)
    xmid = x0 + (COLS * (CELL + GAP) - GAP) / 2
    c.text((xmid, y0 - 0.1), title, pos="below", size="footnotesize")


@figure("f1-05-chance", size=(w(0.85), 3.0), aspect="equal",
        alt="Two fields of cells side by side, each a grid of sixteen small rounded boxes standing for cells,"
            " with dots inside for molecules. On the left, an average of one copy each: the boxes differ, some"
            " empty, some with one dot, a few with two or three, so the field looks ragged. A label reads"
            " average one copy, about a third empty. On the right, a large average: every box holds a dense,"
            " near-equal spray of dots, so the field looks uniform. A label reads large average, every cell"
            " alike. The picture shows that a small count scatters from cell to cell while a large count looks"
            " the same everywhere.")
def chance(c):
    y0 = 0.9
    field(c, 0.2, y0, LEFT_COUNTS, "average one copy")
    c.text((0.2 + (COLS * (CELL + GAP) - GAP) / 2, y0 - 0.35), "about a third empty",
           pos="below", size="footnotesize", color="mutedtext")

    x_right = 0.2 + COLS * (CELL + GAP) + 0.5
    big = [11 + (i % 3) for i in range(COLS * ROWS)]
    field(c, x_right, y0, big, "large average")
    c.text((x_right + (COLS * (CELL + GAP) - GAP) / 2, y0 - 0.35), "every cell alike",
           pos="below", size="footnotesize", color="mutedtext")
