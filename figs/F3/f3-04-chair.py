"""F3, Chapter 4, fig:chair. The chair of cyclohexane, a ring of six carbon atoms. Each carbon has one axial bond,
straight up or down, and one equatorial bond, out around the rim. The ring flips to the other chair, and the flip
swaps every axial bond for an equatorial one."""

import numpy as np

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure

# The six ring carbons of the classic chair, drawn as a tilted band: C2 is the raised head, C5 the dropped foot.
RING = np.array([
    (-1.5,  0.15),   # C1
    (-0.5,  0.55),   # C2
    (0.5,  0.15),    # C3
    (1.5, -0.25),    # C4
    (0.5, -0.65),    # C5
    (-0.5, -0.25),   # C6
])
CENTRE = RING.mean(axis=0)

# Axial bonds are vertical and alternate up, down round the ring. The up carbons are C2, C4, C6 (indices 1, 3, 5).
AX_UP = {1, 3, 5}
AX_LEN, EQ_LEN = 0.62, 0.64


def draw_ring(c, dx):
    pts = [(x + dx, y) for x, y in RING]
    c.polygon(pts, color="ink", width=1.4)
    return pts


def substituents(c, dx, axial_up_set):
    for i, (x, y) in enumerate(RING):
        px, py = x + dx, y
        up = i in axial_up_set
        # axial: straight up or down
        ay = AX_LEN if up else -AX_LEN
        c.segment((px, py), (px, py + ay), color="accent", width=1.3)
        # equatorial: outward from the centre, tilted opposite to the axial
        rad = np.array([x - CENTRE[0], y - CENTRE[1]], float)
        rad = rad / np.linalg.norm(rad)
        eq = np.array([rad[0], -0.45 if up else 0.45])
        eq = eq / np.linalg.norm(eq)
        c.segment((px, py), (px + EQ_LEN * eq[0], py + EQ_LEN * eq[1]), color="muted", width=1.1)


@figure("f3-04-chair", size=(w(1), 2.4),
        alt="Two drawings of the cyclohexane chair side by side, joined by a double-headed arrow labelled ring flip."
            " In each, six carbon atoms form a folded ring that looks like a tilted band, with one corner raised and"
            " the opposite corner dropped. From each carbon two bonds point off the ring. The axial bonds point"
            " straight up or straight down, drawn in the accent colour, and alternate up, down round the ring. The"
            " equatorial bonds point outward around the rim, drawn in grey. A note says in the flip every axial bond"
            " becomes equatorial and every equatorial bond becomes axial.")
def chair(c):
    draw_ring(c, -3.1)
    substituents(c, -3.1, AX_UP)
    c.text((-3.1, -2.0), "one chair", pos="center", size="footnotesize")
    c.label((-3.1 + RING[1][0], RING[1][1] + AX_LEN), r"\text{axial}", pos="above", size="footnotesize",
            color="accent", math=False)

    draw_ring(c, 3.1)
    substituents(c, 3.1, {0, 2, 4})          # the flip: the other three carbons are now axial-up
    c.text((3.1, -2.0), "the other chair", pos="center", size="footnotesize")

    c.arrow((-1.4, 0.0), (1.4, 0.0), color="ink", width=1.0, both=True)
    c.text((0.0, 0.55), "ring flip", pos="center", size="footnotesize")
    c.text((0.0, -2.0), "axial becomes equatorial", pos="center", size="footnotesize", color="mutedtext")
