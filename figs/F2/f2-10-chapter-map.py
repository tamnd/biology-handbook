"""F2, Chapter 10, fig:chapter-map. The five stops of the chapter."""

from _f2_10 import CODE, can, cup, flame, heat_wave, level, peanut, thermometer, w
from _f2_kit import chapter_map as stops_map
from bhb.figlib import figure


def flows(c, color):
    c.rounded_rect(-0.85, -0.45, 0.05, 0.45, 0.08, width=1.0)
    heat_wave(c, (0.15, 0), (1.0, 0), amp=0.12, n=2)


def enthalpy(c, color):
    level(c, -0.85, 0.0, 0.55)
    level(c, 0.0, 0.85, -0.55)
    c.arrow((0, 0.55), (0, -0.52), color="accent", width=1.0)


def measuring(c, color):
    cup(c, 0, -0.75, 1.3, 1.1, wall=0.09)
    thermometer(c, 0.05, -0.4, 1.3, r=0.1)


def nut(c, color):
    can(c, 0, 0.1, 0.75, 0.75)
    flame(c, 0, -0.7, 0.72)
    peanut(c, 0, -0.72, 0.55)


def steps(c, color):
    level(c, -0.8, 0.8, 0.65)
    level(c, -0.8, 0.05, 0.1)
    level(c, -0.8, 0.8, -0.7)
    c.arrow((0.5, 0.65), (0.5, -0.67), color=color, width=1.0)
    c.arrow((-0.45, 0.65), (-0.45, 0.13), color=color, width=1.0)
    c.arrow((-0.45, 0.1), (-0.45, -0.67), color=color, width=1.0)


@figure("f2-10-chapter-map", size=(w(1), 1.6),
        alt="A path with five stops, left to right. Heat that flows, an arrow of heat leaving a box into its"
            " surroundings. Enthalpy, an energy diagram with reactants high and products low. Measuring heat, a"
            " thermometer in a cup of water. The energy in a peanut, a peanut burning under a can of water. The sum"
            " of steps, three energy levels joined into a triangle. The last two stops are drawn a little larger.")
def chapter_map(c):
    stops_map(c, [(r"Heat that\\flows", flows), ("Enthalpy", enthalpy), (r"Measuring\\heat", measuring),
                  (r"The energy\\in a peanut", nut), (r"The sum\\of steps", steps)], r=0.4)
