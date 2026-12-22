"""C1, Chapter 1, fig:little-animals. The kinds of thing Leeuwenhoek described in a drop of water, redrawn, in a round

field of view. Lengths in micrometres.
"""

import math

from _c1_01 import CODE, field, w  # noqa: F401
from bhb.figlib import bio, figure

FIELD_R = 215.0
BAR = 50.0
LIMIT = 1.35          # the smallest points the Utrecht lens tells apart (cocquyt2021)
assert BAR == 50 and LIMIT < 2


def ciliate(c, centre, length):
    cx, cy = centre
    a = length / 2
    b = a * 0.42
    body = [(cx + a * 0.96 * math.cos(t) + a * 0.12 * math.sin(2 * t),
             cy + b * math.sin(t)) for t in [math.radians(k) for k in range(0, 360, 12)]]
    c.spline(body, closed=True, color="ink", width=1.2)
    for t in [math.radians(k) for k in range(0, 360, 14)]:          # the beating hairs
        px, py = cx + a * 0.96 * math.cos(t), cy + b * math.sin(t)
        nx, ny = math.cos(t), 0.8 * math.sin(t)
        n = math.hypot(nx, ny)
        c.segment((px, py), (px + 7 * nx / n, py + 7 * ny / n), color="muted", width=0.5)


@figure("c1-01-little-animals", size=(w(0.85), 3.3),
        alt="A round field of view, as through a single lens. In it a slipper-shaped ciliate with fine hairs, a round"
            " green single-celled alga, a short thread of a few cells, and many small rods and dots near the edge. The"
            " smallest dots are ringed in the accent colour and marked near the limit of this lens, about 1.35"
            " micrometres. A scale bar of fifty micrometres.")
def little_animals(c):
    field(c, (0, 0), FIELD_R)
    ciliate(c, (-70, 55), 120)                                      # a Paramecium-like ciliate
    c.circle((60, 80), 16, color="ink", width=1.2)                 # a green single-celled alga
    for k in range(5):                                             # the chloroplasts, as texture
        c.point((60 + 7 * math.cos(k), 80 + 7 * math.sin(k * 1.7)), color="muted", r=1.0)
    for k in range(4):                                             # a thread of a few cells
        c.circle((20 + k * 11, -70), 5.5, color="ink", width=0.9)
    rods = [(120, 10), (128, -4), (112, 30), (-10, -150), (150, -60)]
    for rx, ry in rods:                                            # rod bacteria, at the edge
        c.rounded_rect(rx - 2.2, ry - 0.6, rx + 2.2, ry + 0.6, 0.55, color="ink", width=0.8)
    dots = [(165, 40), (172, 25), (158, 55), (175, 5)]             # the smallest, near the limit
    for dx, dy in dots:
        c.point((dx, dy), r=1.1)
    c.circle((168, 32), 22, color="accent", width=1.6)
    c.segment((168, 54), (150, 120), color="muted", width=0.6)
    c.text((150, 122), "near the limit of this lens, about 1.35 \u00b5m", pos="above")
    bio.scale_bar(c, (FIELD_R - BAR - 10, -FIELD_R - 12), BAR)
