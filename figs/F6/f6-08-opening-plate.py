"""F6, Chapter 8, fig:f6-08-opening-plate (index.md). Phage lambda on the wall of its host, and the first letters of its file."""

import numpy as np

from _f6_08 import code, genome, lead, paper, phage, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
ACROSS, ROWS = 24, 12


@figure("f6-08-opening-plate", size=(W, H), aspect="equal",
        alt="On the left stands a particle of phage lambda on the wall of a bacterium. It has a head with flat faces, cut open to show the DNA wound inside, and a long thin tail that ends in a tip. From the head a thread of DNA leads "
            "to the right, where it becomes a sheet of paper with rows of the letters A, C, G and T. The first line of the sheet starts with the sign greater than and the word lambda.")
def plate(c):
    c.view(0, W, 0, H)
    # the wall of the bacterium: two skins, the inner one the edge of the cell
    x = np.linspace(-0.05, 2.36, 60)
    top = 0.52 - 0.10 * ((x - 1.15) / 1.2) ** 2
    c.polygon(np.vstack([np.stack([x, top], axis=1), [(2.36, 0.0), (-0.05, 0.0)]]), fill=tint("membrane", 0.86), color=None)
    c.path(np.stack([x, top], axis=1), color="membrane", width=3.0)
    c.path(np.stack([x, top - 0.11], axis=1), color="membrane", width=1.6)
    phage(c, 1.10, 0.53, 2.66, k=1.1)
    # the thread that leaves the head and becomes text
    way = sh.spline([(1.42, 2.95), (1.80, 3.22), (2.25, 3.10), (2.52, 2.86), (2.86, 2.83)], 16)
    c.path(way, color="dna", width=2.2)
    lead(c, (0.70, 3.12), (0.88, 2.98))
    say(c, 0.68, 3.14, "head", pos="left")
    lead(c, (0.72, 1.70), (1.02, 1.70))
    say(c, 0.70, 1.70, "tail", pos="left")
    lead(c, (1.50, 0.86), (1.16, 0.62))
    say(c, 1.52, 0.90, "tip", pos="right")
    say(c, 1.15, 0.17, "bacterium")
    say(c, 1.86, 2.90, "DNA", pos="center")
    x0, wide, tall = 2.86, 2.26, 2.92
    paper(c, x0, 0.18, wide, tall, 1.1)
    code(c, x0 + 0.14, 2.83, r"\textgreater lambda", pos="right")
    dna = genome()
    for j in range(ROWS):
        code(c, x0 + 0.14, 2.60 - 0.205 * j, dna[ACROSS * j:ACROSS * (j + 1)], pos="right")
