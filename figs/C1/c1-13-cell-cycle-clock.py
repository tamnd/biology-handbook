"""C1, Chapter 13, fig:cell-cycle-clock. The cell cycle drawn as a 24 hour clock, the four phases sized by their
share of the time in a HeLa cell (milo2015). G1, S and G2 together make interphase, most of the loop. M, the one hour
of mitosis, is the rust-red accent: a tiny slice, and the short step this chapter is about. A small cell splitting in
two marks the M slice. A drawing of our own, schematic, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_13 import CHROMO, FOLLOW, PHASE, arc_line, lead, phase_arcs, polar, ring_wedge


CODE = "C1"


@figure("c1-13-cell-cycle-clock", size=(4.0, 3.1),
        alt="A ring like a 24 hour clock face showing one cell cycle of a HeLa cell. The ring is split into four arcs "
            "sized by time: G1 gap 11 hours, S phase copying DNA 8 hours, G2 gap 4 hours, and M for mitosis just 1 "
            "hour, picked out in rust red. An outer bracket marks that G1, S and G2 together make interphase, almost "
            "the whole loop. A small cell splitting in two sits at the tiny M slice. The four times add to 24 hours, "
            "shown at the centre.")
def cell_cycle_clock(c):
    inches(c, 4.0, 3.1)
    m, r0, r1 = (1.95, 1.4), 0.62, 1.08
    arcs = {name: (low, high, mid) for name, low, high, mid in phase_arcs()}
    for name, (low, high, mid) in arcs.items():
        ring_wedge(c, m, r0, r1, low, high, PHASE[name])
    for name, hours in (("G1", "11 h"), ("S", "8 h"), ("G2", "4 h")):
        x, y = polar(m, 0.85, arcs[name][2])
        c.text((x, y + 0.09), name, pos="center")
        c.text((x, y - 0.09), hours, pos="center")
    c.text((m[0], m[1] + 0.09), "24 h", pos="center")
    c.text((m[0], m[1] - 0.09), "a HeLa cell", pos="center", size="footnotesize", color="muted")
    # The order of the phases: a clock hand's way round.
    c.path(arc_line(m, 0.52, 70, 20), color="ink", arrow="->")
    # Interphase: the bracket round G1, S and G2.
    c.path(arc_line(m, 1.18, 88.5, -253.5, 160), color="muted", width=1.2)
    for a in (88.5, -253.5):
        c.segment(polar(m, 1.18, a), polar(m, 1.11, a), color="muted", width=1.2)
    c.text(polar(m, 1.23, -42), "interphase", pos="right", gap=2, color="muted")
    c.text(polar(m, 1.23, 15), "gap", pos="right", gap=2)
    c.text(polar(m, 1.23, 224), "copy DNA", pos="left", gap=2)
    c.text(polar(m, 1.23, 145), "gap", pos="left", gap=2)
    x, y = polar(m, 1.28, arcs["M"][2])
    p = polar(m, 0.98, arcs["M"][2])
    lead(c, (x, y - 0.02), p)
    d = 0.1
    for s in (-1, 1):
        c.circle((x - 0.05 + s * d, y + 0.12), 0.11, color=FOLLOW, width=1.2, fill=tint(FOLLOW, 0.7))
        c.circle((x - 0.05 + s * d, y + 0.12), 0.045, color=FOLLOW, width=0.7, fill=tint(FOLLOW, 0.3))
    c.text((x - 0.3, y + 0.12), "M, divide: 1 h", pos="left", color=FOLLOW, gap=1)
