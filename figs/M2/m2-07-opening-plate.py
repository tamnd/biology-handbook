"""M2, Chapter 7, fig:m2-07-opening-plate. A fold of the inner membrane with the chain and ATP synthase, to scale."""

import numpy as np
from _m2_07 import CYTC, I, II, III, IV, RED, SYN, inch, lines, membrane, protein, quinone
from bhb.figlib import figure

S = 0.0465  # inches for one nanometre
GAP = 20.0  # nm between the middles of the two membranes
XR = 80.5  # nm, the middle of the round rim


def at(x, y=0.0):
    return (S * x, S * y)


@figure(
    "m2-07-opening-plate",
    size=(5.35, 3.05),
    alt=(
        "A fold of the inner membrane cut across, drawn to scale. In its upper membrane stand from left to right: complex I, a"
        " large L whose arm points up into the matrix, then the smaller complexes II, III and IV. Red dots, the groups that carry"
        " electrons, run through them. Two ubiquinones lie in the membrane and cytochrome c lies under it between III and IV."
        " At the round rim of the fold on the right, two ATP synthases point outwards like mushrooms. A bar shows 10 nanometres."
    ))
def draw(c):
    inch(c)
    a = np.radians(np.linspace(90, -90, 40))
    rim = [(XR + GAP / 2 * np.cos(t), -GAP / 2 + GAP / 2 * np.sin(t)) for t in a]
    way = [(-1.5, 0.0), (20, 0.0), (40, 0.0), (60, 0.0)] + rim + [(60, -GAP), (40, -GAP), (20, -GAP), (-1.5, -GAP)]
    membrane(c, [at(*p) for p in way], S)
    x1, x2, x3, x4 = 13.0, 34.6, 49.8, 67.6
    protein(c, I, at(x1), S)
    protein(c, II, at(x2), S)
    protein(c, III, at(x3), S)
    protein(c, IV, at(x4), S)
    protein(c, CYTC, at(59.4, -5.2), S)
    for deg in (42, -42):
        t = np.radians(deg)
        protein(c, SYN, at(XR + GAP / 2 * np.cos(t), -GAP / 2 + GAP / 2 * np.sin(t)), S, turn=deg - 90)
    for x in (27.4, 39.7):
        quinone(c, at(x, 0.6), S)
    lines(c, at(2.4, 19.3), "complex I", pos="right", align="left")
    lines(c, at(x2, 11.3), "II")
    lines(c, at(x3, 12.2), "III")
    lines(c, at(x4, 8.4), "IV")
    c.segment(at(40.6, -0.9), at(39.2, -7.6), color="ink", width=0.6, layer=7)
    lines(c, at(37.6, -9.3), "ubiquinone", color=RED)
    c.segment(at(59.4, -7.2), at(59.4, -9.9), color="ink", width=0.6, layer=7)
    lines(c, at(59.4, -11.7), r"cytochrome \textit{c}", color=RED)
    lines(c, at(75, 17.5), "ATP synthase")
    lines(c, at(12.5, -12.3), "inside the fold", color="muted")
    lines(c, at(13.0, -26.5), "matrix", color="muted")
    y = -28.0
    c.segment(at(44, y), at(54, y), width=1.6)
    for x in (44, 54):
        c.segment(at(x, y - 0.6), at(x, y + 0.6), width=1.0)
    c.text(at(55.2, y), r"10\,nm", pos="right")
