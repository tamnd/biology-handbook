"""L1, Chapter 17, fig:l1-17-caterpillars. Caterpillars under street lamps (Boyes and co-workers, 2021): a drawing of
the comparison, and the numbers in the lit stretch for each 100 in the unlit stretch."""

import random

from _l1_17 import ASPHALT, CODE, GLOW, GREEN, NIGHT, bars, box, caterpillar, cone, hedge, lamp, tint, w, words  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.95
G = 0.62
ROWS = [("unlit", 100, "white", "ink"), ("hedge, LED lamps", 48, "accent", "ink"), ("hedge, sodium lamps", 59, "accent", "ink"),
        ("grass, LED lamps", 57, "accent", "ink"), ("grass, high-pressure sodium", 76, tint("accent", 0.7), "ink"), ("grass, low-pressure sodium", 89, tint("accent", 0.7), "ink")]
LIT = [(0.32, 0.86), (0.72, 1.12), (0.98, 0.80), (0.42, 1.22), (1.14, 1.16)]
DARK = [(1.62, 0.82), (1.95, 0.98), (2.32, 0.80), (1.60, 1.18), (1.93, 1.24), (2.27, 1.16), (2.55, 1.00), (2.50, 1.27), (1.66, 1.00)]


@figure("l1-17-caterpillars", size=(W, H), aspect="equal",
        alt="Left, a hedge of which one half stands in the light of a lamp with five caterpillars, and the other half is dark with nine. Right, bars of caterpillars for each 100 in the unlit"
            " stretch: unlit 100, hedge LED 48, hedge sodium 59, grass LED 57, grass high-pressure sodium 76, grass low-pressure sodium 89.")
def caterpillars(c):
    c.view(0, W, 0, H)
    box(c, 0, 2.80, G, 2.72, NIGHT, edge=None)
    box(c, 0, 2.80, 0.42, G, ASPHALT, edge=None)
    cone(c, 0.74, 2.24, G, 0.64)
    hedge(c, 0.10, 1.38, G, 0.78, seed=2, fill=tint("plastid", 0.62))
    hedge(c, 1.38, 2.70, G, 0.78, seed=4, fill=tint("plastid", 0.30))
    lamp(c, 0.14, 0.50, 1.82, arm=0.60, width=2.0)
    r = random.Random(3)
    for x, y in LIT + DARK:
        caterpillar(c, x, y, 0.25, r.choice((0, 15, -20, 170, 190)))
    words(c, 0.74, 0.27, "lit: 5")
    words(c, 2.04, 0.27, "unlit: 9")
    bars(c, 3.14, 4.92, 2.50, ROWS, 100, thick=0.15, step=0.425)
