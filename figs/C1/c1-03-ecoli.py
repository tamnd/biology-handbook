"""C1, Chapter 3, fig:ecoli. Escherichia coli, a bacterium. A close portrait, not to scale with the eukaryotes."""

from bhb.figlib import HALF, bio, figure

import _c1_03 as k

CODE = "C1"


@figure("c1-03-ecoli", size=(HALF, 2.0),
        alt="A rod-shaped cell with a wall, a single blue coiled loop of DNA lying free inside, orange grains of "
            "ribosomes around it, and several long tails.")
def ecoli(c):
    spots = k.draw_bacterium(c, (0, 0), 3.0, 1.3, seed=7, flagella=4, tail_len=3.6)
    c.text((1.2, 1.1), "wall", pos="right")
    c.segment((1.1, 1.0), (0.8, 0.62), color="muted", width=0.4)
    c.text((0, 0), "DNA", pos="center")
    c.text((1.2, -0.9), "ribosomes", pos="right")
    c.segment((1.1, -0.8), (spots["ribosome"][0], spots["ribosome"][1]), color="muted", width=0.4)
    c.text((-3.4, 1.0), "flagella", pos="left")
    bio.scale_bar(c, (1.5 - 1.0, -1.7), 1.0)
