"""C1, Chapter 15, fig:two-deaths. Two rows of four frames, each a film of one cell over time. The top row is ordered
death (apoptosis): the cell shrinks, forms blebs, breaks into sealed parcels, and a neighbour swallows them. The
bottom row is death by injury (necrosis): the cell swells, its membrane tears, and its contents spill. Our own
schematic, not to scale."""

from bhb.figlib import FULL, figure

from _c1_15 import (CODE, KEY, blebbed_cell, bursting_cell, clearing_cell, living_cell, parcels,  # noqa: F401
                    swollen_cell)
from bhb.figlib import bio


@figure("c1-15-two-deaths", size=(FULL, 3.0), panels=8, cols=4,
        alt="Two rows of four frames, each row a film of one cell over time. The top row, apoptosis, shows the cell "
            "shrink, form rounded blebs, break into several small sealed parcels, and then be swallowed by a "
            "neighbour. The bottom row, necrosis, shows the cell swell, its membrane tear, and its contents spill "
            "out as a ragged mess.")
def two_deaths(a, b, c, d, e, f, g, h):
    r = 1.0
    # top row: ordered death, the cell stays sealed to the end
    living_cell(a, (0, 0), r)
    a.caption = "healthy"
    blebbed_cell(b, (0, 0), 0.72 * r)
    b.caption = "shrinks, blebs"
    parcels(c, (0, 0), r, n=5)
    c.caption = "sealed parcels"
    clearing_cell(d, (0, 0), 1.15 * r)
    parcels(d, (0.1, 0), 0.5 * r, n=4, nucleus=False)
    d.caption = "cleared"
    # bottom row: death by injury, the cell swells then bursts
    living_cell(e, (0, 0), r)
    e.caption = "healthy"
    swollen_cell(f, (0, 0), 1.15 * r)
    f.caption = "swells"
    bursting_cell(g, (0, 0), 1.2 * r)
    g.caption = "tears, spills"
    bursting_cell(h, (0, 0), 1.1 * r, seed=21)
    h.point((1.8, 0.9), color=KEY, r=2.2)
    h.point((-1.7, 1.1), color=KEY, r=2.2)
    h.text((0, -1.9), "alarm raised", pos="below", color=KEY)
    h.caption = "defence called"
    bio.not_to_scale(a, (-2.0, -1.6), pos="left")
