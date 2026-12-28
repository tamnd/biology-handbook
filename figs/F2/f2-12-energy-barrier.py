"""F2, Chapter 12, fig:energy-barrier. The energy path of a reaction: a barrier to climb, then a drop to products."""

from _f2_12 import CODE, frame, level, route, w
from _f2_kit import lines
from bhb.figlib import figure

START, END, PEAK = 0.95, 0.42, 1.95


@figure("f2-12-energy-barrier", size=(w(0.9), 3.0),
        alt="An energy path with energy up the page and the course of the reaction along the page. A level on the"
            " left is the reactants. The curve rises to a rounded peak in the middle, marked the transition state,"
            " then falls to a lower level on the right, the products. The climb from the reactants up to the peak is"
            " marked with an upward arrow as the activation energy E a. The drop from the reactants level down to the"
            " products level is marked as the enthalpy change delta H. A note says the barrier sets the speed and the"
            " drop sets the direction, and the two are separate.")
def energy_barrier(c):
    frame(c, 4.5, 2.35, "course of the reaction", "energy")
    level(c, 0.15, 1.2, START)
    route(c, [(1.2, START), (2.1, PEAK), (3.1, END)])
    level(c, 3.1, 4.4, END)
    c.text((0.6, START), "reactants", pos="below")
    c.text((3.75, END), "products", pos="below")
    c.point((2.1, PEAK), color="ink", r=2.2)
    c.text((2.1, PEAK + 0.02), "transition state", pos="above")
    c.helper((0.95, PEAK), (2.1, PEAK))
    c.arrow((1.0, START), (1.0, PEAK - 0.02), color="accent", width=1.4)
    lines(c, (0.93, (START + PEAK) / 2), r"activation\\energy $E_\mathrm{a}$", pos="left", align="right", color="accent")
    c.helper((1.2, START), (3.6, START))
    c.arrow((3.5, START), (3.5, END + 0.02), color="energy", width=1.4)
    c.text((3.58, (START + END) / 2), r"$\Delta H$", pos="right", color="energy")
    lines(c, (2.75, 1.68), r"the barrier sets the speed;\\the drop sets the direction", pos="right", align="left")
