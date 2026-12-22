"""C1, Chapter 15, fig:gut-renewal. A cut through one finger-shaped fold of the gut lining. New cells are born in a
pit at the base, travel up the side, and are shed from the tip by ordered death, all in a few days. Birth is a long
smooth arrow; death is a short blunt arrow ending in a filled dot. Our own schematic, not to scale."""

import numpy as np

from bhb.figlib import WIDE, figure, tint

from _c1_15 import (CODE, CYTO, DNA, KEY, MEMBRANE, birth_arrow, blebbed_cell,  # noqa: F401
                    death_arrow, living_cell)
from bhb.figlib import bio


def villus_outline(cx, w, base, top):
    """The outline of one finger-shaped fold: up the left side, round the tip, down the right side."""
    left = [(cx - w, base + 0.0), (cx - w, top - w), (cx - w * 0.5, top), (cx, top + 0.1 * w)]
    right = [(cx + w * 0.5, top), (cx + w, top - w), (cx + w, base + 0.0)]
    return left + right


@figure("c1-15-gut-renewal", size=(WIDE, 3.1),
        alt="A cut through one finger-shaped fold of the gut lining. New cells are born in a pit at the base, shown "
            "dividing. A long smooth arrow carries them up the side of the fold. At the tip, old cells round up, "
            "undergo ordered death, and drop off into the gut, shown by a short blunt arrow ending in a dot. A "
            "note says the trip takes a few days.")
def gut_renewal(c):
    cx, w, base, top = 0.0, 1.6, 0.0, 8.0
    out = villus_outline(cx, w, base, top)
    c.spline(out, color=MEMBRANE, width=1.2, fill=tint(CYTO, 0.9))
    # the lining cells, small rounded cells set along each side
    for s in (-1, 1):
        for yy in np.linspace(base + 1.2, top - 1.4, 5):
            living_cell(c, (cx + s * (w - 0.35), yy), 0.33, nucleus=False)
    # the pit (crypt) at the base, where cells are born by division
    c.text((cx, base - 0.5), "birth pit", pos="below")
    living_cell(c, (cx - 0.5, base + 0.7), 0.4)
    living_cell(c, (cx + 0.5, base + 0.7), 0.4)
    birth_arrow(c, (cx - 0.5, base + 0.7), (cx - 1.1, base + 1.4))
    birth_arrow(c, (cx + 0.5, base + 0.7), (cx + 1.1, base + 1.4))
    c.text((cx, base + 1.5), "divide", pos="above")
    # the journey up one side, the key idea, in the accent colour
    c.spline([(cx - w - 0.6, base + 1.6), (cx - w - 1.0, top * 0.55), (cx - 0.7, top + 0.7)],
             color=KEY, width=1.6, arrow="->")
    c.text((cx - w - 1.1, top * 0.5), "a few days", pos="left", color=KEY)
    # the tip: an old cell rounds up, dies in order, and drops off
    blebbed_cell(c, (cx, top + 0.7), 0.42)
    death_arrow(c, (cx + 0.2, top + 1.2), (cx + 0.9, top + 1.9))
    c.text((cx + 1.0, top + 1.9), "shed", pos="right")
    bio.not_to_scale(c, (cx, base - 1.2))
