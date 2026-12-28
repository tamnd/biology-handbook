"""F2, Chapter 9, fig:chapter-map. Six stops: the gas as a crowd, the gas laws, the air as a column, partial
pressure, gases that dissolve, and oxygen to the blood. The last stop sits a little above the line."""

from _f2_09 import CODE, molecule, mountain, s_curve, spread, w
from _f2_kit import chapter_map as stops
from bhb.figlib import figure, tint


def crowd(c, col):
    c.rounded_rect(-0.6, -0.6, 0.6, 0.6, 0.08, color=col, width=1.0)
    for p in spread((-0.44, -0.44, 0.44, 0.44), 9, seed=2):
        molecule(c, p, 0.09)


def laws(c, col):
    # a cylinder with a piston, and an arrow that pushes it
    c.polygon([(-0.45, -0.65), (0.45, -0.65), (0.45, 0.05), (-0.45, 0.05)], fill=tint("water", 0.8), color=None)
    c.polyline([(-0.45, 0.45), (-0.45, -0.65), (0.45, -0.65), (0.45, 0.45)], color=col, width=1.0)
    c.segment((-0.45, 0.05), (0.45, 0.05), color=col, width=2.0)
    c.arrow((0, 0.75), (0, 0.12), color="accent", width=1.1)
    for p in spread((-0.3, -0.5, 0.3, -0.12), 6, seed=4):
        molecule(c, p, 0.08)


def air_column(c, col):
    c.polygon([(-0.75, -0.55), (-0.4, -0.55), (-0.4, 0.6), (-0.75, 0.6)], fill=tint("water", 0.85), color=col, width=0.8)
    for x, y in ((-0.66, -0.45), (-0.5, -0.42), (-0.58, -0.28), (-0.66, -0.12), (-0.49, -0.1), (-0.57, 0.1), (-0.6, 0.38)):
        molecule(c, (x, y), 0.055)
    mountain(c, 0.2, -0.55, 1.1, 1.1)


def mixture(c, col):
    c.rounded_rect(-0.6, -0.6, 0.6, 0.6, 0.08, color=col, width=1.0)
    for i, p in enumerate(spread((-0.42, -0.42, 0.42, 0.42), 10, seed=5)):
        molecule(c, p, 0.1, oxygen=i % 5 == 0)


def bubbles(c, col):
    c.polygon([(-0.5, -0.65), (0.5, -0.65), (0.5, 0.25), (-0.5, 0.25)], fill=tint("water", 0.6), color=None)
    c.polyline([(-0.5, 0.55), (-0.5, -0.65), (0.5, -0.65), (0.5, 0.55)], color=col, width=1.0)
    for x, y, r in ((-0.2, -0.42, 0.08), (0.22, -0.3, 0.1), (-0.12, -0.05, 0.11), (0.18, 0.12, 0.12), (-0.05, 0.5, 0.12)):
        c.circle((x, y), r, color="water", width=0.9, fill="white")


def blood(c, col):
    s_curve(c, -0.55, -0.5, 1.15, 1.05, color=col)


STOPS = [(r"Air is\\a crowd", crowd), (r"The gas\\laws", laws), (r"The air as\\a column", air_column),
         (r"Partial\\pressure", mixture), (r"Gases that\\dissolve", bubbles), (r"Oxygen to\\the blood", blood)]


@figure("f2-09-chapter-map", size=(w(1), 1.5),
        alt="A path with six stops, left to right, each with a small icon. Air is a crowd, dots flying in a box. The"
            " gas laws, a cylinder of gas with a piston and an arrow that pushes it in. The air as a column, a tall"
            " thinning column against a mountain. Partial pressure, a box of two kinds of dot with their shares."
            " Gases that dissolve, bubbles rising from a liquid. Oxygen to the blood, an S-shaped curve. The last"
            " stop is drawn in colour.")
def chapter_map(c):
    stops(c, STOPS, r=0.34)
