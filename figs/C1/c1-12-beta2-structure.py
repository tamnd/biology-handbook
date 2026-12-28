"""C1, Chapter 12, fig:beta2-structure. The beta-2 adrenergic receptor seen from the side of the membrane: seven
helices in a bundle crossing it, the signal molecule in a pocket near the outer end, and the three-part G protein
docked against the inner end with one helix swung out to make room.

This is a SCHEMATIC of our own, not a ribbon traced from the coordinates. The figure library of bhb 0.2.1 cannot embed
a true ribbon of PDB 3SN6 (rasmussen2011); it has only generic protein shapes. So the seven-helix bundle and the
G protein are drawn as plain shapes that keep the geometry the learner must see: the signal sits near the top and the
G protein docks at the bottom. Not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import tint
from _c1_12 import GPROTEIN, RECEPTOR, SIGNAL, alpha, box, lead, pocket


CODE = "C1"

X = 0.0


@figure("c1-12-beta2-structure", size=(3.71, 2.75),
        alt="A side view of the beta-2 adrenergic receptor as a schematic. Seven plum helices stand in a bundle "
            "crossing a membrane marked by two dashed lines. A rust-red signal molecule sits in a pocket near the "
            "outer, upper end. Against the inner, lower end the three-part green G protein is docked, and one helix is "
            "swung outward to make room for it.")
def beta2_structure(c):
    inches(c, 3.71, 2.75)
    x, y, up = 1.55, 1.52, 0.36
    # The oily middle of the membrane, a pale band between its two faces.
    box(c, 0.1, y - up, 2.75, y + up, fill=tint("membrane", 0.82), color=None)
    # Six straight rods; the sixth in the row swings its inner half out to the right.
    step, wide = 0.165, 0.13
    lean = (2, 3, 1, 0, -2, 0, 1)
    for i in (4, 1, 3, 2, 0, 6):
        a = x + (i - 3) * step
        top = y + 0.62 - (0.2 if i in (2, 3, 4) else 0.03 * (i % 2))
        low = y - 0.62 + (0.2 if i == 6 else 0.03 * (i % 3))
        rod7 = shape.place(shape.capsule(top - low, wide, 80), (a, (top + low) / 2), 90 + lean[i])
        c.polygon(rod7, fill=tint(RECEPTOR, 0.5), color=RECEPTOR, width=1.0)
    line = shape.resample(shape.spline(np.array([(x + 2 * step, y + 0.6), (x + 2 * step + 0.01, y + 0.1), (x + 2 * step + 0.18, y - 0.35), (x + 2 * step + 0.34, y - 0.66)])), n=40)
    c.polygon(shape.tube(line, np.full(40, wide)), fill=tint(RECEPTOR, 0.2), color=RECEPTOR, width=1.1)
    c.arrow((x + 2 * step + 0.03, y - 0.78), (x + 2 * step + 0.3, y - 0.78), color="ink")
    for v in (y - up, y + up):
        c.segment((0.1, v), (2.75, v), color="muted", width=0.9, dash="dashed")
    c.circle((x, y + 0.45), 0.1, fill=tint(SIGNAL, 0.25), color=SIGNAL, width=1.1)
    # The G protein: one finger of alpha reaches up between the rods; beta and gamma hold on beside it.
    finger = shape.tube(np.array([(x - 0.08, y - 0.86), (x - 0.02, y - 0.56)]), np.array([0.13, 0.1]))
    lobe = shape.place(shape.blob(0.42, 0.27, rough=0.05, rs=shape.rng("alpha")), (x + 0.02, y - 1.08))
    c.polygon(shape.place(shape.blob(0.1, 0.17), (x - 0.86, y - 1.06), 20), fill=tint(GPROTEIN, 0.8), color=GPROTEIN, width=1.0)
    c.polygon(shape.place(shape.blob(0.27, 0.25, rough=0.05, rs=shape.rng("beta")), (x - 0.55, y - 1.08)), fill=tint(GPROTEIN, 0.7), color=GPROTEIN, width=1.0)
    c.polygon(shape.union([finger, lobe], 0.03), fill=tint(GPROTEIN, 0.45), color=GPROTEIN, width=1.1)
    for p, g in (((x + 0.02, y - 1.1), r"\alpha"), ((x - 0.56, y - 1.1), r"\beta"), ((x - 0.87, y - 1.07), r"\gamma")):
        c.label(p, g, pos="center", color="ink")
    c.text((0.02, y + 0.72), "outside", pos="right", color="muted", gap=0)
    c.text((0.02, y - 0.62), "inside", pos="right", color="muted", gap=0)
    lead(c, (2.62, y + 0.88), (x + 0.09, y + 0.5))
    c.text((2.65, y + 0.88), "signal", pos="right", color=SIGNAL, gap=0)
    lead(c, (2.62, y - 0.56), (x + 2 * step + 0.33, y - 0.5))
    lines(c, (2.65, y - 0.56), r"helix\\swung out", pos="right", align="left", color=RECEPTOR, gap=0)
    lead(c, (2.62, y - 1.1), (x + 0.42, y - 1.1))
    c.text((2.65, y - 1.1), "G protein", pos="right", color=GPROTEIN, gap=0)
