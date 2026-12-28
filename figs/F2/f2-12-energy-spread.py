"""F2, Chapter 12, fig:energy-spread. The spread of particle energies at a low and a high temperature, and the
barrier that only the fast tail can clear."""

import math
import numpy as np

from _f2_12 import CODE, frame, w
from _f2_kit import lines
from bhb.figlib import figure, tint

EA, LAST = 4.4, 6.6         # where the barrier sits, far out on the tail, and the end of the axis


def at(e, t):
    """The share of the particles with the energy e at the temperature t, in inches on the page."""
    return 0.58 * e, 4.6 * math.sqrt(e) * math.exp(-e / t) / t ** 1.5


@figure("f2-12-energy-spread", size=(w(0.85), 2.9),
        alt="A graph of the number of particles against their energy, drawn for two temperatures. Each curve rises"
            " from zero, reaches a hump and falls away in a long tail to the right. The warmer curve is lower at its"
            " hump and reaches further to the right. A vertical line well to the right marks the activation energy E"
            " a. The area under each curve beyond that line is shaded: a small sliver for the cold curve and a clearly"
            " larger patch for the warm curve. A note says only particles past E a can react, and warming moves many"
            " more particles past it.")
def energy_spread(c):
    frame(c, 4.0, 2.2, None, "number of particles")
    c.text((1.9, -0.05), "energy of a particle", pos="below")
    for t, colour, k in ((2.0, "energy", 0.55), (1.1, "water", 0.2)):
        tail = np.linspace(EA, LAST, 40)
        c.polygon([(0.58 * EA, 0)] + [at(e, t) for e in tail] + [(0.58 * LAST, 0)], fill=tint(colour, k), color=None)
        c.path([at(e, t) for e in np.linspace(0, LAST, 200)], color=colour, width=1.5)
    c.text((0.72, 1.6), "cold", pos="right", color="water")
    c.text((1.35, 0.9), "warm", pos="right", color="energy")
    c.path([(0.58 * EA, 0), (0.58 * EA, 1.9)], width=1.0, dash="dashed")
    c.label((0.58 * EA, 1.92), r"E_\mathrm{a}", pos="above")
    lines(c, (0.58 * EA + 0.07, 1.4), r"only particles past $E_\mathrm{a}$\\can react; warming\\moves many more past it",
          pos="right", align="left")
