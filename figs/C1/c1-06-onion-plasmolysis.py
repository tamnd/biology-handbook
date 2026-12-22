"""C1, Chapter 6, fig:onion-plasmolysis. Red onion skin cells before and after salt water. Left, in plain water, the red living part fills each cell to the wall. Right, in salt water, it has pulled away from the wall into a shrunken ball: the cell is plasmolysed, the wall unbroken. We could not confirm an open licence for a suitable micrograph on the download day, so this pair is our own drawing in the chapter colours, with the red vacuole pigment drawn as a dissolved solute. Not a photograph, and not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import MEMBRANE, SOLUTE

CODE = "C1"

WALL = "wall"      # the cell wall, olive, as in Chapter 5


def grid(c, plasmolysed):
    """A patch of onion skin: a block of box-shaped cells, each with its wall and its red contents."""
    for gx in (-4.3, 0.0, 4.3):
        for gy in (-2.3, 2.3):
            cell(c, gx, gy, plasmolysed)


def cell(c, cx, cy, plasmolysed):
    hw, hh = 1.9, 1.9
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.18, fill=None, color=WALL, width=2.4)
    if plasmolysed:
        r = 1.1
        c.circle((cx + 0.2, cy - 0.1), r, fill=tint(SOLUTE, 0.3), color=MEMBRANE)
        c.segment((cx + 0.2 + 0.75 * r, cy - 0.1 + 0.75 * r), (cx + hw - 0.2, cy + hh - 0.2),
                  color="accent", width=1.0)
    else:
        c.rounded_rect(cx - hw + 0.22, cy - hh + 0.22, cx + hw - 0.22, cy + hh - 0.22, 0.12,
                       fill=tint(SOLUTE, 0.3), color=MEMBRANE, width=1.2)


@figure("c1-06-onion-plasmolysis", size=(4.24, 2.6), panels=2,
        alt="Two panels of red onion skin cells. Left, in plain water: each box-shaped cell is filled to its olive wall with even red contents. Right, in salt water: in each cell the red contents have shrunk into a rounded ball near the middle, with a clear gap to the wall, marked in the accent.")
def onion_plasmolysis(plain, salt):
    grid(plain, plasmolysed=False)
    plain.caption = "plain water: fills to the wall"
    grid(salt, plasmolysed=True)
    salt.text((0.0, 5.2), "gap", pos="center", color="accent")
    salt.caption = "salt water: pulled from the wall"
