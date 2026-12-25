"""F1, Chapter 14, fig:animal-sliver. The 2 gigatonnes of animal carbon broken open by group, on a logarithmic

scale, from the arthropods and fish that hold most of it down to the wild mammals and birds. Figures from Bar-On,
Phillips and Milo [baron2018].
"""

import math

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1.0e-3, 2.0            # biomass in gigatonnes of carbon
X0, X1 = 26, 92
TICKS = [(0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1.0, "1")]
BARS = [
    ("arthropods", 1.0, "1", "ink"),
    ("fish", 0.7, "0.7", "white"),
    ("molluscs", 0.2, "0.2", "white"),
    ("annelids", 0.2, "0.2", "white"),
    ("livestock", 0.1, "0.1", "white"),
    ("people", 0.06, "0.06", "white"),
    ("wild mammals", 0.007, "0.007", "white"),
    ("wild birds", 0.002, "0.002", "white"),
]


@figure("f1-14-animal-sliver", size=(w(0.85), 2.9), aspect="auto",
        alt="A chart with a logarithmic scale of carbon mass in gigatonnes, marked at 0.001, 0.01, 0.1 and 1. Eight"
            " bars grow from the left, longest first. Arthropods are longest at about one gigatonne and drawn dark."
            " Fish next at about 0.7. Then molluscs and annelids at about 0.2 each, livestock at 0.1, people at"
            " 0.06, and wild mammals and wild birds as short bars at 0.007 and 0.002. The picture shows arthropods"
            " and fish holding most of the animal mass and the mammals and birds the smallest slices.")
def animal_sliver(c):
    def X(v):
        f = (math.log10(v) - math.log10(LO)) / (math.log10(HI) - math.log10(LO))
        return X0 + f * (X1 - X0)

    ytop, ystep = 70, 8
    ybase = ytop - ystep * len(BARS) - 5
    c.segment((X0, ybase), (X1, ybase), color="ink", width=1.0)
    for v, name in TICKS:
        x = X(v)
        c.tick((x, ybase), (0, -1), length=2.2)
        c.text((x, ybase - 3), name, pos="below", size="footnotesize", color="mutedtext")
        c.segment((x, ybase), (x, ytop), color="muted", width=0.3, dash="dotted")
    c.text(((X0 + X1) / 2, ybase - 9), "biomass, gigatonnes of carbon", pos="below", size="footnotesize",
           color="mutedtext")

    for i, (name, value, label, fill) in enumerate(BARS):
        y = ytop - i * ystep
        xb = X(value)
        width = 1.6 if fill == "ink" else 1.1
        c.rounded_rect(X0, y - 2.6, max(xb, X0 + 0.6), y + 2.6, 1.0, color="ink", width=width, fill=fill)
        c.text((X0 - 2, y), name, pos="left", size="footnotesize")
        c.text((xb + 1.2, y), label, pos="right", size="footnotesize", color="mutedtext")
