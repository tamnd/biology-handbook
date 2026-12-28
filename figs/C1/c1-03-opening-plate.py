"""C1, Chapter 3, fig:opening-plate. A bacterium, an animal cell and a plant cell at one scale. Lengths in micrometres."""

from bhb.figlib import FULL, bio, figure

import _c1_03 as k

CODE = "C1"

ROD = 2.0        # Escherichia coli, about 2 micrometres long (volkmer2011)
WIDE = 15.0      # an animal or a plant cell, 10 to 20 micrometres wide (Section 4)
BAR = 10.0       # the shared scale bar, in micrometres


@figure("c1-03-opening-plate", size=(FULL, 2.5),
        alt="At one scale a tiny rod, the bacterium, sits beside a round animal cell about ten times as wide with a "
            "rust-red nucleus, and a box-shaped plant cell of about the same width with a rust-red nucleus and one "
            "large pale vacuole. A 10 micrometre bar stands below all three.")
def opening_plate(c):
    assert ROD == 2.0 and 10 <= WIDE <= 20 and BAR == 10.0
    k.draw_bacterium(c, (1.5, 0), ROD, 0.9, seed=1, flagella=1)
    k.draw_animal(c, (16, 0), WIDE / 2, seed=2, rooms=False)
    k.draw_plant(c, (34, 0), WIDE / 2, WIDE / 2 - 0.5, seed=4, rooms=False)
    for x, name in ((1.5, "bacterium"), (16, "animal cell"), (34, "plant cell")):
        c.text((x, -7.9), name, pos="below")
    bio.scale_bar(c, (16 - BAR / 2, -10.9), BAR)
