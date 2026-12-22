"""C1, Chapter 14, fig:crossover-counts. The mean number of crossovers per meiosis in sperm cells and egg cells.

Our own bar chart of counts from gruhn2013 (human testis and fetal ovary): sperm 49.09 (standard error 0.07), egg
69.25 (standard error 0.29). The egg cell makes about 1.4 times as many crossovers as the sperm cell. The accent
marks the egg bar, the one value the reader must find.
"""

from _c1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A simple bar chart with two bars. The left bar, labelled sperm, reaches about 49. The right bar, labelled"
       " egg, reaches about 69. A note gives the small error on each.")

SPERM, SPERM_SE = 49.09, 0.07     # gruhn2013, mean crossovers per meiosis in human sperm cells
EGG, EGG_SE = 69.25, 0.29         # gruhn2013, mean crossovers per meiosis in human egg cells
assert SPERM == 49.09 and EGG == 69.25
assert round(EGG / SPERM, 1) == 1.4

SCALE = 7.0 / 80.0                 # units per crossover, so the axis runs 0 to 80


@figure("c1-14-crossover-counts", size=(w(0.6), 3.0), alt=ALT)
def crossover_counts(c):
    c.segment((0, 0), (0, 7.3), color="ink", width=1.0)
    c.segment((0, 0), (5.2, 0), color="ink", width=1.0)
    for v in (0, 20, 40, 60, 80):
        y = v * SCALE
        c.segment((-0.12, y), (0, y), color="ink", width=1.0)
        c.label((-0.3, y), str(v), pos="left", tick=True)
    c.text((2.6, 8.2), "crossovers per meiosis", pos="above")

    for x, val, se, col, name in [(1.6, SPERM, SPERM_SE, "muted", "sperm"),
                                  (3.6, EGG, EGG_SE, "accent", "egg")]:
        top = val * SCALE
        c.rounded_rect(x - 0.7, 0, x + 0.7, top, 0.0, fill=col, color=col, width=1.0)
        c.segment((x, top - se * SCALE), (x, top + se * SCALE), color="ink", width=1.0)
        c.text((x, -0.1), name, pos="below")
        c.label((x, top + 0.3), f"{val:.2f}", pos="above")
    c.text((2.6, -1.0), "egg about 1.4 times sperm", pos="below", color="accent")
