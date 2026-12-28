"""F2, Chapter 12, fig:catalyst-path. The same reaction with and without a catalyst: a lower barrier, same ends."""

from _f2_12 import CODE, level, route, w
from _f2_kit import lines
from bhb.figlib import figure

START, END, PEAK, LOW, DIP = 0.75, 0.2, 2.1, 1.3, 1.12


@figure("f2-12-catalyst-path", size=(w(0.95), 3.0),
        alt="An energy path diagram with two routes from the same reactants on the left to the same products on the"
            " right. The upper route is a single tall hill, marked without a catalyst, with a tall upward arrow for"
            " its large activation energy. The lower route is a smaller hill, marked with a catalyst, with a short"
            " upward arrow for its small activation energy; it is drawn as a gentle double bump to suggest the"
            " catalyst holds the reactants partway. Both routes start at the same reactants level and end at the same"
            " products level, and a note marks that the start and end, and so the enthalpy change, are the same for"
            " both.")
def catalyst_path(c):
    c.arrow((0, 0), (0, 2.45), width=0.9)
    c.text((0, 2.48), "energy", pos="above")
    level(c, 0.15, 1.2, START)
    level(c, 3.6, 4.85, END)
    c.text((0.65, START), "reactants", pos="below")
    c.text((4.25, END), "products", pos="below")
    route(c, [(1.2, START), (2.35, PEAK), (3.6, END)])
    route(c, [(1.2, START), (1.8, 1.2), (2.25, DIP), (2.65, LOW), (3.6, END)], color="accent")
    c.text((2.35, PEAK + 0.02), "without a catalyst", pos="above")
    c.helper((0.9, PEAK), (2.35, PEAK))
    c.arrow((0.95, START), (0.95, PEAK - 0.02), width=1.4)
    lines(c, (0.88, (START + PEAK) / 2), r"large\\$E_\mathrm{a}$", pos="left", align="right")
    c.helper((1.2, START), (3.0, START))
    c.arrow((2.65, START), (2.65, LOW - 0.02), color="accent", width=1.4)
    c.text((2.58, 0.94), r"small $E_\mathrm{a}$", pos="left", color="accent")
    c.text((2.15, START - 0.03), "with a catalyst", pos="below", color="accent")
    lines(c, (3.35, 1.6), r"same start and same end,\\so the same $\Delta H$", pos="right", align="left")
