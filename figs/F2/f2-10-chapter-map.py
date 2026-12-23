"""F2, Chapter 10, fig:chapter-map. The five stops of the chapter."""

from _f2_10 import CODE, flame, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.1, "Heat that\nflows"),
    (3.3, "Enthalpy"),
    (5.5, "Measuring\nheat"),
    (7.7, "The energy\nin a peanut"),
    (9.9, "The sum\nof steps"),
]


@figure("f2-10-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with five stops, left to right. Heat that flows, an arrow of heat leaving a box into its"
            " surroundings. Enthalpy, an energy diagram with reactants high and products low. Measuring heat, a"
            " thermometer in a cup of water. The energy in a peanut, a peanut burning under a can of water. The sum"
            " of steps, three energy levels joined into a triangle. The last two stops are drawn a little larger.")
def chapter_map(c):
    y = 1.1
    # the path
    c.path([(0.5, y), (10.5, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 3 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.3), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.05, y), (STOPS[i + 1][0] - 0.55, y), color="muted", width=0.8)
    # tiny icons in each node
    c.arrow((0.95, y + 0.12), (1.3, y + 0.12), color="accent", width=0.8)       # heat out
    c.path([(3.15, y + 0.12), (3.3, y + 0.12)], color="muted", width=0.7)       # reactants level
    c.path([(3.35, y - 0.12), (3.5, y - 0.12)], color="muted", width=0.7)       # products level
    c.segment((5.5, y - 0.18), (5.5, y + 0.2), color="muted", width=0.8)        # thermometer
    c.point((5.5, y - 0.2), color="accent", r=1.6)
    flame(c, 7.7, y - 0.22, s=0.16)                                             # peanut flame
    c.polygon([(9.68, y - 0.14), (10.12, y - 0.14), (9.9, y + 0.2)],            # triangle of levels
              color="muted", width=0.8)
