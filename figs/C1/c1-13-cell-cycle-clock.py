"""C1, Chapter 13, fig:cell-cycle-clock. The cell cycle drawn as a 24 hour clock, the four phases sized by their
share of the time in a HeLa cell (milo2015). G1, S and G2 together make interphase, most of the loop. M, the one hour
of mitosis, is the rust-red accent: a tiny slice, and the short step this chapter is about. A small cell splitting in
two marks the M slice. A drawing of our own, schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_13 import CHROMO, FOLLOW, G1, G2, M, S, TOTAL, phase_arcs, polar, ring_wedge

CODE = "C1"

# The gaps are grey (grow, check). S is the blue of DNA (copy the DNA). M is the accent (divide), the key step.
COLR = {"G1": "muted", "S": CHROMO, "G2": "muted", "M": FOLLOW}
HOURS = {"G1": G1, "S": S, "G2": G2, "M": M}
NAME = {"G1": "G1 gap", "S": "S, copy DNA", "G2": "G2 gap", "M": "M, divide"}


@figure("c1-13-cell-cycle-clock", size=(3.95, 3.6),
        alt="A ring like a 24 hour clock face showing one cell cycle of a HeLa cell. The ring is split into four arcs "
            "sized by time: G1 gap 11 hours, S phase copying DNA 8 hours, G2 gap 4 hours, and M for mitosis just 1 "
            "hour, picked out in rust red. An outer bracket marks that G1, S and G2 together make interphase, almost "
            "the whole loop. A small cell splitting in two sits at the tiny M slice. The four times add to 24 hours, "
            "shown at the centre.")
def cell_cycle_clock(c):
    center = (0, 0)
    r_in, r_out = 0.7, 1.08
    m_mid = None
    for name, low, high, mid in phase_arcs():
        ring_wedge(c, center, r_in, r_out, low, high, COLR[name], k=0.5)
        lab = polar(center, r_out + 0.3, mid)
        c.text(lab, f"{NAME[name]}", pos="center", math=False,
               color=FOLLOW if name == "M" else "ink", size="footnotesize")
        hr = polar(center, (r_in + r_out) / 2, mid)
        c.text(hr, f"{HOURS[name]:.0f} h", pos="center", math=False, color="white", size="footnotesize")
        if name == "M":
            m_mid = mid
    c.text(center, f"{TOTAL:.0f} h", pos="center", math=False, color="ink")

    # the interphase bracket, the three phases that are not M: an outer arc with a label at the bottom
    c.arc(center, r_out + 0.62, -255, 90, color="muted", width=1.0)
    c.text((0, -(r_out + 0.92)), "interphase", pos="center", math=False, color="muted", size="footnotesize")

    # a small cell splitting in two at the M slice
    sx, sy = polar(center, r_out + 0.62, m_mid)
    c.circle((sx - 0.1, sy), 0.12, color=FOLLOW, width=1.1, fill=tint(FOLLOW, 0.55))
    c.circle((sx + 0.1, sy), 0.12, color=FOLLOW, width=1.1, fill=tint(FOLLOW, 0.55))
