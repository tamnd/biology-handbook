"""C1, Chapter 12, fig:opening-plate. One molecule, sent once, reaches many organs at once, and at each cell it
speaks through the skin, from outside. The adrenal gland on a kidney pours a cloud of signal molecules into the blood; they
reach the heart, the liver and the lungs. To the side, one heart cell is drawn much larger: a single signal molecule
sits on a receptor in its skin, and a chain of arrows runs from the receptor to a small machine that makes the cell
contract. No signal molecule is ever inside the cell. A clock reads about one second. A schematic of our own, not to
scale.

Numbers: about one second, from ev:heart-rate-timing."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import bio, figure, tint
from bhb.figlib import bio
from bhb.figlib import tint
from _c1_12 import ENERGY, RESPONSE, SIGNAL, box, clock, dot, fibres, lead, patch, pocket, seven, wide7


CODE = "C1"


@figure("c1-12-opening-plate", size=(5.3, 3.4),
        alt="On the left, a schematic person. An adrenal gland on a kidney releases a cloud of rust-red signal "
            "molecules into the blood, which reach the heart, the liver and the lungs. A clock reads about one "
            "second. On the right, one heart cell is drawn much larger: a single signal molecule sits in a receptor "
            "in its skin, outside the cell, and a chain of three arrows runs down from the receptor to a small machine "
            "that makes the cell contract. No signal molecule is inside the cell.")
def opening_plate(c):
    inches(c, 5.3, 3.4)
    mid, s = 1.42, 0.032
    at = lambda p: (mid + float(p[0]) * s, 0.02 + float(p[1]) * s)
    bio.person(c, at=(mid, 0.02), level=3, long=100 * s)
    gland = at((5.75, 64.4))
    cap = np.array([(-0.075, -0.02), (0.0, 0.055), (0.075, -0.01), (0.03, -0.035), (-0.03, -0.035)])
    c.polygon(cap + gland, fill=ENERGY, color="ink", width=0.7)
    # The vessel from the gland to the heart, with the cloud of dots; more dots have come to the liver and the lungs.
    for p in ((6.6, 67.0), (5.6, 67.6), (6.4, 69.2), (5.0, 69.6), (5.8, 71.0), (4.4, 71.8), (2.6, 72.6), (1.0, 73.8), (5.4, 76.5), (4.0, 78.4), (-4.4, 73.5), (-5.6, 71), (-4.6, 77), (-2.6, 66.2), (-5.0, 65.2), (-4.4, 62.6), (0.2, 67.0)):
        c.circle(at(p), 0.028, fill=tint(SIGNAL, 0.1), color="white", width=0.4)
    for y, words, q in ((2.62, "lungs", (-5.8, 78)), (2.08, "liver", (-6.6, 65.5))):
        lead(c, (0.5, y), at(q))
        c.text((0.47, y), words, pos="left", gap=0)
    lead(c, (2.2, 1.82), (gland[0] + 0.05, gland[1] - 0.03))
    c.text((2.23, 1.82), "adrenal gland", pos="right", color=ENERGY, gap=0)
    clock(c, (0.3, 3.0), 0.22)
    c.text((0.56, 3.0), "1 s", pos="right", gap=0)
    # One heart cell, drawn large.
    x0, x1, y0, y1, y = 3.35, 5.12, 0.42, 2.98, 2.25
    for p, q in (((3.0, 74.8), (x0, y1)), ((3.4, 70.6), (x0, y0))):
        c.segment(at(p), q, color="muted", width=0.6, dash="dashed")
    patch(c, x0, x1, y0, y1, y, [(4.24 - wide7(), 4.24 + wide7())])
    box(c, x0, y0, x1, y1, color="muted", width=0.8)
    m = 4.24
    seven(c, m, y, lit=True)
    dot(c, pocket(m, y))
    for p in ((3.62, 2.8), (3.95, 2.72), (4.72, 2.82), (4.92, 2.6)):
        dot(c, p, 0.05)
    way = [(m, 1.92), (m - 0.18, 1.62), (m + 0.14, 1.36), (m - 0.04, 1.06)]
    for k in range(3):
        c.arrow(way[k], way[k + 1], color="ink", width=1.4)
        if k:
            c.circle(way[k], 0.04, fill=tint("ink", 0.6), color="ink", width=0.7)
    fibres(c, m, 0.9, long=0.9, n=4)
    c.text((m, 0.65), "beats faster", pos="below", color=RESPONSE, gap=0)
    lines(c, (m, y1 + 0.02), "one heart cell, enlarged", pos="above", gap=1)
    c.text((m, y0 - 0.03), "the signal stays outside", pos="below", color=SIGNAL, gap=1)
