"""F2, Chapter 12, fig:summary. The chapter in one picture: the rate, the barrier, the catalyst."""

import numpy as np

from _f2_12 import CODE, route, w
from _f2_kit import panels
from bhb.figlib import figure


def rate(c):
    c.path([(-0.62, 0.55), (-0.62, -0.55), (0.65, -0.55)], width=1.0)
    c.path([(-0.62 + 1.2 * t, -0.5 + 0.95 * np.exp(-3 * t)) for t in np.linspace(0, 1, 40)], color="accent", width=1.4)
    c.segment((-0.62, 0.45), (-0.3, -0.31), width=1.1)
    c.point((-0.62, 0.45), color="ink", r=2.2)


def hill(c):
    route(c, [(-0.72, -0.15), (-0.45, -0.15), (0.12, 0.52), (0.5, -0.48), (0.7, -0.48)], width=1.4)
    c.helper((-0.42, 0.52), (0.12, 0.52))
    c.arrow((-0.36, -0.15), (-0.36, 0.5), color="accent", width=1.2)
    c.label((-0.4, 0.2), r"E_\mathrm{a}", pos="left", color="accent")


def lower(c):
    route(c, [(-0.7, -0.15), (-0.45, -0.15), (0.05, 0.52), (0.5, -0.48), (0.7, -0.48)], width=1.1)
    route(c, [(-0.45, -0.15), (0.05, 0.14), (0.5, -0.48)], color="accent", width=1.5)
    c.text((-0.27, -0.28), "with a catalyst", pos="center", color="accent")


@figure("f2-12-summary", size=(w(0.95), 2.6),
        alt="Three panels. The left panel, the rate, shows a falling concentration-time curve with a steep tangent at"
            " the start marked the rate is the slope. The middle panel, the barrier, shows an energy path with"
            " reactants, a peak marked activation energy E a, and products, with a note the barrier sets the speed."
            " The right panel, the catalyst, shows the same energy path with a second, lower hill marked with a"
            " catalyst, the same reactants and products at the ends, and a note a lower barrier means a faster"
            " reaction.")
def summary(c):
    panels(c, [("the rate", rate, r"the rate is\\the slope"), ("the barrier", hill, r"the barrier\\sets the speed"),
               ("the catalyst", lower, r"a lower barrier,\\a faster reaction")], pitch=1.67, high=2.2)
