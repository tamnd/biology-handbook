"""C1, Chapter 13, fig:spindle-anatomy. A metaphase cell from the side. Two poles at the ends, three chromosomes as X
pairs in a row across the middle, each gripped at a small plate (the kinetochore) at its centromere. Three kinds of
spindle fibre, one colour because all are microtubules, told apart by their path and a label: pole to kinetochore,
pole to pole, and outward to the cell edge. A drawing of our own, schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_13 import CYTO, POLE, SPINDLE, chromo_x, fibre, pole

CODE = "C1"

LP, RP = (-2.9, 0), (2.9, 0)
YS = (1.0, 0.0, -1.0)   # the three chromosomes across the middle


def oval(c, rx, ry, n=120):
    a = np.linspace(0, 2 * np.pi, n)
    c.polygon([(rx * np.cos(t), ry * np.sin(t)) for t in a], color="ink", width=1.3, fill=tint(CYTO, 0.85))


@figure("c1-13-spindle-anatomy", size=(4.77, 2.9),
        alt="A metaphase cell seen from the side, an oval with a pole at each end drawn as a star. Three chromosomes, "
            "each a joined X with a small plate at its centromere, line up in a row across the middle. Fine straight "
            "fibres run from each pole to the plate of each chromosome, labelled pole to kinetochore. Two fibres run "
            "straight from pole to pole across the middle, labelled pole to pole. Short fibres fan out from each pole "
            "to the cell edge, labelled outward. The spindle is wide in the middle and narrow at the poles.")
def spindle_anatomy(c):
    oval(c, 3.35, 1.75)

    # pole-to-pole fibres across the middle
    for dy in (0.42, -0.42):
        fibre(c, (LP[0] + 0.2, dy), (RP[0] - 0.2, dy), width=0.8)
    c.text((0, 0.58), "pole to pole", pos="above", color=SPINDLE, size="footnotesize")

    # pole-to-kinetochore fibres, gripping each chromosome at its plate
    for y in YS:
        fibre(c, LP, (-0.13, y), width=0.8)
        fibre(c, RP, (0.13, y), width=0.8)
    for y in YS:
        chromo_x(c, (0, y), h=0.32, spread=0.16, width=2.6, plate=True)
    c.text((-1.5, 1.35), "pole to kinetochore", pos="above", color=SPINDLE, size="footnotesize")
    c.arrow((-1.5, 1.2), (-0.9, 0.2), color=SPINDLE, width=0.7)

    # outward (astral) fibres from each pole to the cell edge
    for px, sgn in ((LP[0], -1), (RP[0], 1)):
        for dy in (-0.7, 0.0, 0.7):
            fibre(c, (px, 0), (px + sgn * 0.5, dy), width=0.8)
    c.text((2.9, -1.35), "outward", pos="below", color=SPINDLE, size="footnotesize")

    pole(c, LP, reach=0.45)
    pole(c, RP, reach=0.45)
    c.text((LP[0], 1.1), "pole", pos="above", color=POLE, size="footnotesize")
    c.text((RP[0], 1.1), "pole", pos="above", color=POLE, size="footnotesize")
