"""F2, Chapter 10, fig:glucose-paths. One flame step and many cell steps reach the same end."""

from _f2_10 import CODE, level, stairs_down, w
from _f2_kit import lines
from bhb.figlib import figure

TOP = 2.2


@figure("f2-10-glucose-paths", size=(w(0.9), 2.9),
        alt="An energy diagram with two levels. The high level on the left is glucose plus oxygen. The low level at"
            " the bottom is carbon dioxide plus water. One route is a single long arrow straight down, labelled"
            " burning in air, one violent step. The other route is a staircase of many small downward steps between"
            " the same two levels, labelled in the cell, many small steps. Both routes start and end at the same"
            " levels, and a bracket on the right marks the same enthalpy change, minus 2803 kilojoules per mole, for"
            " both.")
def glucose_paths(c):
    level(c, 0, 1.75, TOP)
    c.text((0.87, TOP), "glucose + oxygen", pos="above")
    level(c, 0, 3.45, 0)
    c.text((1.72, 0), "carbon dioxide + water", pos="below")
    c.arrow((0.35, TOP), (0.35, 0.02), color="accent", width=1.5)
    lines(c, (0.44, TOP / 2), r"burning in air:\\one violent\\step", pos="right", align="left", color="accent")
    steps = stairs_down(1.75, 3.15, TOP, 0, 11)
    c.path(steps[:-1], width=1.1, arrow="->")
    lines(c, (2.42, TOP * 0.79), r"in the cell:\\many small steps", pos="right", align="left")
    c.helper((1.75, TOP), (3.6, TOP))
    c.helper((3.45, 0), (3.6, 0))
    c.brace((3.66, TOP), (3.66, 0))
    lines(c, (3.83, TOP / 2), r"the same\\$-2803$ kJ/mol", pos="right", align="left")
