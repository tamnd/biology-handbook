"""F2, Chapter 13, fig:approach-to-equilibrium. The same final mixture is reached from either side."""

import math

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

K = 1.0
TMAX = 5.2
R_EQ = 0.35      # the steady reactant level
P_EQ = 0.75      # the steady product level


@figure("f2-13-approach-to-equilibrium", size=(w(0.85), 2.9), aspect="auto",
        alt="A graph with time along the bottom and concentration up the side. Two runs are shown. In the first run"
            " the reactant starts high and falls to a steady level, while the product starts at zero and rises to a"
            " steady level; the two level off together. In the second run, started from pure product, the product"
            " falls and the reactant rises, and both settle at the very same two steady levels as the first run. A"
            " dashed horizontal band marks the shared final mixture.")
def approach_to_equilibrium(c):
    c.axes(0, TMAX, 0, 1.15, xlabel=r"\text{time}", ylabel=r"\text{concentration}", xticks=(), yticks=())
    # the shared final levels
    for y in (R_EQ, P_EQ):
        c.segment((0, y), (TMAX, y), color="muted", width=0.5, dash="dashed")
    # run 1: start from pure reactant (reactant 1.1 -> R_EQ, product 0 -> P_EQ)
    c.function(lambda t: R_EQ + (1.1 - R_EQ) * math.exp(-K * t), 0, TMAX, n=160, color="ink", width=1.3)
    c.function(lambda t: P_EQ * (1 - math.exp(-K * t)), 0, TMAX, n=160, color="accent", width=1.3)
    # run 2: start from pure product (reactant 0 -> R_EQ, product 1.1 -> P_EQ), dotted
    c.function(lambda t: R_EQ * (1 - math.exp(-K * t)), 0, TMAX, n=160, color="ink", width=1.1, dash="dotted")
    c.function(lambda t: P_EQ + (1.1 - P_EQ) * math.exp(-K * t), 0, TMAX, n=160, color="accent", width=1.1,
               dash="dotted")
    c.label((TMAX, P_EQ), r"\text{product}", pos="right", size="footnotesize", color="accent")
    c.label((TMAX, R_EQ), r"\text{reactant}", pos="right", size="footnotesize", color="ink")
    c.text((2.9, 1.02), "started from reactant", pos="right", size="footnotesize", color="mutedtext")
    c.text((2.9, 0.07), "started from product (dotted)", pos="right", size="footnotesize", color="mutedtext")
