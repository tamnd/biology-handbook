"""F1, Chapter 14, fig:animal-sliver. The 2 gigatonnes of animal carbon broken open by group, on a logarithmic
scale, from the arthropods and fish that hold most of it down to the wild mammals and birds. Figures from Bar-On,
Phillips and Milo [baron2018].
"""

import math

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure


BARS = [("arthropods", 1.0), ("fish", 0.7), ("molluscs", 0.2), ("annelids", 0.2), ("cnidarians", 0.1), ("livestock", 0.1),
        ("people", 0.06), ("wild mammals", 0.007), ("wild birds", 0.002)]        # biomass in gigatonnes of carbon


@figure("f1-14-animal-sliver", size=(w(0.85), 2.5), aspect="equal",
        alt="A row of bars for the groups within the animal kingdom, on one scale of carbon mass, longest"
            " first. Arthropods are longest at about one gigatonne. Fish next at about 0.7. Then molluscs and"
            " annelids at about 0.2 each, cnidarians and livestock at about 0.1, humans at about 0.06, and wild"
            " mammals and wild birds as short stubs at about 0.007 and 0.002. The picture shows arthropods and"
            " fish holding most of the animal mass and the mammals and birds the smallest slices.")
def animal_sliver(c):
    # the unit of the canvas is one inch; one gigatonne of carbon is 3.1 inches long, on a plain scale
    x0, unit, yb = 0.95, 3.1, 0.42
    c.segment((x0, yb), (x0 + 1.03 * unit, yb), color="ink", width=1.0)
    for v in (0, 0.5, 1):
        c.tick((x0 + unit * v, yb), (0, -1), length=4)
        c.text((x0 + unit * v, yb - 0.17), f"{v:g}", pos="center", size="footnotesize", color="mutedtext")
    c.text((x0 + unit / 2, 0.08), "\\strut biomass, gigatonnes of carbon", pos="center", size="footnotesize", color="mutedtext")
    for i, (name, value) in enumerate(BARS):
        y = 2.36 - 0.215 * i
        c.polygon([(x0, y - 0.065), (x0 + unit * value, y - 0.065), (x0 + unit * value, y + 0.065), (x0, y + 0.065)],
                  color="ink", width=0.6, fill="ink" if i == 0 else "light")
        c.text((x0 - 0.08, y), "\\strut " + name, pos="left", size="footnotesize", gap=0)
        c.text((x0 + unit * value + 0.07, y), f"{value:g}", pos="right", size="footnotesize", color="mutedtext", gap=0)
