"""C1, Chapter 13, fig:root-tip-photo. A squashed, stained onion root tip as it looks down a light microscope: a field
of small boxy cells, most in interphase with a round dark nucleus, a few caught in mitosis. This library cannot embed a
raster photograph, so this is a drawing of our own, a schematic stand-in: the mitotic cells, the minority you count,
are marked with small arrows. Schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_13 import CYTO, ENVELOPE, FOLLOW, WALL, chromo_rod, chromo_x

CODE = "C1"

NX, NY = 6, 5     # the grid of cells
CW, CH = 1.5, 1.4   # the cell box size

# Which grid cells (col, row) are in mitosis, and which figure to draw there.
MITOTIC = {(1, 1): "row", (3, 3): "split", (4, 1): "prophase"}


def box(c, x, y):
    c.rounded_rect(x - CW / 2 + 0.07, y - CH / 2 + 0.07, x + CW / 2 - 0.07, y + CH / 2 - 0.07, 0.1,
                   color=WALL, width=1.3, fill=tint(CYTO, 0.88))


@figure("c1-13-root-tip-photo", size=(3.95, 2.6),
        alt="A squashed onion root tip under a light microscope, a schematic stand-in for a photograph. A grid of "
            "small boxy cells fills the field. Most hold a single round dark nucleus and are in interphase. A few, "
            "marked with small arrows, are caught in mitosis: one with a tight row of chromosomes across the middle, "
            "one with two separating groups, one with loose paired rods. Most cells are interphase; the mitotic ones "
            "are the minority you count.")
def root_tip_photo(c):
    for cj in range(NY):
        for ci in range(NX):
            x, y = ci * CW, -cj * CH
            box(c, x, y)
            kind = MITOTIC.get((ci, cj))
            if kind is None:
                c.circle((x, y), 0.3, color=ENVELOPE, width=1.0, fill=tint(ENVELOPE, 0.75))
            elif kind == "prophase":
                chromo_x(c, (x - 0.2, y + 0.12), h=0.2, spread=0.09, color=FOLLOW, width=1.8)
                chromo_x(c, (x + 0.2, y - 0.1), h=0.2, spread=0.09, color=FOLLOW, width=1.8)
            elif kind == "row":
                for dy in (0.28, 0.0, -0.28):
                    chromo_x(c, (x, y + dy), h=0.11, spread=0.07, color=FOLLOW, width=1.8)
            else:  # split, two separating groups
                for sx in (-0.3, 0.3):
                    for dy in (0.18, -0.18):
                        chromo_rod(c, (x + sx, y + dy), h=0.14, color=FOLLOW, width=1.8)

    # small arrows pointing to the mitotic cells
    for (ci, cj) in MITOTIC:
        x, y = ci * CW, -cj * CH
        c.arrow((x - 0.95, y + 0.9), (x - 0.4, y + 0.4), color="ink", width=0.9)
