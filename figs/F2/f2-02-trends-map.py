"""F2, Chapter 2, fig:trends-map. The three trends on one map of the table. Left to right the atoms shrink, hold
their electrons tighter and pull harder on shared electrons; top to bottom the reverse. The most reactive non-metals
sit top right, the most reactive metals bottom left.
"""

from _f2_02 import CODE, draw_table, w  # noqa: F401
from bhb.figlib import figure, tint

CELL = 0.26


@figure("f2-02-trends-map", size=(w(0.9), 3.0), aspect="auto",
        alt="A plain outline of the periodic table as a grid. A horizontal arrow runs left to right across the grid,"
            " labelled atoms smaller, harder to ionise, more electronegative. A vertical arrow runs top to bottom"
            " down the grid, labelled atoms larger, easier to ionise, less electronegative. The top right corner is"
            " marked strongest pull on electrons, fluorine. The bottom left corner is marked weakest hold on"
            " electrons, caesium.")
def trends_map(c):
    W = 17 * CELL
    Hh = 6 * CELL
    # shade the two reactive corners lightly
    fills = {(2, 17): tint("accent", 0.5), (6, 1): tint("accent", 0.5)}
    draw_table(c, 0.0, 0.0, cell=CELL, fills=fills)
    # horizontal trend arrow above the table
    yA = 0.55
    c.arrow((0.0, yA), (W + CELL, yA), color="ink", width=1.0)
    c.text((W / 2, yA + 0.1), "smaller, harder to ionise, more electronegative", pos="above",
           size="footnotesize", math=False)
    # vertical trend arrow left of the table
    xA = -0.5
    c.arrow((xA, 0.0), (xA, -Hh - CELL), color="ink", width=1.0)
    c.text((xA - 0.1, -Hh / 2), "larger, easier to ionise, less electronegative", pos="left",
           size="footnotesize", math=False)
    # corner notes
    c.text((W + CELL + 0.15, -CELL), "strongest pull: fluorine", pos="right", size="footnotesize",
           color="accent", math=False)
    c.text((CELL, -Hh - CELL - 0.15), "weakest hold: caesium", pos="below", size="footnotesize",
           color="accent", math=False)
