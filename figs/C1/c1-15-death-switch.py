"""C1, Chapter 15, fig:death-switch. The five-step programme of ordered death, one panel for each step of
mech:death-switch. A signal arrives, the switch tips past the point of no return, the cutters wake, the cell packs
itself into sealed parcels, and a neighbour clears them. Our own schematic, not to scale."""

import math


import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint

from _c1_15 import CYTO, DEATH, DNA, alive, eater, lead, parcels, w

PANELS = 5          # one step of the picture for each step of the mechanism


@figure("c1-15-death-switch", size=(w(1), 2.2), alt="A strip of five panels showing one cell going through ordered death. Panel 1: a signal arrow reaches"
            " a round healthy cell. Panel 2: a balance beam inside the cell tips from a life weight to a death"
            " weight. Panel 3: of the cutting proteins, drawn as discs, one is still grey and shut, and two are"
            " awake, open and cutting chains. Panel 4: the cell shrinks and breaks into several small sealed"
            " parcels, with its DNA cut into even pieces shown below. Panel 5: a larger neighbour cell swallows"
            " the parcels, leaving nothing behind.")
def death_switch(c):
    inches(c, w(1), 2.2)
    y = 1.22
    x = [0.5 + 1.045 * k for k in range(5)]
    for k, words in enumerate((r"1 a signal\\arrives", r"2 the switch\\tips", r"3 the cutters\\wake",
                               r"4 sealed\\parcels", r"5 a neighbour\\clears them")):
        lines(c, (x[k], 1.92), words, color="accent" if k == 1 else "ink")
        if k < 4:
            c.arrow((x[k] + 0.455, y), (x[k] + 0.59, y))
    # 1 the signal comes from outside
    alive(c, (x[0] + 0.06, y), 0.34, "one")
    for dx, dy in ((-0.41, 0.34), (-0.31, 0.42), (-0.45, 0.2)):
        c.point((x[0] + dx, y + dy), color=DEATH, r=1.9)
    c.arrow((x[0] - 0.36, y + 0.3), (x[0] - 0.17, y + 0.14), color=DEATH, width=1.1)
    c.text((x[0], 0.55), "healthy cell", pos="center")
    # 2 the beam goes down on the side of death
    alive(c, (x[1], y), 0.4, "two", core=False)
    m, d = np.array([x[1], y + 0.03]), np.array([math.cos(math.radians(-20)), math.sin(math.radians(-20))])
    c.polygon([tuple(m), tuple(m + (0.07, -0.17)), tuple(m + (-0.07, -0.17))], fill=tint("muted", 0.6), color="ink", width=0.6)
    c.segment(tuple(m - 0.27 * d), tuple(m + 0.27 * d), width=1.4)
    c.circle(tuple(m - 0.24 * d + (0.02, 0.06)), 0.05, fill=tint(CYTO, 0.3), color="ink", width=0.5)
    c.circle(tuple(m + 0.24 * d + (0.03, 0.08)), 0.075, fill=DEATH, color="ink", width=0.5)
    lead(c, (x[1] - 0.26, 0.65), tuple(m - 0.24 * d + (0.0, 0.02)))
    lead(c, (x[1] + 0.27, 0.65), tuple(m + 0.24 * d + (0.04, 0.02)))
    c.text((x[1] - 0.26, 0.55), "life", pos="center")
    c.text((x[1] + 0.27, 0.55), "death", pos="center", color=DEATH)
    # 3 the cutting proteins: one still off, two that cut a chain
    alive(c, (x[2], y), 0.4, "three", core=False)
    def cutter(at, turn, open_, col):
        t = np.radians(np.linspace(open_, 360 - open_, 26) + turn)
        c.polygon([tuple(at)] + [(at[0] + 0.095 * math.cos(u), at[1] + 0.095 * math.sin(u)) for u in t], color=col,
                  width=0.7, fill=tint(col, 0.5))
    cutter((x[2] - 0.17, y + 0.17), 0, 3, "muted")
    for (px, py), turn in (((-0.17, -0.11), 0), ((0.23, 0.13), 180)):
        cutter((x[2] + px, y + py), turn, 38, DEATH)
        s = 1 if turn == 0 else -1
        for k in (-2, -1, 1, 2):
            c.circle((x[2] + px + s * 0.075, y + py + 0.048 * k), 0.024, fill=tint("protein", 0.4), color="ink", width=0.4)
    lead(c, (x[2] - 0.26, 0.65), (x[2] - 0.2, y + 0.08))
    lead(c, (x[2] + 0.24, 0.65), (x[2] + 0.23, y + 0.035))
    c.text((x[2] - 0.26, 0.55), "off", pos="center", color="mutedtext")
    c.text((x[2] + 0.24, 0.55), "cutting", pos="center", color=DEATH)
    # 4 the parcels and the DNA in equal pieces
    parcels(c, (x[3], y), 0.42, "four")
    for k in range(5):
        for dy in (0, 0.035):
            c.segment((x[3] - 0.4 + 0.17 * k, 0.55 + dy), (x[3] - 0.28 + 0.17 * k, 0.55 + dy), color=DNA, width=1.0)
    lines(c, (x[3], 0.24), r"DNA, cut in\\even pieces", color=DNA)
    # 5 eaten
    eater(c, (x[4], y), 0.42, "five")
    c.text((x[4], 0.55), "no alarm", pos="center")
