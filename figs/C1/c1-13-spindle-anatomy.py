"""C1, Chapter 13, fig:spindle-anatomy. A metaphase cell from the side. Two poles at the ends, three chromosomes as X
pairs in a row across the middle, each gripped at a small plate (the kinetochore) at its centromere. Three kinds of
spindle fibre, one colour because all are microtubules, told apart by their path and a label: pole to kinetochore,
pole to pole, and outward to the cell edge. A drawing of our own, schematic, not to scale."""

import math

import numpy as np

from _c1_kit import Part, inches, lines
from bhb.figlib import figure, tint
from _c1_13 import CELL, CHROMO, POLE, SET, SPINDLE, fibre, lead, outline, pair, pole


CODE = "C1"

LP, RP = (-2.9, 0), (2.9, 0)
YS = (1.0, 0.0, -1.0)   # the three chromosomes across the middle


def oval(c, rx, ry, n=120):
    a = np.linspace(0, 2 * np.pi, n)
    c.polygon([(rx * np.cos(t), ry * np.sin(t)) for t in a], color="ink", width=1.3, fill=tint(CYTO, 0.85))


@figure("c1-13-spindle-anatomy", size=(4.81, 3.1),
        alt="A metaphase cell seen from the side, an oval with a pole at each end drawn as a star. Three chromosomes, "
            "each a joined X with a small plate at its centromere, line up in a row across the middle. Fine straight "
            "fibres run from each pole to the plate of each chromosome, labelled pole to kinetochore. Two fibres run "
            "straight from pole to pole across the middle, labelled pole to pole. Short fibres fan out from each pole "
            "to the cell edge, labelled outward. The spindle is wide in the middle and narrow at the poles.")
def spindle_anatomy(c):
    inches(c, 4.81, 3.1)
    m = (2.35, 1.5)
    r = 0.92
    c.polygon(np.array(outline(1.5, 1.04)) + m, fill=CELL, color="ink", width=1.4)
    left, right = (m[0] - 1.05, m[1]), (m[0] + 1.05, m[1])
    for s, p in ((-1, left), (1, right)):
        for a in (125, 152, 180, 208, 235):                  # to the skin of the cell
            u = np.array([-s * math.cos(math.radians(a)), math.sin(math.radians(a))])
            k = next(k for k in np.linspace(0, 1.2, 200) if ((p[0] + k * u[0] - m[0]) / 1.46) ** 2 + ((k * u[1]) / 1.0) ** 2 > 1)
            c.segment(p, (p[0] + k * u[0], p[1] + k * u[1]), color=SPINDLE, width=0.9, dash="dotted")
        for v in (0.96, -0.9):                             # past the plate, toward the other pole
            c.spline([p, (m[0] + s * 0.55, m[1] + v * 0.72), (m[0], m[1] + v + 0.02 * s), (m[0] - s * 0.4, m[1] + v * 0.84)],
                     color=SPINDLE, width=0.9, dash="dashed")
        for long, col, y in SET:
            for e in (-0.022, 0.022):
                c.segment((p[0], p[1] + e), (m[0] + s * 0.1, m[1] + y * r + e), color=SPINDLE, width=0.8)
    d = Part(c, m, r)
    for long, col, y in SET:
        pair(d, (0, y), long, 0, CHROMO, 0.085, plate=True, open=0.06)
    for p in (left, right):
        c.circle(p, 0.075, color=POLE, width=1.1, fill=tint(POLE, 0.35))
    for p, words, pos, a, b in (
            ((0.45, 2.45), "pole", "above", (0.5, 2.44), (left[0] - 0.05, left[1] + 0.07)),
            ((4.2, 2.45), "pole", "above", (4.15, 2.44), (right[0] + 0.05, right[1] + 0.07)),
            ((0.47, 0.5), r"fibre to the\\cell edge", "below", (0.5, 0.5), (left[0] - 0.24, left[1] - 0.12)),
            ((1.5, 2.72), r"fibre to a\\kinetochore", "above", (1.6, 2.7), (m[0] - 0.42, m[1] + 0.3)),
            ((3.05, 2.72), "chromosome", "above", (2.9, 2.7), (m[0] + 0.1, m[1] + 0.62)),
            ((4.2, 0.5), "kinetochore", "below", (4.0, 0.5), (m[0] + 0.12, m[1] - 0.42)),
            ((2.35, 0.3), "fibre from pole to pole", "below", (2.0, 0.3), (m[0] - 0.32, m[1] - 0.76))):
        lead(c, a, b)
        lines(c, p, words, pos=pos)
