"""C1, Chapter 11, fig:plant-wall. Two plant cells, their walls pierced by living channels that join the insides,
with the glue of the middle lamella between the walls. One channel is drawn large. A drawing of our own, not to
scale.

Size limit about 1 kDa [alberts2023]."""


import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_11 import MATRIX, MEMBRANE, PORE, SMALL, box, cell, lead

CODE = "C1"


@figure("c1-11-plant-wall", size=(4.5, 3.2), aspect="equal",
        alt="Two plant cells side by side, each with a thick wall. Between the two walls is a thin shared layer, the "
            "middle lamella, marked as the glue. Several narrow channels cross both walls and join the insides. One "
            "channel is drawn large below: the plasma membrane runs through it unbroken, with a thin tube of "
            "endoplasmic reticulum down its centre and a narrow sleeve around it.")
def plant_wall(c):
    inches(c, 4.5, 3.2)
    m, wall, glue = 1.95, 0.22, 0.05        # the middle between the cells; one wall; half the shared layer
    y0, y1 = 1.72, 2.72
    pale = tint(PORE, 0.9)
    for way in (-1, 1):
        a, b = sorted((m + way * glue, m + way * 1.6))
        box(c, a, y0 - 0.0, b, y1, fill=tint(MATRIX, 0.65), color=None)
        u, v = sorted((m + way * (glue + wall), m + way * 1.6))
        box(c, u, y0 + 0.14, v, y1 - 0.14, fill=pale, color=None)
        c.path([(m + way * 1.6, y0 + 0.14), (m + way * (glue + wall), y0 + 0.14), (m + way * (glue + wall), y1 - 0.14), (m + way * 1.6, y1 - 0.14)],
               color=MEMBRANE, width=1.4)
        for y in (y0, y1):
            c.segment((m + way * glue, y), (m + way * 1.6, y), color=MATRIX, width=1.0)
        c.text((m + way * 1.0, 2.2), "cell", pos="center", color="mutedtext")
    box(c, m - glue, y0, m + glue, y1, fill=tint("accent", 0.5), color="accent", width=0.7)
    ways = (1.98, 2.22, 2.46)
    for y in ways:
        box(c, m - glue - wall - 0.012, y - 0.03, m + glue + wall + 0.012, y + 0.03, fill=pale, color=None)
        for s in (-1, 1):
            c.segment((m - glue - wall, y + s * 0.03), (m + glue + wall, y + s * 0.03), color=MEMBRANE, width=1.2)
    lead(c, (1.95, 2.9), (1.95, 2.72))
    c.text((1.95, 2.88), "middle lamella (glue)", pos="above", color="accent", gap=0.5)
    lead(c, (3.62, 2.65), (3.4, 2.65))
    c.text((3.64, 2.65), "wall", pos="right", color=MATRIX, gap=0)
    lead(c, (3.62, 2.22), (m + 0.27, 2.46))
    c.text((3.64, 2.22), "channels", pos="right", color=PORE, gap=0)
    # One channel, drawn large: the membrane of both cells runs through it, a thin tube of ER down the middle.
    h, x0, x1, a, b, y = 0.16, 0.35, 3.55, 1.1, 2.8, 0.72
    lo, hi = 0.12, 1.32
    for y2, yy in ((hi, ways[0] - 0.05), ):
        c.segment((a, y2), (m - glue - wall, yy), color="muted", width=0.6, dash="dashed")
        c.segment((b, y2), (m + glue + wall, yy), color="muted", width=0.6, dash="dashed")
    box(c, x0, lo, x1, hi, fill=pale, color=None)
    for s, e in ((lo, y - h), (y + h, hi)):
        box(c, a, s, b, e, fill=tint(MATRIX, 0.65), color=None)
        box(c, m - 0.12, s, m + 0.12, e, fill=tint("accent", 0.5), color=None)
    for s, e in ((-1, lo), (1, hi)):
        c.path([(a - 0.02, e), (a - 0.02, y + s * h), (b + 0.02, y + s * h), (b + 0.02, e)], color=MEMBRANE, width=1.8)
    tube = [(x0, y - 0.13), (a - 0.25, y - 0.12), (a, y - 0.045), (b, y - 0.045), (b + 0.25, y - 0.12), (x1, y - 0.13)]
    low = shape.spline(np.array(tube))
    c.polygon(np.vstack([low, (low * [1, -1] + [0, 2 * y])[::-1]]), fill=tint("energy", 0.6), color=None)
    for s in (1, -1):
        c.polyline(low if s == 1 else low * [1, -1] + [0, 2 * y], color="energy", width=1.3)
    c.circle((1.45, y + 0.1), 0.035, fill=tint(SMALL, 0.35), color=SMALL, width=0.8)
    c.arrow((1.5, y + 0.1), (2.5, y + 0.1), color=SMALL, width=1.0)
    for v, words, q, col in ((1.2, "plasma\\\\membrane", (b + 0.03, 1.12), MEMBRANE), (0.72, "tube of ER", (3.4, 0.72), "energy"), (0.28, "wall", (b - 0.1, 0.28), MATRIX)):
        lead(c, (3.62, v), q)
        lines(c, (3.64, v), words, pos="right", align="left", color=col, gap=0)
