"""C1, Chapter 12, fig:gpcr-cycle. The G protein as a switch with a timer, in four states around a circle. Top, off and
whole, holding GDP. Right, the lit receptor pushes it and it drops GDP. Bottom, it takes GTP and splits; the active
part leaves to switch on adenylyl cyclase. Left, the active part cuts its GTP back to GDP, switches off and rejoins.
The receptor is free to light the next G protein while this one works. A drawing of our own, not to scale.

Note: this cycle sits inside the mech:camp-relay block in the chapter, but the five-step strip of that mechanism is
fig:camp-relay (PANELS = 5). This figure is the four-state cycle of the G protein, so it is not a step strip and sets
no PANELS."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib import tint
from _c1_12 import (ENERGY, GPROTEIN, SIGNAL, alpha, bilayer, cyclase, dot, nucleotide, partner, pocket, ring, seven, whole)


CODE = "C1"

R = 3.3                 # the radius of the ring of states


@figure("c1-12-gpcr-cycle", size=(4.5, 3.4),
        alt="Four states of the G protein around a circle, linked by curved arrows that run clockwise. Top, the whole "
            "G protein holding GDP, switched off. Right, the lit receptor pushes it and the GDP leaves. Bottom, it "
            "takes GTP and splits, and the active part leaves to switch on adenylyl cyclase. Left, the active part "
            "cuts its GTP back to GDP and rejoins the other parts. An accent arrow at the top marks that the receptor "
            "can light the next G protein.")
def gpcr_cycle(c):
    inches(c, 4.5, 3.4)
    o = np.array([2.19, 1.62])
    r = 0.92
    for a, b in ((62, 40), (-38, -66), (-118, -152), (158, 118)):
        u = np.radians(np.linspace(a, b, 20))
        c.path(np.stack([o[0] + 1.12 * r * np.cos(u), o[1] + r * np.sin(u)], axis=1), color="ink", width=1.4, arrow="->")
    # Top: off and whole.
    p = o + [0.08, 1.05]
    whole(c, p)
    nucleotide(c, (p[0] + 0.33, p[1]), "GDP")
    c.text((o[0], p[1] + 0.2), "off, whole", pos="above", gap=0)
    # Right: the lit receptor pushes, GDP falls out.
    p = o + [1.28, 0.02]
    x = p[0]
    bilayer(c, x - 0.46, x + 0.46, p[1] + 0.42, 0.2, [(x - 0.2, x + 0.2)])
    seven(c, x, p[1] + 0.42, high=0.4, step=0.052, wide=0.045, lit=True)
    dot(c, pocket(x, p[1] + 0.42, 0.4), 0.045)
    whole(c, (p[0] + 0.03, p[1] + 0.07))
    nucleotide(c, (p[0] + 0.5, p[1] - 0.2), "GDP")
    c.arrow((p[0] + 0.15, p[1] + 0.0), (p[0] + 0.33, p[1] - 0.12), color=ENERGY)
    c.text((p[0] + 0.0, p[1] - 0.34), "drops GDP", pos="below", gap=0)
    # Bottom: GTP comes in, alpha leaves.
    p = o + [0.0, -1.06]
    partner(c, (p[0] - 0.42, p[1]))
    alpha(c, (p[0] + 0.16, p[1]))
    nucleotide(c, (p[0] + 0.45, p[1] - 0.02), "GTP", on=True)
    c.arrow((p[0] - 0.26, p[1]), (p[0] + 0.02, p[1]), color=GPROTEIN)
    c.arrow((p[0] + 0.67, p[1] - 0.02), (p[0] + 1.0, p[1] - 0.02), color=GPROTEIN)
    c.text((p[0] + 1.03, p[1] - 0.02), "to the cyclase", pos="right", gap=0)
    c.text((p[0], p[1] - 0.2), "takes GTP, splits", pos="below", gap=0)
    # Left: GTP is cut to GDP, the pieces join.
    p = o + [-1.4, 0.06]
    whole(c, p)
    nucleotide(c, (p[0] + 0.02, p[1] + 0.24), "GDP")
    c.circle((p[0] + 0.38, p[1] + 0.3), 0.055, fill=tint(ENERGY, 0.75), color=ENERGY, width=0.8)
    c.arrow((p[0] + 0.22, p[1] + 0.26), (p[0] + 0.31, p[1] + 0.285), color=ENERGY)
    c.text((p[0] - 0.05, p[1] - 0.2), "cuts GTP, rejoins", pos="below", gap=0)
    # The receptor is free as soon as alpha has left.
    lines(c, (o[0] - 0.12, o[1] + 0.02), r"receptor free\\for the next one", color=SIGNAL)
    c.arrow((o[0] + 0.72, o[1] - 0.5), (o[0] + 0.34, o[1] - 0.24), color=SIGNAL, dash="dashed")
