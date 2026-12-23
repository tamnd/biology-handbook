"""F2, Chapter 10, fig:glucose-paths. One flame step and many cell steps reach the same end."""

from _f2_10 import CODE, level, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-10-glucose-paths", size=(w(0.9), 3.0), aspect="auto",
        alt="An energy diagram with two levels. The high level on the left is glucose plus oxygen. The low level on"
            " the right is carbon dioxide plus water. One route is a single long arrow straight down, labelled burning"
            " in air, one violent step. The other route is a staircase of many small downward steps between the same"
            " two levels, labelled in the cell, many small steps. Both routes start and end at the same levels, and a"
            " bracket on the right marks the same enthalpy change, minus 2803 kilojoules per mole, for both.")
def glucose_paths(c):
    top, bot = 3.0, 0.5
    level(c, 0.6, 2.0, top, color="ink", width=1.0)
    level(c, 3.4, 4.8, bot, color="ink", width=1.0)
    c.text((1.3, top + 0.2), "glucose + oxygen", pos="center", size="footnotesize", color="ink")
    c.text((4.1, bot - 0.2), "carbon dioxide + water", pos="center", size="footnotesize", color="ink")
    # one long drop (flame route)
    c.arrow((1.5, top), (1.5, bot), color="accent", width=1.1)
    c.text((1.35, 1.75), "burning in air,", pos="left", size="footnotesize", color="accent")
    c.text((1.35, 1.5), "one step", pos="left", size="footnotesize", color="accent")
    # staircase (cell route)
    n = 6
    x0, x1 = 2.4, 3.4
    pts = [(x0, top)]
    for i in range(1, n + 1):
        x = x0 + (x1 - x0) * i / n
        y_prev = top - (top - bot) * (i - 1) / n
        y = top - (top - bot) * i / n
        pts.append((pts[-1][0], y))
        pts.append((x, y))
    c.path(pts, color="ink", width=0.9)
    c.arrow(pts[-2], pts[-1], color="ink", width=0.9)
    c.text((2.95, top + 0.0), "in the cell,", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.4, top - 0.25), "many small steps", pos="center", size="footnotesize", color="mutedtext")
    # bracket for the same total
    c.brace((4.95, top), (4.95, bot), color="ink", math=False)
    c.text((5.1, 1.75), "same -2803 kJ/mol", pos="right", size="footnotesize", color="ink")
