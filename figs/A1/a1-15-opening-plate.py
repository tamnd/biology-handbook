"""A1, Chapter 15, fig:a1-15-opening-plate (index.md). Two grown barnacles and the young that both have."""

import numpy as np

from _a1_15 import CODE, ROCK, barnacle, crab_below, cypris, lead, lines, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.70


@figure("a1-15-opening-plate", size=(W, H), aspect="equal",
        alt="Left: an acorn barnacle, a cone of plates on a rock with a fan of curled limbs. Middle: a small larva with a smooth case, two feelers and six pairs of limbs; an arrow leads"
            " from it to each side. Right: a shore crab from below with a smooth round sac under its tail.")
def plate(c):
    c.view(0, W, 0, H)
    # the rock
    x = np.linspace(0.04, 1.62, 24)
    top = 0.95 - 0.10 * ((x - 0.83) / 0.8) ** 6
    c.polygon(list(np.stack([x, top], axis=1)) + [(1.55, 0.68), (0.12, 0.68)], fill=ROCK, color="ink", width=0.8)
    barnacle(c, 0.83, 0.94, 1.12, width=1.0, limb_width=1.4)
    lines(c, 0.83, 0.50, ["acorn barnacle:", "filters the sea"])
    cypris(c, 2.42, 1.42, 0.78, mirror=False)
    lines(c, 2.42, 0.50, ["young: about", "half a millimetre"])
    c.path([(2.02, 1.68), (1.66, 1.78)], color="ink", width=1.3, arrow="->")
    c.path([(2.84, 1.68), (3.14, 1.78)], color="ink", width=1.3, arrow="->")
    crab_below(c, 4.22, 1.62, 1.13, width=1.0)
    lines(c, 4.22, 0.50, ["\\textit{Sacculina}: a sac", "under the tail of a crab"])
    lead(c, (4.46, 0.61), (4.37, 1.33))
