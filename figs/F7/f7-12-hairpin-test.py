"""F7, Chapter 12, fig:f7-12-hairpin-test. Small RNAs against MELK in cells with and without the gene of MELK."""

from _f7_12 import CODE, dish, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure(
    "f7-12-hairpin-test",
    size=(5.29, 3.5),
    alt=(
        "Four drawn dishes in two rows. Above, cells with MELK: with a small RNA that fits nothing the dish is "
        "full, with one against MELK it is sparse. Below, cells without the gene of MELK: with the RNA that fits "
        "nothing the dish is full, and with the RNA against MELK it is sparse too. A note says: no target here, "
        "so the slowing has another cause."
    ))
def hairpin_test(c):
    inch(c)
    lines(c, (1.75, 1.1), "RNA that fits|nothing")
    lines(c, (3.2, 1.1), "RNA against|MELK")
    for r, words in enumerate(("cells with|MELK", "cells without|its gene")):
        y = 0.35 - 1.28 * r
        lines(c, (0.0, y), words, pos="right", align="left", gap=0)
        for k, n in enumerate((58, 13)):
            dish(c, 1.75 + 1.45 * k, y, 0.58, n, 3 + r + 7 * k, dot=0.042)
    y = -0.93
    c.segment((3.84, y), (4.05, y), color="series2", width=1.2)
    lines(c, (4.08, y), "no target here:|another cause", pos="right", align="left", gap=0, color="series2")
