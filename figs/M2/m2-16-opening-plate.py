"""M2, Chapter 16, fig:m2-16-opening-plate. A card with five spots of blood, and two lines that are read from it."""

import numpy as np
from _m2_16 import BLOOD, DRY, GREY, PAPER, bend, drop, inch, lines
from bhb.figlib import figure


def paper(c, x, y, w=1.9, h=2.55):
    """The card: lines for a name and an hour, left empty, and five rings, each filled with one drop."""
    c.rounded_rect(x, y, x + w, y + h, 0.05, fill=PAPER, color="ink", width=1.2)
    for k, long in enumerate((1.5, 1.1, 1.35)):
        c.segment((x + 0.2, y + h - 0.3 - 0.24 * k), (x + 0.2 + long, y + h - 0.3 - 0.24 * k), color=GREY, width=0.9)
    spots = [(0.42, 1.12), (0.95, 1.12), (1.48, 1.12), (0.68, 0.52), (1.22, 0.52)]
    for k, (u, v) in enumerate(spots):
        c.circle((x + u, y + v), 0.215, n=48, color=GREY, width=0.9, dash="densely dashed")
        drop(c, x + u, y + v, 0.175, seed=k + 3)
    u, v = spots[2]
    c.circle((x + u - 0.02, y + v + 0.02), 0.062, n=24, fill="white", color=DRY, width=0.7, layer=6)
    return x + u - 0.02, y + v + 0.02


def reading(c, x, y, words, peaks):
    """One line from the machine: two peaks on a flat ground."""
    t = np.linspace(0, 2.2, 400)
    line = 0.012 * np.sin(37 * t) * np.sin(11 * t)
    for m, h in zip((0.65, 1.55), peaks, strict=True):
        line = line + h * np.exp(-(((t - m) / 0.045) ** 2))
    c.path(np.stack([x + t, y + line], axis=1), color="accent" if peaks[0] > 0.6 else "ink", width=1.2)
    c.text((x + 0.92, y + 0.72), words, pos="right")


@figure(
    "m2-16-opening-plate",
    size=(5.35, 2.85),
    alt=(
        "Left: a paper card with three empty lines at the top and five dashed rings, each filled with a dried spot of blood. A"
        " small round hole is punched in the third spot, and an arrow takes the small disc to the right. Right: two lines from"
        " the machine, one above the other. A usual card has two low peaks, one for phenylalanine and one for tyrosine. This"
        " card has a high peak for phenylalanine and a lower one for tyrosine."
    ))
def plate(c):
    inch(c)
    hole = paper(c, 0, 0.1)
    c.circle((2.3, 1.62), 0.062, n=24, fill=BLOOD, color=DRY, width=0.7, layer=6)
    bend(c, np.add(hole, (0.09, 0.03)), (2.22, 1.6), 0.12, color="accent", width=1.3)
    lines(c, (2.33, 1.28), "one|disc")
    x = 2.95
    reading(c, x, 1.72, "a usual card", (0.3, 0.32))
    reading(c, x, 0.35, "this card", (0.86, 0.17))
    for m, w in ((0.65, "phenylalanine"), (1.55, "tyrosine")):
        c.text((x + m, 0.15), w)
        c.text((x + m, 1.52), w)
    c.path([(2.42, 1.7), (2.62, 1.7), (2.62, 1.9), (2.88, 1.9)], color="muted", width=1.0, arrow="->")
    c.path([(2.42, 1.54), (2.62, 1.54), (2.62, 0.55), (2.88, 0.55)], color="muted", width=1.0, arrow="->")
