"""F1, Chapter 7, fig:opening-plate. Two cubes to scale, edge one and edge three. The surface grows as the square of
the length and the volume as the cube, so the surface-to-volume ratio falls from six to two, by the factor three. The
chapter in one view. The square-cube reasoning is Galileo's [galilei1638].
"""

from _f1_07 import CODE, cube, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-07-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="Two cubes drawn to scale, a small one of edge one unit and a large one of edge three units. Below the"
            " small cube: surface six square units, volume one cubic unit, surface over volume six per unit of length."
            " Below the large cube: surface fifty-four square units, volume twenty-seven cubic units, surface over"
            " volume two per unit of length. An arrow from the small cube to the large one reads: three times longer,"
            " and the skin for each unit of the inside falls to a third. A line along the bottom reads: volume grows"
            " as the cube of length while surface grows as the square, so the surface that serves each unit of the"
            " inside falls as one over the length.")
def opening_plate(c):
    # small cube, edge 1
    cube(c, (1.0, 3.2), 1.0, faces={"front"})
    c.text((1.5, 3.0), "edge 1", pos="below", size="footnotesize", color="mutedtext")
    c.label((1.5, 2.45), r"S = 6,\ \ V = 1", pos="center", size="footnotesize", color="ink")
    c.label((1.5, 1.95), r"S/V = 6", pos="center", size="footnotesize", color="accent")

    # large cube, edge 3
    cube(c, (5.2, 3.2), 3.0, faces={"front"})
    c.text((6.7, 3.0), "edge 3", pos="below", size="footnotesize", color="mutedtext")
    c.label((6.7, 2.45), r"S = 54,\ \ V = 27", pos="center", size="footnotesize", color="ink")
    c.label((6.7, 1.95), r"S/V = 2", pos="center", size="footnotesize", color="accent")

    # the arrow between them
    c.arrow((2.9, 4.9), (5.0, 4.9), color="muted", width=1.0)
    c.text((4.0, 5.8), "three times longer,", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.0, 5.35), "a third the skin per unit inside", pos="center", size="footnotesize", color="mutedtext")

    # the law along the bottom
    c.text((4.3, 0.9), "volume grows as the cube, surface as the square", pos="center", size="footnotesize",
           color="ink")
    c.label((4.3, 0.35), r"S/V \propto 1/L", pos="center", size="normalsize", color="ink")
