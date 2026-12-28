"""F2, Chapter 13, fig:two-rates. The forward rate falls and the reverse rate rises until the two are equal."""

import math

from _f2_13 import CODE, w
from _f2_kit import frame
from bhb.figlib import figure

LEVEL, MEET, FAST = 0.85, 2.0, 2.3          # the common rate, the moment of equilibrium, and how fast it comes


def part(x):
    """The part of the way that is left at x: 1 at the start and 0 at the meeting point."""
    end = math.exp(-FAST * MEET)
    return (math.exp(-FAST * x) - end) / (1 - end)


@figure("f2-13-two-rates", size=(w(0.8), 2.6),
        alt="A graph with time along the bottom and rate up the side. One curve, the forward rate, starts high on"
            " the left and falls. A second curve, the reverse rate, starts at zero and rises. The two curves meet"
            " partway across and then run together as one flat line. A vertical dotted line marks where they meet,"
            " labelled equilibrium reached. To the right of it a note reads both rates equal, and constant.")
def two_rates(c):
    frame(c, 3.9, 1.95, "time", "rate")
    xs = [MEET * i / 60 for i in range(61)]
    c.path([(x, LEVEL + 0.85 * part(x)) for x in xs] + [(3.75, LEVEL)], color="accent", width=1.5)
    c.path([(x, LEVEL - LEVEL * part(x)) for x in xs], width=1.5)
    c.path([(MEET, 0), (MEET, 1.55)], color="muted", width=0.9, dash="dotted")
    c.point((MEET, LEVEL), color="ink", r=2.2)
    c.text((MEET, 1.57), "equilibrium reached", pos="above")
    c.text((0.42, 1.24), "forward rate", pos="right", color="accent")
    c.text((0.42, 0.42), "reverse rate", pos="right")
    c.text((2.95, LEVEL - 0.05), "both rates equal,", pos="below")
    c.text((2.95, LEVEL - 0.22), "and constant", pos="below")
