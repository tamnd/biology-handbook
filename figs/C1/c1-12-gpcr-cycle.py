"""C1, Chapter 12, fig:gpcr-cycle. The G protein as a switch with a timer, in four states around a circle. Top, off and
whole, holding GDP. Right, the lit receptor pushes it and it drops GDP. Bottom, it takes GTP and splits; the active
part leaves to switch on adenylyl cyclase. Left, the active part cuts its GTP back to GDP, switches off and rejoins.
The receptor is free to light the next G protein while this one works. A drawing of our own, not to scale.

Note: this cycle sits inside the mech:camp-relay block in the chapter, but the five-step strip of that mechanism is
fig:camp-relay (PANELS = 5). This figure is the four-state cycle of the G protein, so it is not a step strip and sets
no PANELS."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import ENERGY, GPROTEIN, RELAY_INK, gprotein

CODE = "C1"

R = 3.3                 # the radius of the ring of states


def arc_arrow(c, a0, a1, color=RELAY_INK):
    """A curved arrow along the ring, from angle a0 to a1 (degrees), just inside the states."""
    aa = np.radians(np.linspace(a0, a1, 16))
    rr = R - 1.5
    pts = [(rr * np.cos(t), rr * np.sin(t)) for t in aa]
    c.path(pts, color=color, width=1.2, arrow="->")


def tag(c, p, text):
    """A small energy-coloured tag, GDP or GTP."""
    c.circle(p, 0.3, fill=tint(ENERGY, 0.4), color=ENERGY, width=1.0)
    c.label(p, text, pos="center", color=ENERGY, size="footnotesize")


@figure("c1-12-gpcr-cycle", size=(4.5, 3.4),
        alt="Four states of the G protein around a circle, linked by curved arrows that run clockwise. Top, the whole "
            "G protein holding GDP, switched off. Right, the lit receptor pushes it and the GDP leaves. Bottom, it "
            "takes GTP and splits, and the active part leaves to switch on adenylyl cyclase. Left, the active part "
            "cuts its GTP back to GDP and rejoins the other parts. An accent arrow at the top marks that the receptor "
            "can light the next G protein.")
def gpcr_cycle(c):
    top, right, bottom, left = (0, R), (R, 0), (0, -R), (-R, 0)

    # top: off and whole, holding GDP
    gprotein(c, top, slide=0.0)
    tag(c, (top[0] + 1.5, top[1] + 0.5), r"\mathrm{GDP}")
    c.text((top[0], top[1] + 0.8), "off, whole", pos="above", color=GPROTEIN, math=False)

    # right: lit receptor pushes it; GDP leaves
    gprotein(c, right, slide=0.0)
    c.arrow((right[0] + 0.9, right[1] + 0.2), (right[0] + 1.7, right[1] + 0.6), color=ENERGY, width=1.0)
    tag(c, (right[0] + 1.9, right[1] + 0.8), r"\mathrm{GDP}")
    c.text((right[0] + 0.2, right[1] - 0.9), "drops GDP", pos="below", color=GPROTEIN, math=False)

    # bottom: takes GTP and splits; the active part leaves for the cyclase
    ax, ay = gprotein(c, bottom, split=True, slide=1.6)
    tag(c, (ax, ay + 0.75), r"\mathrm{GTP}")
    c.text((bottom[0] - 0.2, bottom[1] - 0.9), "takes GTP, splits", pos="below", color=GPROTEIN, math=False)

    # left: the active part cuts GTP to GDP and rejoins
    gprotein(c, left, slide=0.0)
    tag(c, (left[0] - 0.4, left[1] - 0.9), r"\mathrm{GDP}")
    c.text((left[0] - 0.3, left[1] + 0.8), "cuts GTP, rejoins", pos="above", color=GPROTEIN, math=False)

    # the clockwise ring of arrows
    arc_arrow(c, 70, 20)
    arc_arrow(c, -20, -70)
    arc_arrow(c, -110, -160)
    arc_arrow(c, 160, 110)

    # the receptor is free to light the next one
    c.text((0, 0.3), "receptor free", pos="center", color="accent", math=False)
    c.text((0, -0.3), "for the next one", pos="center", color="accent", math=False)
