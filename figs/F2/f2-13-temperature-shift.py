"""F2, Chapter 13, fig:temperature-shift. Only a change in temperature changes the equilibrium constant itself."""

import math

from _f2_13 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure


@figure("f2-13-temperature-shift", size=(w(0.9), 2.3),
        alt="Two small graphs side by side, each with temperature along the bottom and the equilibrium constant K up"
            " the side. The left graph, labelled exothermic reaction, heat on the right, shows K falling as"
            " temperature rises. The right graph, labelled endothermic reaction, heat on the left, shows K rising as"
            " temperature rises. Under each graph a line of the reaction is drawn with the word heat placed on the"
            " product side for the exothermic case and on the reactant side for the endothermic case.")
def temperature_shift(c):
    for x, title, line, a, b in ((0, r"exothermic reaction:\\heat on the right", r"A + B $\rightleftharpoons$ C + heat", 1.05, 0.08),
                                 (2.5, r"endothermic reaction:\\heat on the left", r"A + B + heat $\rightleftharpoons$ C", 0.08, 1.05)):
        c.arrow((x, 0), (x + 1.9, 0), width=0.9)
        c.arrow((x, 0), (x, 1.2), width=0.9)
        c.label((x - 0.04, 1.08), r"K", pos="left")
        c.path([(x + 0.05 + 1.7 * i / 60, 0.55 + (a - 0.55) * math.cos(math.pi * i / 60)) for i in range(61)],
               color="accent", width=1.6)
        lines(c, (x + 0.95, 1.22), title, pos="above", gap=0)
        c.text((x + 0.95, -0.04), "temperature", pos="below")
        c.text((x + 0.95, -0.3), line, pos="below", color="accent")
