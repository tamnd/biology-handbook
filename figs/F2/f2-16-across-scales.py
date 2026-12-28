"""F2, Chapter 16, fig:across-scales. The great redox loop of the living world: photosynthesis lifts electrons with
sunlight, respiration lets them fall and lives on the energy."""

from _f2_16 import CODE, bow, leaf, mitochondrion, mouse, sun, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure


@figure("f2-16-across-scales", size=(w(0.95), 2.9),
        alt="A tall loop between two levels. At the bottom, a box of low-energy matter, carbon dioxide and water. At"
            " the top, a box of high-energy matter, sugar and oxygen. On the left an upward arrow is labelled"
            " photosynthesis, and a sun above it feeds the arrow; the label reads sunlight lifts electrons uphill. On"
            " the right a downward arrow is labelled respiration; the label reads the electrons fall back to oxygen"
            " and the energy powers life. The two arrows and two boxes make one closed loop.")
def across_scales(c):
    sun(c, -2.22, 0.62)
    c.arrow((-2.02, 0.44), (-1.86, 0.24), color="#d99a2b", width=1.4)
    leaf(c, -1.68, -0.05, 0.85)
    c.text((-1.75, -0.36), "photosynthesis", pos="below")
    mouse(c, 1.75, 0.38, 0.75)
    mitochondrion(c, 1.75, -0.1, 0.9)
    c.text((1.75, -0.36), "respiration", pos="below")
    c.arrow((-0.98, -0.42), (-0.98, 0.42), color="accent", width=2.2)
    c.arrow((0.98, 0.42), (0.98, -0.42), color="accent", width=2.2)
    lines(c, (-0.92, -0.2), r"electrons\\lifted", pos="right", align="left", color="accent")
    lines(c, (0.92, -0.2), r"electrons\\fall", pos="left", align="right", color="accent")
    lines(c, (0, 0.24), r"light in,\\energy out")
    bow(c, (-1.6, 0.68), (-1.1, 1.22), (1.1, 1.22), (1.6, 0.68), width=1.4, arrow="->")
    bow(c, (1.6, -0.7), (1.1, -1.24), (-1.1, -1.24), (-1.6, -0.7), width=1.4, arrow="->")
    c.text((0, 1.12), "sugar and oxygen", pos="above")
    c.text((0, -1.14), "carbon dioxide and water", pos="below")
