"""C1, Chapter 3, fig:ecoli. Escherichia coli, a bacterium. A close portrait, not to scale with the eukaryotes."""

import numpy as np

from _c1_kit import Part, inches
import _c1_03 as k
from bhb.figlib import HALF, bio, figure

CODE = "C1"


@figure("c1-03-ecoli", size=(HALF, 1.7),
        alt="A rod-shaped cell with a wall, a single blue coiled loop of DNA lying free inside, orange grains of "
            "ribosomes around it, and several long tails.")
def ecoli(c):
    inches(c, HALF, 1.7)
    p = Part(c, (1.62, 0.92), 0.6)                  # inches for one micrometre
    spots = k.draw_bacterium(p, (0, 0), 2.0, 0.9, seed=7, flagella=4, tail_len=1.75)
    for at, name, words, pos in (((2.12, 1.36), "wall", "wall", "above"), ((2.12, 0.42), "ribosome", "ribosomes", "below"),
                                 ((1.42, 0.42), "DNA", "DNA", "below")):
        c.segment(at, np.array([1.62, 0.92]) + 0.6 * np.array(spots[name]), color="muted", width=0.5)
        c.text(at, words, pos=pos, gap=1.5)
    c.text((0.5, 1.4), "flagella", pos="above", gap=1.5)
    bio.scale_bar(c, (0.1, 0.24), 0.6, text="1 µm")
