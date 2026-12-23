"""F3, Chapter 1, fig:carbon-in-life. The main elements of the body by mass, as a horizontal bar chart.

Shares by mass from the open data of Milo and Phillips (milo2015): O 65, C 18, H 10, N 3, and about 4 for the rest.
Carbon is drawn in the accent colour.
"""

from _f3_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [                                 # element, percent by mass, colour
    ("oxygen", 65, "water"),
    ("carbon", 18, "accent"),
    ("hydrogen", 10, "muted"),
    ("nitrogen", 3, "dna"),
    ("other", 4, "light"),
]
SCALE = 0.09                             # inches of bar per percent
BARH = 0.42
GAP = 0.28


@figure("f3-01-carbon-in-life", size=(w(0.85), 2.6),
        alt="A horizontal bar chart of the main elements of the body by mass. Oxygen is the longest bar at about 65"
            " percent, carbon next at about 18 percent in the accent colour, then hydrogen at about 10 percent,"
            " nitrogen at about 3 percent, and a short bar for all other elements at about 4 percent. A note says"
            " oxygen leads because the body is mostly water, and carbon is about half of the dry weight.")
def carbon_in_life(c):
    y = 0.0
    for name, pct, col in reversed(ROWS):
        length = pct * SCALE
        c.polygon([(0, y), (length, y), (length, y + BARH), (0, y + BARH)],
                  fill=tint(col, 0.55), color="ink", width=0.8)
        c.text((-0.15, y + BARH / 2), name, pos="left", size="footnotesize")
        c.text((length + 0.15, y + BARH / 2), f"{pct}\\%", pos="right", size="footnotesize")
        y += BARH + GAP
    c.text((3.0, y + 0.15),
           "oxygen leads: the body is mostly water", pos="center", size="footnotesize")
