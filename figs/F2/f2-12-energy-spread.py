"""F2, Chapter 12, fig:energy-spread. The spread of particle energies at a low and a high temperature, and the
barrier that only the fast tail can clear."""

import math

from _f2_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

EA = 4.4            # where the barrier sits, far out on the tail


def mb(e, t):
    """A Maxwell-Boltzmann-like spread of particle energies at temperature parameter t."""
    return math.sqrt(max(e, 0.0)) * math.exp(-e / t) / (t ** 1.5)


def tail(c, t, col):
    pts = [(EA, 0.0)]
    x = EA
    while x <= 6.0:
        pts.append((x, mb(x, t)))
        x += 0.1
    pts.append((6.0, 0.0))
    c.region(pts, color=col, k=0.5)


@figure("f2-12-energy-spread", size=(w(0.85), 2.9), aspect="auto",
        alt="A graph of the number of particles against their energy, drawn for two temperatures. Each curve rises"
            " from zero, reaches a hump and falls away in a long tail to the right. The warmer curve is lower at its"
            " hump and reaches further to the right. A vertical line well to the right marks the activation energy E"
            " a. The area under each curve beyond that line is shaded: a small sliver for the cold curve and a clearly"
            " larger patch for the warm curve. A note says only particles past E a can react, and warming moves many"
            " more particles past it.")
def energy_spread(c):
    c.axes(0, 6.2, 0, 0.62, xlabel=r"\text{energy of a particle}", ylabel=r"\text{number of particles}")
    tcold, twarm = 1.1, 2.0
    # shade the tails first, so the curves sit on top
    tail(c, twarm, "muted")
    tail(c, tcold, "accent")
    c.function(lambda e: mb(e, tcold), 0.01, 6.2, n=200, color="accent", width=1.3)
    c.function(lambda e: mb(e, twarm), 0.01, 6.2, n=200, color="ink", width=1.3)
    c.text((1.1, 0.56), "cold", pos="center", size="footnotesize", color="accent")
    c.text((2.6, 0.30), "warm", pos="center", size="footnotesize", color="ink")
    # the barrier
    c.segment((EA, 0), (EA, 0.55), color="ink", width=0.9, dash="dashed")
    c.label((EA, 0.58), r"E_\mathrm{a}", pos="above", size="footnotesize", color="ink")
    c.text((5.2, 0.42), "only this tail can react", pos="center", size="footnotesize", color="mutedtext")
