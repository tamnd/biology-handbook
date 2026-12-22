"""C1, Chapter 2, fig:onion-section. One onion skin cell cut lengthwise: a big vacuole and a thin living layer."""

import numpy as np

from bhb.figlib import WIDE, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, DNA, LIVING, MEMBRANE, STORE, KEY, crooked  # noqa: F401

# the cell is about 300 um long. The living layer and the wall are drawn too thick to be seen; not to scale.
LONG, TALL = 300.0, 78.0
WALL = 9.0
CYTO = 7.0


@figure("c1-02-onion-section", size=(WIDE, 2.2), aspect="equal",
        alt="A long onion cell cut lengthwise. A thick wall, a thin coat of cytoplasm with the nucleus pressed "
            "to one side, and a large pale vacuole that fills the middle. The arrow from the skin to the "
            "farthest living point is very short.")
def onion_section(c):
    x0, y0, x1, y1 = -LONG / 2, -TALL / 2, LONG / 2, TALL / 2
    c.rounded_rect(x0, y0, x1, y1, 14, color="ink", width=1.0, fill=tint(MEMBRANE, 0.45))        # the wall
    c.rounded_rect(x0 + WALL, y0 + WALL, x1 - WALL, y1 - WALL, 10, color=MEMBRANE, width=0.7,
                   fill=tint(LIVING, 0.6))                                                       # cytoplasm layer
    c.rounded_rect(x0 + WALL + CYTO, y0 + WALL + CYTO, x1 - WALL - CYTO, y1 - WALL - CYTO, 8,
                   color="ink", width=0.5, fill=tint(STORE, 0.86))                               # the vacuole
    c.circle((x0 + 52, 6), 14, fill=tint(DNA, 0.5), color="ink", width=0.7)                      # the nucleus
    # the short crooked path from the skin to the farthest living point
    crooked(c, (x0 - 2, -6), (x0 + WALL + CYTO - 1, -6), color=KEY, width=1.0, steps=6, wobble=0.1, seed=2)
    spots = {"wall": ((x1 - 3, y1 - 3), "above right"), "membrane": ((x0 + WALL, -y1 + 16), "left"),
             "cytoplasm": ((x0 + 52, -8), "below"), "nucleus": ((x0 + 52, 20), "above"),
             "vacuole": ((28, 0), "right")}
    for name, (p, pos) in spots.items():
        c.label(p, name, pos=pos, math=False, size="footnotesize")
    bio.not_to_scale(c, (0, y0 - 14))
