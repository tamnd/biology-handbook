"""C1, Chapter 15, fig:death-switch. The five-step programme of ordered death, one panel for each step of
mech:death-switch. A signal arrives, the switch tips past the point of no return, the cutters wake, the cell packs
itself into sealed parcels, and a neighbour clears them. Our own schematic, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_15 import (CODE, CLEAR, DEATH, DNA, KEY, MEMBRANE, blebbed_cell, clearing_cell,  # noqa: F401
                    living_cell, parcels)
from bhb.figlib import bio

PANELS = 5


def cutter(c, at, active, cut=True):
    """A cutting protein: an open pair of blades, grey when off and coloured when on, set at a line it may cut."""
    cx, cy = at
    col = DEATH if active else "muted"
    c.segment((cx - 0.5, cy + 0.35), (cx + 0.1, cy), color=col, width=1.4)
    c.segment((cx - 0.5, cy - 0.35), (cx + 0.1, cy), color=col, width=1.4)
    c.point((cx + 0.1, cy), color=col, r=1.4)
    if active and cut:
        c.segment((cx + 0.2, cy + 0.5), (cx + 0.2, cy - 0.5), color="ink", width=0.9, dash="dotted")


@figure("c1-15-death-switch", size=(FULL, 2.3), panels=5,
        alt="A strip of five panels showing one cell going through ordered death. Panel 1: a signal arrow reaches a "
            "round healthy cell. Panel 2: a balance beam inside the cell tips from a life weight to a death weight. "
            "Panel 3: cutter shapes switch from grey to active and begin cutting. Panel 4: the cell shrinks into "
            "several small sealed parcels, with its DNA cut into even bands alongside. Panel 5: a larger neighbour "
            "cell swallows the parcels.")
def death_switch(a, b, c, d, e):
    # 1. a signal arrives
    living_cell(a, (0.4, 0), 0.9)
    a.arrow((-1.3, 0.3), (-0.4, 0.1), color=DEATH, width=1.3)
    a.text((-1.3, 0.9), "signal", pos="right", color=DEATH)
    a.caption = "1. signal"
    # 2. the switch tips, past the point of no return
    b.circle((0, 0), 1.15, color=MEMBRANE, width=1.0, fill=tint("plastid", 0.9))
    b.segment((0, -0.3), (0, 0.15), color="ink", width=1.2)
    b.polygon([(-0.25, -0.35), (0.25, -0.35), (0, 0.0)], fill=tint("muted", 0.3), color="ink", width=0.6)
    beam = np.array([(-0.75, 0.55), (0.75, 0.0)])     # tipped toward death on the right
    b.segment(beam[0], beam[1], color="ink", width=1.4)
    b.text((-0.75, 0.75), "life", pos="above")
    b.point((0.75, 0.0), color=DEATH, r=3.2)
    b.text((0.8, -0.1), "death", pos="below", color=DEATH)
    b.text((0, -1.5), "no return", pos="below", color=KEY)
    b.caption = "2. switch tips"
    # 3. the cutters wake
    c.circle((0, 0), 1.15, color=MEMBRANE, width=1.0, fill=tint("plastid", 0.9))
    cutter(c, (-0.3, 0.45), active=False, cut=False)
    cutter(c, (0.2, -0.2), active=True)
    cutter(c, (-0.1, -0.7), active=True)
    c.caption = "3. cutters"
    # 4. the cell packs itself up, the DNA cut into even bands
    parcels(d, (-0.35, 0), 0.95, n=5)
    for i, yy in enumerate(np.linspace(-0.7, 0.8, 5)):
        d.segment((0.95, yy), (1.45, yy), color=DNA, width=1.6)
    d.text((1.2, 1.15), "DNA cut", pos="above", color=DNA)
    d.caption = "4. parcels"
    # 5. a neighbour clears the parcels
    clearing_cell(e, (0, 0), 1.2)
    parcels(e, (0.05, 0), 0.5, n=4, nucleus=False)
    e.text((0, -1.5), "no alarm", pos="below")
    e.caption = "5. cleared"
    bio.not_to_scale(a, (0.4, -1.5))
