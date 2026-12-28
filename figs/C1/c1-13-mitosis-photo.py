"""C1, Chapter 13, fig:mitosis-photo. Four dividing cells as they look down a stained light microscope, at prophase,
metaphase, anaphase and telophase. This library cannot embed a raster photograph, so this is a drawing of our own, a
schematic stand-in for the micrograph: the chromosomes are drawn dark as the stain shows them, the spindle as fine
lines. Schematic, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure
from bhb.figlib.bio import shape
from _c1_13 import pole, stage


CODE = "C1"

XS = (1.6, 4.6, 7.6, 10.6)
R = 1.25
LP = lambda cx: (cx - 1.05, 0)   # noqa: E731  a pole near the left edge of a cell
RP = lambda cx: (cx + 1.05, 0)   # noqa: E731  a pole near the right edge


@figure("c1-13-mitosis-photo", size=(4.54, 1.55),
        alt="Four drawings of dividing cells of a newt lung, as a microscope shows them when they are stained so"
            " the chromosomes are dark and the spindle fibres are fine lines. One cell shows loose paired rods,"
            " one shows a tight row across the middle, one shows two separating groups, and one shows two groups"
            " almost fully parted.")
def mitosis_photo(c):
    inches(c, 4.54, 1.55)
    # Eleven pairs, as in a newt, all in the one dark colour of a stain.
    rs = shape.rng("newt")
    many = tuple((0.34 + 0.2 * rs.uniform(), "ink", y) for y in np.linspace(0.64, -0.64, 11))
    for x, name, words in ((0.52, "pro", "prophase"), (1.6, "meta", "metaphase"), (2.68, "ana", "anaphase"), (3.83, "telo", "telophase")):
        stage(c, (x, 0.88), 0.49, name, chromosomes=many)
        c.text((x, 0.14), words, pos="center")
