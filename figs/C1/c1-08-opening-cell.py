"""C1, Chapter 8, fig:opening-cell. One beta cell of the pancreas, cut open, with the export route laid out from the
nucleus to the blood: the rough endoplasmic reticulum studded with ribosomes, the Golgi stack, a field of insulin
granules with a dark core, and the membrane where one granule has fused and empties into a vessel. A long smooth
arrow follows the cargo from the endoplasmic reticulum, through the Golgi, to the edge. A drawing of our own, not to
scale."""

import numpy as np

from bhb.figlib import FULL, bio, figure, tint

from _c1_08 import CYTO, GRAIN, MEMBRANE, blob, er_patch, flow_arrow, golgi_patch, grain, nucleus, vessel_band

CODE = "C1"


@figure("c1-08-opening-cell", size=(FULL, 3.3),
        alt="A single rounded cell with its nucleus and a pale network beside it. The network leads to a stack of "
            "flat sacs, and from the stack small round grains bud off and gather near the lower edge. There one grain "
            "touches the cell membrane and spills its dark core into a blood vessel that runs below. An arrow follows "
            "one dot of cargo from the network to the vessel.")
def opening_cell(c):
    vessel_band(c, -5.4, 5.4, -2.8, 0.7)
    cell = blob((0, 0.35), 5.0, 2.6, seed=5, wobble=0.05)
    c.polygon(cell, fill=CYTO, color=MEMBRANE, width=1.8)

    nucleus(c, (-3.1, 0.4), 1.2)
    er_patch(c, (-1.25, 1.05), 1.9, 1.5, sheets=3, seed=3)
    golgi_patch(c, (0.5, -0.2), 1.7, 1.4, sacs=5)

    field = [(2.3, 1.3), (3.4, 0.9), (2.9, -0.1), (3.9, -0.4), (2.2, 0.2), (3.6, 1.8), (4.2, 1.0)]
    for i, (x, y) in enumerate(field):
        grain(c, (x, y), 0.42, core=True)
    grain(c, (1.9, -1.95), 0.44, core=True)                         # the one at the membrane, fusing

    flow_arrow(c, [(-1.25, 0.85), (0.5, 0.1), (1.35, -1.1), (1.9, -1.95)])

    spots = {"nucleus": (-3.1, 0.4), "endoplasmic reticulum": (-1.25, 1.55),
             "Golgi apparatus": (0.5, -0.9), "insulin granule": (3.4, 0.9),
             "cell membrane": (-4.6, 0.6), "blood": (-3.0, -2.55)}
    bio.callouts(c, spots, size=(FULL, 3.3))
    bio.not_to_scale(c, (5.1, -2.9), pos="left")
