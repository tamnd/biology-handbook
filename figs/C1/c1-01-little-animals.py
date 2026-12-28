"""C1, Chapter 1, fig:little-animals. The kinds of thing Leeuwenhoek described in a drop of water, redrawn, in a round

field of view. Lengths in micrometres.
"""

import math

from _c1_kit import lines, slipper
from _c1_01 import CODE, field, w  # noqa: F401
from bhb.figlib import bio, figure

FIELD_R = 215.0
BAR = 50.0
LIMIT = 1.35          # the smallest points the Utrecht lens tells apart (cocquyt2021)
assert BAR == 50 and LIMIT < 2


@figure("c1-01-little-animals", size=(w(0.85), 3.3),
        alt="A round field of view, as through a single lens. In it a slipper-shaped ciliate with fine hairs, a round"
            " green single-celled alga, a short thread of a few cells, and many small rods and dots near the edge. The"
            " smallest dots are ringed in the accent colour and marked near the limit of this lens, about 1.35"
            " micrometres. A scale bar of fifty micrometres.")
def little_animals(c):
    field(c, (0, 0), FIELD_R)
    slipper(c, -70, 55, 125, 46, 12, hair=7)                        # a Paramecium-like ciliate
    c.circle((60, 80), 16, color="ink", width=1.2)                 # a green single-celled alga
    for k in range(5):                                             # the chloroplasts, as texture
        c.point((60 + 7 * math.cos(k), 80 + 7 * math.sin(k * 1.7)), color="muted", r=1.0)
    for k in range(4):                                             # a thread of a few cells
        c.circle((20 + k * 11, -70), 5.5, color="ink", width=0.9)
    rods = [(105, 0), (113, -14), (97, 20), (-10, -150), (140, -70), (-150, -60), (90, -130)]
    for rx, ry in rods:                                            # rod bacteria, at the edge
        c.rounded_rect(rx - 2.2, ry - 0.6, rx + 2.2, ry + 0.6, 0.55, color="ink", width=0.8)
    for dx, dy in ((157, 32), (170, 21), (162, 46), (178, 38)):    # the smallest, near the limit
        c.point((dx, dy), r=1.1)
    c.circle((168, 33), 22, color="accent", width=1.6)
    c.segment((190, 36), (FIELD_R + 14, 60), color="muted", width=0.6)
    lines(c, (FIELD_R + 14, 66), "near the limit\\\\of this lens,\\\\about 1.35 µm", pos="right", align="left")
    bio.scale_bar(c, (FIELD_R - BAR - 10, -FIELD_R + 6), BAR)
