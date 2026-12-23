"""F2, Chapter 13, fig:two-rates. The forward rate falls and the reverse rate rises until the two are equal."""

import math

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

K = 1.1
EQ = 0.5
AMP = 0.5
TM = 3.0
TMAX = 5.2


@figure("f2-13-two-rates", size=(w(0.8), 2.7), aspect="auto",
        alt="A graph with time along the bottom and rate up the side. One curve, the forward rate, starts high on"
            " the left and falls. A second curve, the reverse rate, starts at zero and rises. The two curves meet"
            " partway across and then run together as one flat line. A vertical dotted line marks where they meet,"
            " labelled equilibrium reached. To the right of it a note reads both rates equal, and constant.")
def two_rates(c):
    c.axes(0, TMAX, 0, 1.15, xlabel=r"\text{time}", ylabel=r"\text{rate}", xticks=(), yticks=())
    c.function(lambda t: EQ + AMP * math.exp(-K * t), 0, TM, n=120, color="accent", width=1.4)
    c.function(lambda t: EQ - AMP * math.exp(-K * t), 0, TM, n=120, color="ink", width=1.4)
    c.segment((TM, EQ), (TMAX, EQ), color="accent", width=1.4)
    c.label((0.1, EQ + AMP), r"\text{forward rate}", pos="right", size="footnotesize", color="accent")
    c.label((0.1, 0.03), r"\text{reverse rate}", pos="right", size="footnotesize", color="ink")
    c.segment((TM, 0), (TM, EQ), color="muted", width=0.6, dash="dotted")
    c.text((TM, -0.06), "equilibrium reached", pos="below", size="footnotesize", color="mutedtext")
    c.text((TMAX - 0.1, EQ + 0.16), "both rates equal, and constant", pos="left", size="footnotesize", color="ink")
