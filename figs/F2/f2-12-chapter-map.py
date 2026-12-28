"""F2, Chapter 12, fig:chapter-map. The six stops of the chapter."""

import numpy as np

from _f2_12 import CODE, enzyme, route, substrate, w
from _f2_kit import chapter_map as stops_map
from bhb.figlib import figure


def axes(c):
    c.path([(-0.8, 0.8), (-0.8, -0.7), (0.85, -0.7)], width=1.0)


def falling(c, color):
    axes(c)
    c.path([(-0.8 + 1.6 * t, -0.62 + 1.3 * np.exp(-3 * t)) for t in np.linspace(0, 1, 30)], color="accent", width=1.3)


def law(c, color):
    c.label((0, 0), r"k\,[\mathrm{A}]", pos="center", color="accent")


def halves(c, color):
    axes(c)
    c.path([(-0.8 + 1.6 * t, -0.7 + 1.4 * 0.5 ** (3 * t)) for t in np.linspace(0, 1, 30)], color="accent", width=1.3)
    for i in (1, 2):
        c.path([(-0.8 + 1.6 * i / 3, -0.7), (-0.8 + 1.6 * i / 3, -0.7 + 1.4 * 0.5 ** i), (-0.8, -0.7 + 1.4 * 0.5 ** i)], color="muted",
               width=0.7, dash="dotted")


def hill(c, color):
    route(c, [(-0.9, -0.25), (-0.65, -0.25), (0, 0.75), (0.65, -0.6), (0.9, -0.6)], color="accent")


def lower(c, color):
    route(c, [(-0.65, -0.25), (0, 0.75), (0.65, -0.6)], color="muted", width=0.9, dash="dotted")
    route(c, [(-0.9, -0.25), (-0.65, -0.25), (0, 0.15), (0.65, -0.6), (0.9, -0.6)], color="accent")


def holds(c, color):
    x, y = enzyme(c, 0, -0.05, 1.45)
    substrate(c, x, y, 1.45)


@figure("f2-12-chapter-map", size=(w(1), 1.6),
        alt="A path with six stops, left to right, each with a small icon. How fast a reaction goes, a falling curve"
            " of concentration against time. The rate law, the equation rate equals k times concentration. The"
            " half-life, a curve that halves in equal steps. The energy barrier, a hill between reactants and"
            " products. What a catalyst does, the same hill made lower. Enzymes, the fastest catalysts, a folded"
            " protein holding a small molecule. The last two stops are drawn a little larger.")
def chapter_map(c):
    stops_map(c, [(r"How fast a\\reaction goes", falling), (r"The rate\\law", law), (r"The\\half-life", halves),
                  (r"The energy\\barrier", hill), (r"What a\\catalyst does", lower), (r"Enzymes, the\\fastest", holds)], r=0.34)
