"""F1, Chapter 7, fig:square-and-cube. Area grows as the square of the length, volume as the cube. A flat square of
side a has area a squared; a cube of edge a has volume a cubed. Double the edge, and the surface grows four times
while the volume grows eight.
"""

from _f1_07 import CODE, cube, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-07-square-and-cube", size=(w(0.85), 3.1), aspect="equal",
        alt="On the left a flat square of side a, with its area a squared marked on the face. On the right a solid"
            " cube of edge a, with its volume a cubed marked inside and one face shaded to show its area a squared."
            " Below, a small cube of edge one unit and a cube of edge two units stand side by side. The small cube has"
            " surface six and volume one. The large cube has surface twenty-four and volume eight. A note reads:"
            " double the edge, and the surface grows four times while the volume grows eight times.")
def square_and_cube(c):
    # top left: a flat square of side a
    c.polygon([(0.6, 4.6), (2.0, 4.6), (2.0, 6.0), (0.6, 6.0)], color="ink", width=1.0, fill=tint("accent", 0.9))
    c.label((1.3, 5.3), r"a^2", pos="center", size="normalsize", color="ink")
    c.text((1.3, 4.5), "a square of side a", pos="below", size="footnotesize", color="mutedtext")

    # top right: a solid cube of edge a
    cube(c, (4.2, 4.6), 1.4, faces={"front"})
    c.label((4.9, 5.3), r"a^3", pos="center", size="normalsize", color="ink")
    c.text((5.3, 4.5), "a cube of edge a", pos="below", size="footnotesize", color="mutedtext")

    # bottom: edge 1 and edge 2, to scale
    cube(c, (0.8, 1.2), 1.0, faces={"front"})
    c.label((1.3, 0.75), r"S = 6,\ V = 1", pos="center", size="footnotesize", color="ink")

    cube(c, (3.4, 1.2), 2.0, faces={"front"})
    c.label((4.4, 0.75), r"S = 24,\ V = 8", pos="center", size="footnotesize", color="ink")

    c.text((3.4, 0.2), "double the edge: surface four times, volume eight times", pos="center",
           size="footnotesize", color="mutedtext")
