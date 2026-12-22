"""C1, Chapter 12, fig:beta2-structure. The beta-2 adrenergic receptor seen from the side of the membrane: seven
helices in a bundle crossing it, the signal molecule in a pocket near the outer end, and the three-part G protein
docked against the inner end with one helix swung out to make room.

This is a SCHEMATIC of our own, not a ribbon traced from the coordinates. The figure library of bhb 0.2.1 cannot embed
a true ribbon of PDB 3SN6 (rasmussen2011); it has only generic protein shapes. So the seven-helix bundle and the
G protein are drawn as plain shapes that keep the geometry the learner must see: the signal sits near the top and the
G protein docks at the bottom. Not to scale."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import GPROTEIN, RECEPTOR, bilayer, gprotein, seven_helix, signal_dot

CODE = "C1"

X = 0.0


@figure("c1-12-beta2-structure", size=(3.71, 3.3),
        alt="A side view of the beta-2 adrenergic receptor as a schematic. Seven plum helices stand in a bundle "
            "crossing a membrane marked by two dashed lines. A rust-red signal molecule sits in a pocket near the "
            "outer, upper end. Against the inner, lower end the three-part green G protein is docked, and one helix is "
            "swung outward to make room for it.")
def beta2_structure(c):
    # the two faces of the membrane, drawn as dashed lines, with a faint bilayer between
    bilayer(c, -2.4, 2.4, 0.0, h=2.0, rh=0.26)
    c.segment((-2.6, 1.0), (2.6, 1.0), color="muted", width=0.9, dash="dashed")
    c.segment((-2.6, -1.0), (2.6, -1.0), color="muted", width=0.9, dash="dashed")
    c.text((-2.7, 1.6), "outside", pos="left", color="muted")
    c.text((-2.7, -1.6), "inside", pos="left", color="muted")

    foot = seven_helix(c, X, 0.0, h=2.9, color=RECEPTOR, lit=False)

    # a receptor helix swung out at the inner foot, to make room for the G protein
    c.rounded_rect(-0.1, -1.45, 0.1, -0.1, 0.1, fill=tint(RECEPTOR, 0.4), color=RECEPTOR, width=0.9)
    c.arc((X, -1.45), 0.55, 200, 250)
    c.text((X - 0.2, -1.8), "helix swung out", pos="below", color=RECEPTOR, math=False)

    # the signal molecule in the pocket near the outer end
    signal_dot(c, (X, 1.0), r=0.26, key=False, label="signal", pos="above")

    # the three-part G protein docked against the inner end
    gx, gy = gprotein(c, (foot + 0.1, -1.7), color=GPROTEIN)
    c.text((gx + 0.3, -2.3), "G protein", pos="below", color=GPROTEIN, math=False)
