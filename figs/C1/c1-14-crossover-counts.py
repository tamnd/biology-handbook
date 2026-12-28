"""C1, Chapter 14, fig:crossover-counts. The mean number of crossovers per meiosis in sperm cells and egg cells.

Our own bar chart of counts from gruhn2013 (human testis and fetal ovary): sperm 49.09 (standard error 0.07), egg
69.25 (standard error 0.29). The egg cell makes about 1.4 times as many crossovers as the sperm cell. The accent
marks the egg bar, the one value the reader must find.
"""

from _c1_kit import plot_in
from bhb.figlib import figure, tint
from _c1_14 import w

ALT = ("A simple bar chart with two bars. The left bar, labelled sperm, reaches about 49. The right bar,"
       " labelled egg, reaches about 69. The standard errors, 0.07 and 0.29, are too small to draw.")

SPERM, SPERM_SE = 49.09, 0.07     # gruhn2013, mean crossovers per meiosis in human sperm cells
EGG, EGG_SE = 69.25, 0.29         # gruhn2013, mean crossovers per meiosis in human egg cells
assert SPERM == 49.09 and EGG == 69.25
assert round(EGG / SPERM, 1) == 1.4


@figure("c1-14-crossover-counts", size=(w(0.6), 2.9), alt=ALT)
def crossover_counts(c):
    f = plot_in(c, w(0.6), 2.9, (0, 2), (0, 80), "", "crossovers per meiosis", left=0.36, foot=0.3, xticks=[], yticks=[0, 20, 40, 60, 80])
    for x, val, col, name in ((0.55, SPERM, "muted", "sperm"), (1.45, EGG, "accent", "egg")):
        (u, v), (_, foot) = f(x, val), f(x, 0)
        c.polygon([(u - 0.4, foot), (u + 0.4, foot), (u + 0.4, v), (u - 0.4, v)], fill=tint(col, 0.45), color=col, width=1.0)
        c.text((u, foot), name, pos="below")
        c.label((u, v + 0.06), f"{val:.2f}", pos="above")
