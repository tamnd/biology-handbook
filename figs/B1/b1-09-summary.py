"""B1, Chapter 9, fig:b1-09-summary (summary.md). How a cell gets its genes: from its mother cell, and by three other ways."""

import numpy as np

from _b1_09 import GREY, cell, circle_dna, head, ladder, loop, phage, ring, say, turn, w
from bhb.figlib import figure

W, H = w(1), 3.0


@figure("b1-09-summary", size=(W, H), aspect="equal",
        alt="A large cell in the middle with a blue loop of DNA that has three thick red stretches. An arrow from a mother cell above reaches it, with the words from the mother "
            "cell. Three arrows from the sides and from below carry red DNA: a free piece at the left, a phage at the right, and a neighbour cell with a small red ring "
            "below. The words are free DNA, by a phage, and by touch.")
def summary(c):
    c.view(0, W, 0, H)
    x, y = W / 2, 1.52
    cell(c, x, y, 1.75, 0.82)
    p = ring(x, y, 0.66, 0.27, lobes=11)
    loop(c, p)
    for i in (100, 196, 318):
        c.path(p[i:i + 26], color="accent", width=3.2)
    cell(c, x, 2.70, 0.92, 0.44)
    loop(c, ring(x, 2.70, 0.32, 0.12, lobes=9), width=0.9)
    c.arrow((x, 2.44), (x, 1.98), color="dna", width=2.0)
    say(c, x + 0.10, 2.22, "from the mother cell", pos="right")
    ladder(c, (0.28, 1.62), (0.86, 1.48), rungs=9, gap=0.07)
    c.arrow((0.98, 1.52), (x - 0.92, 1.52), color="accent", width=1.8)
    say(c, 0.62, 1.86, "free DNA")
    phage(c, W - 0.62, 1.60, 0.72, load="accent")
    c.arrow((W - 0.96, 1.52), (x + 0.92, 1.52), color="accent", width=1.8)
    say(c, W - 0.62, 2.05, "by a phage")
    cell(c, x, 0.42, 1.10, 0.46)
    loop(c, ring(x - 0.18, 0.42, 0.22, 0.12, lobes=8), width=0.9)
    circle_dna(c, x + 0.27, 0.42, 0.105)
    c.arrow((x + 0.27, 0.68), (x + 0.27, 1.08), color="accent", width=1.8)
    say(c, x + 0.40, 0.88, "by touch", pos="right")
