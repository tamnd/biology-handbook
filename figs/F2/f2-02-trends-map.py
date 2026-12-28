"""F2, Chapter 2, fig:trends-map. The three trends on one map of the table. Left to right the atoms shrink, hold
their electrons tighter and pull harder on shared electrons; top to bottom the reverse. The most reactive non-metals
sit top right, the most reactive metals bottom left.
"""

from _f2_02 import draw_table, w
from _f2_kit import lines
from bhb.figlib import figure, tint

CELL = 0.2


@figure("f2-02-trends-map", size=(w(1), 2.6),
        alt="A plain outline of the periodic table as a grid. A horizontal arrow runs left to right across the grid,"
            " labelled atoms smaller, harder to ionise, more electronegative. A vertical arrow runs top to bottom"
            " down the grid, labelled atoms larger, easier to ionise, less electronegative. The tile of fluorine,"
            " near the top right corner, is marked strongest pull. The tile of caesium, near the bottom left corner,"
            " is marked weakest hold.")
def trends_map(c):
    wide, high = 18 * CELL, 7 * CELL
    # shade the two reactive corners
    draw_table(c, 0.0, 0.0, cell=CELL, fills={(2, 17): tint("accent", 0.1), (6, 1): tint("accent", 0.1)})
    c.arrow((0.0, 0.44), (wide, 0.44), color="ink", width=1.0)
    c.text((wide / 2, 0.46), "smaller, harder to ionise, more electronegative", pos="above")
    c.arrow((-0.12, 0.0), (-0.12, -high), color="ink", width=1.0)
    lines(c, (-0.16, -high / 2), r"larger,\\easier\\to ionise,\\less electro-\\negative", pos="left", align="right")
    c.text((14.2 * CELL, -0.02), "strongest pull: fluorine", pos="above", color="accent")
    c.segment((16.5 * CELL, -0.02), (16.5 * CELL, -CELL), color="accent", width=0.6)
    c.segment((0.5 * CELL, -5.6 * CELL), (0.5 * CELL, -high - 0.08), color="accent", width=0.6)
    c.text((0, -high - 0.06), "weakest hold: caesium", pos="below right", gap=0, color="accent")
