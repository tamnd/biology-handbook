"""M2, Chapter 6, fig:m2-06-exits. Parts that leave the ring for building, and the way that fills it up again."""

import numpy as np
from _m2_06 import coin, disc, inch, lines
from bhb.figlib import figure

A, B = 1.05, 0.8
RING = [("oxaloacetate", 118), ("citrate", 52), ("2-oxoglutarate", -28), ("succinyl-CoA", -118)]
HALF = {"oxaloacetate": 0.42, "citrate": 0.26, "2-oxoglutarate": 0.47, "succinyl-CoA": 0.44}


def at(deg, k=1.0):
    t = np.radians(deg)
    return np.array([k * A * np.cos(t), k * B * np.sin(t)])


@figure(
    "m2-06-exits",
    size=(5.3, 3.1),
    alt=(
        "A ring that runs clockwise, with four names on it: oxaloacetate, citrate, 2-oxoglutarate and succinyl-CoA. Dashed arrows"
        " leave it: from citrate to fatty acids, from 2-oxoglutarate to glutamate, from succinyl-CoA to haem, from oxaloacetate to"
        " aspartate and glucose. One thick coloured arrow comes in from pyruvate at the upper left to oxaloacetate, with an open disc"
        " for bicarbonate and a coin for ATP beside it."
    ))
def exits(c):
    inch(c)
    for (a, p), (b, q) in zip(RING, RING[1:] + [(RING[0][0], RING[0][1] - 360)], strict=True):
        gap = {("oxaloacetate", "citrate"): (27, 16), ("citrate", "2-oxoglutarate"): (12, 13),
               ("2-oxoglutarate", "succinyl-CoA"): (14, 28), ("succinyl-CoA", "oxaloacetate"): (28, 12)}[a, b]
        c.path(np.array([at(t) for t in np.linspace(p - gap[0], q + gap[1], 40)]), width=1.5, arrow="->")
    for name, deg in RING:
        c.text(at(deg), name)
    way = dict(width=1.1, arrow="->", dash="densely dashed", color="ink")
    x, y = at(52)
    c.path([(x + 0.24, y + 0.06), (1.42, 1.0)], **way)
    c.text((1.47, 1.04), "fatty acids", pos="right", gap=0)
    x, y = at(-28)
    c.path([(x + 0.5, y - 0.02), (1.75, -0.5)], **way)
    c.text((1.8, -0.52), "glutamate", pos="right", gap=0)
    x, y = at(-118)
    c.path([(x - 0.1, y - 0.12), (-0.78, -1.14)], **way)
    c.text((-0.83, -1.22), "haem", pos="left", gap=0)
    x, y = at(118)
    c.path([(x - 0.45, y - 0.09), (-1.45, 0.32)], **way)
    lines(c, (-1.5, 0.28), "aspartate,|glucose", pos="left", gap=0)
    c.path([(-1.3, 1.24), (-0.72, 0.86)], width=2.2, arrow="->", color="accent")
    c.text((-1.36, 1.3), "pyruvate", pos="left", gap=0, color="accent")
    disc(c, (-0.82, 1.3), None, 0.055)
    c.label((-0.74, 1.3), r"\mathrm{HCO_{3}^{-}}", pos="right", gap=0)
    coin(c, (-0.1, 1.3))
