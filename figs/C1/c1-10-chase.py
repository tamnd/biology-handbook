"""C1, Chapter 10, fig:chase-opening (index.md). A neutrophil crawls after a bacterium. Our own drawing. One unit
is one micrometre."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure
from bhb.figlib.bio import shape
from _c1_10 import actin, bacterium, crooked, lead, neutrophil, scalebar, signal_rings


CODE = "C1"

CELL_WIDTH = 12.0      # neutrophil width in micrometres
BACT_LEN = 2.0         # bacterium rod length in micrometres


@figure("c1-10-chase", size=(5.3, 2.5),
        alt="A large white blood cell with a broad ruffled front edge crawls to the right across a surface towards a "
            "small rod-shaped bacterium that gives off faint rings of signal. A dotted crooked path trails behind the "
            "cell. Inside the front edge fine threads fan out towards the membrane.")
def chase(c):
    inches(c, 5.3, 2.5)
    s = 0.15   # inches for one micrometre
    prey = (4.0, 1.25)
    signal_rings(c, prey, (0.32, 0.55, 0.8, 1.06))
    bacterium(c, prey, BACT_LEN * s, 12)
    track = [(0.12, 0.55), (0.24, 0.85), (0.42, 0.95), (0.5, 0.72), (0.68, 0.6), (0.86, 0.72), (1.0, 0.98)]
    c.path(shape.spline(np.array(track)), color="muted", width=1.2, dash="dotted")
    to = neutrophil(c, (1.88, 1.25), CELL_WIDTH * s, angle=6)
    lead(c, (2.55, 2.2), to(0.33, 0.2))
    c.text((2.55, 2.2), "actin threads", pos="above", color="accent", gap=1.0)
    lead(c, (1.2, 2.0), to(-0.1, 0.1))
    c.text((1.2, 2.0), "nucleus", pos="above", color="dna", gap=1.0)
    c.text((1.75, 0.5), "neutrophil", pos="center")
    c.text((0.05, 0.42), "past path", pos="right", color="mutedtext", gap=0)
    lead(c, (4.0, 0.66), (4.0, 1.18))
    c.text((4.0, 0.66), "bacterium", pos="below", gap=1.0)
    c.arrow((2.86, 1.33), (3.3, 1.3), color="ink", width=1.4)
    scalebar(c, (2.35, 0.22), 10 * s, r"10\ \mu\mathrm{m}")
