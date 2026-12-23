"""F2, Chapter 13, fig:temperature-shift. Only a change in temperature changes the equilibrium constant itself."""

import math

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-13-temperature-shift", size=(w(0.9), 2.8), aspect="auto", panels=2,
        alt="Two small graphs side by side, each with temperature along the bottom and the equilibrium constant K up"
            " the side. The left graph, labelled exothermic reaction, heat on the right, shows K falling as"
            " temperature rises. The right graph, labelled endothermic reaction, heat on the left, shows K rising as"
            " temperature rises. Under each graph a line of the reaction is drawn with the word heat placed on the"
            " product side for the exothermic case and on the reactant side for the endothermic case.")
def temperature_shift(c1, c2):
    for c in (c1, c2):
        c.axes(0, 5, 0, 1.15, xlabel=r"\text{temperature}", ylabel=r"K", xticks=(), yticks=())
    # left: exothermic, K falls
    c1.function(lambda t: 1.0 * math.exp(-0.45 * t) + 0.05, 0.1, 5, n=140, color="accent", width=1.4)
    c1.text((2.5, 1.28), "exothermic", pos="above", size="footnotesize", color="ink")
    c1.text((2.5, -0.26), "A + B", pos="center", size="footnotesize", color="ink")
    c1.text((2.5, -0.5), "C + heat", pos="center", size="footnotesize", color="mutedtext")
    c1.arrow((1.9, -0.26), (3.1, -0.26), color="muted", width=0.8, both=True)
    # right: endothermic, K rises
    c2.function(lambda t: 1.1 - 1.0 * math.exp(-0.45 * t), 0.1, 5, n=140, color="accent", width=1.4)
    c2.text((2.5, 1.28), "endothermic", pos="above", size="footnotesize", color="ink")
    c2.text((2.5, -0.26), "A + B + heat", pos="center", size="footnotesize", color="mutedtext")
    c2.text((2.5, -0.5), "C", pos="center", size="footnotesize", color="ink")
    c2.arrow((1.9, -0.26), (3.1, -0.26), color="muted", width=0.8, both=True)
