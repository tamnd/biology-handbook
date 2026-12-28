"""F3, Chapter 13, fig:f3-13-aromatic-ring. Benzene in three drawings, its shared ring of electrons from the side,
and the rule."""

import math

import numpy as np
from _f3_kit import CODE, both, hexagon, inch, lines  # noqa: F401
from bhb.figlib import BACK, FILL, figure, tint


@figure("f3-13-aromatic-ring",
    size=(5.29, 2.6),
    alt="Three parts. On the left, benzene drawn three ways: the first Kekulé hexagon with three double"
    " bonds, a double-headed resonance arrow, the second Kekulé hexagon with the double bonds shifted"
    " round, then a hexagon with a circle inside for the shared ring of electrons. In the middle, a side"
    " view of the flat hexagon with a p orbital drawn as a dumbbell above and below each carbon, the lobes"
    " joining into one ring above the plane and one below, labelled the shared ring of electrons. On the"
    " right, a short checklist: flat ring, every atom offers a p orbital, and the shared electrons number"
    " 4n+2, that is 2, 6 or 10. A caption reads a flat ring with a full cycle of 4n+2 shared electrons is"
    " aromatic and steady.")
def aromatic_ring(c):
    inch(c)

    def kekule(x, y, k, r=0.24):
        p = hexagon(c, (x, y), r, width=1.1)
        for i in range(3):
            u, v = p[(2 * i + k) % 6], p[(2 * i + 1 + k) % 6]
            o = np.array([x, y])
            d = 0.18 * (o - (u + v) / 2)
            c.segment(u + d + 0.12 * (v - u), v + d - 0.12 * (v - u), width=1.1)

    kekule(0.25, 0.4, 0)
    c.arrow((0.6, 0.4), (0.95, 0.4), both=True, width=1.0)
    kekule(1.3, 0.4, 1)
    hexagon(c, (0.78, -0.3), 0.24, circle=True, width=1.1)
    c.text((0.78, -0.75), "one shared ring", pos="center", color="accent")
    o, rx, ry = np.array([2.6, 0.02]), 0.62, 0.2
    ring = [o + (rx * math.cos(math.radians(60 * k + 10)), ry * math.sin(math.radians(60 * k + 10))) for k in range(6)]

    def oval(y, s=1.0, **kw):
        t = np.linspace(0, 2 * math.pi, 60)
        c.path([(o[0] + s * rx * math.cos(a), o[1] + y + s * ry * math.sin(a)) for a in t], closed=True, **kw)

    for s in (1, -1):
        oval(0.3 * s, 1.17, color="accent", fill=tint("accent", 0.8), width=1.0, layer=BACK)
        oval(0.3 * s, 0.6, color="accent", fill="white", width=0.8, layer=BACK)
    for p in ring:
        for s in (1, -1):
            t = np.linspace(0, 2 * math.pi, 30)
            c.path(
                [p + (0.062 * math.sin(a), s * (0.15 - 0.13 * math.cos(a))) for a in t],
                closed=True,
                color="dna",
                fill=tint("dna", 0.6),
                width=0.7,
                layer=FILL,
            )
    c.polygon([tuple(p) for p in ring], color="ink", width=1.4)
    for p in ring:
        c.circle(p, 0.035, fill="ink", color="ink")
    lines(c, (2.6, -0.75), "the shared ring|of electrons", pos="center", color="accent")
    lines(c, (3.62, 0.5), "a ring is aromatic when", pos="right", align="left", gap=0, color="accent")
    for y, words in (
        (0.2, "it is flat"),
        (-0.12, "every atom offers|a p orbital"),
        (-0.52, "it shares 4n+2 electrons:|2, 6 or 10"),
    ):
        c.circle((3.68, y), 0.03, fill="ink", color="ink")
        lines(c, (3.78, y), words, pos="right", align="left", gap=0)
    c.text(
        (2.6, -1.13),
        "a flat ring with a full cycle of 4n+2 shared electrons is aromatic and steady",
        pos="center",
        color="muted",
    )
