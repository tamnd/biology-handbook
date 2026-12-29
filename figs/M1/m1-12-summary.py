"""M1, Chapter 12, fig:m1-12-summary. The three enzymes of the chapter side by side: the bond, the group that attacks,
the group that moves the proton, and the stage on the way."""

import numpy as np
from _m1_12 import ENZ, MINUS, PLUS, POLAR, SUB, card, inch, lines
from bhb.figlib import figure, tint

WIDE, TOP, FOOT = 1.42, 2.62, 0.0
ROWS = (("bond", 1.60), ("attacks", 1.14), ("moves the|proton", 0.68), ("halfway", 0.22))


def body(c, x, y):
    """The enzyme with its cleft."""
    c.spline([(x - 0.52, y + 0.06), (x - 0.26, y + 0.16), (x - 0.15, y - 0.06), (x + 0.15, y - 0.06), (x + 0.26, y + 0.16),
              (x + 0.52, y + 0.06), (x + 0.44, y - 0.24), (x, y - 0.30), (x - 0.44, y - 0.24)], closed=True, color=ENZ,
             width=0.8, fill=tint(ENZ, 0.75))


def peptide(c, x, y):
    for k in range(-2, 3):
        c.circle((x + 0.17 * k, y + 0.18), 0.07, fill=tint(SUB, 0.6), color=SUB, width=0.8)
    c.circle((x, y + 0.01), 0.055, fill=POLAR, color=ENZ, width=0.8)


def sugar(c, x, y):
    r = 0.095
    for k in range(-2, 3):
        c.path([(x + 0.21 * k + r * np.cos(a), y + 0.19 + r * np.sin(a)) for a in np.arange(6) * np.pi / 3], closed=True,
               fill=tint(SUB, 0.6), color=SUB, width=0.8)
    c.circle((x, y + 0.01), 0.055, fill=MINUS, color=ENZ, width=0.8)


def gas(c, x, y):
    c.circle((x, y + 0.0), 0.065, fill=tint("ink", 0.7), color="ink", width=0.8)
    for d in (-0.11, 0.11):
        c.circle((x + d, y + 0.21), 0.07, fill=tint(SUB, 0.75), color=SUB, width=0.8)
    c.circle((x, y + 0.21), 0.075, fill=tint(SUB, 0.3), color=SUB, width=0.8)


@figure("m1-12-summary", size=(5.29, 2.9),
        alt="Three columns. Chymotrypsin: a peptide bond, attacked by serine 195, with histidine 57 as the proton"
            " mover and the acyl-enzyme as the halfway stage. Lysozyme: the bond between two sugar rings, attacked by"
            " aspartate 52, with glutamic acid 35 as the proton mover and the sugar on aspartate 52 as the halfway"
            " stage. Carbonic anhydrase: carbon dioxide, attacked by the hydroxide on the zinc, with histidine 64 as"
            " the proton mover and bicarbonate on the zinc as the halfway stage.")
def draw(c):
    inch(c)
    for word, y in ROWS:
        lines(c, (0.36, y), word, pos="center", color="muted")
        if y < 1.5:
            c.path([(0.0, y + 0.23), (0.80 + 3 * WIDE + 0.10, y + 0.23)], color="light", width=0.6)
    for k, (name, icon, words) in enumerate((
            ("chymotrypsin", peptide, ("peptide|bond", "serine 195", "histidine 57", "acyl-enzyme")),
            ("lysozyme", sugar, ("bond between|two sugars", "aspartate 52", "glutamic|acid 35", "sugar on|aspartate 52")),
            ("carbonic anhydrase", gas, ("none: adds|to carbon dioxide", "hydroxide|on zinc", "histidine 64",
                                         "bicarbonate|on zinc")))):
        x = 0.80 + WIDE * (k + 0.5) + 0.05 * k
        card(c, x - WIDE / 2, FOOT - 0.02, x + WIDE / 2, TOP + 0.08)
        body(c, x, 2.15)
        icon(c, x, 2.15)
        c.text((x, TOP - 0.06), name, pos="center", size="small")
        for (_, y), w in zip(ROWS, words, strict=True):
            lines(c, (x, y), w, pos="center")
