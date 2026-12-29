"""G2, Chapter 11, fig:g2-11-far-switch (section 4). Paw buds and paws as a drawing; below, 1 Mb of human chromosome 7 to scale (Ensembl). The axis runs against the numbers of the chromosome,
so that SHH is read from left to right."""

import math

import numpy as np

from _g2_11 import GEN, REP, STRAND, head, inch, print_of, say
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint

W, H = 5.29, 3.25
SHH = (155799980, 155812463)
LMBR1 = (156677791, 156893183)
SWITCH = 156780000          # inside intron 5 of LMBR1: 156,763,795 to 156,796,389
FIVE = [(152, 0.52, 0.15), (116, 0.70, 0.17), (82, 0.76, 0.17), (47, 0.64, 0.16), (8, 0.56, 0.13)]
SEVEN = [(186, 0.66, 0.13), (162, 0.72, 0.14), (134, 0.74, 0.15), (106, 0.74, 0.16), (77, 0.76, 0.16), (45, 0.66, 0.16), (8, 0.56, 0.13)]


def bud(c, x, y, s, both):
    """The bud of a paw: the trunk below, the front edge of the bud at the left."""
    t = np.radians(np.linspace(180, 0, 40))
    dome = np.stack([x + s * np.cos(t), y + 1.15 * s * np.sin(t)], axis=1)
    base = y - 0.30
    c.path(np.vstack([[(x - s - 0.10, base)], dome, [(x + s + 0.10, base)]]), closed=True, fill=tint("wall", 0.72), color=None, layer=BACK)
    c.path(np.vstack([[(x - s - 0.10, base)], dome, [(x + s + 0.10, base)]]), color="ink", width=1.0, layer=MAIN)
    c.segment((x - s - 0.22, base), (x + s + 0.22, base), color="ink", width=1.0)
    for sign in (1, -1) if both else (1,):
        u = np.radians(np.linspace(4, 62, 16))
        k = 0.94 if sign == 1 else 0.96
        out = [(x + sign * k * s * math.cos(a), y + 1.15 * k * s * math.sin(a)) for a in u]
        lo = 0.55 if sign == 1 else 0.70
        inn = [(x + sign * lo * s * math.cos(a), y + 1.15 * lo * s * math.sin(a)) for a in u[::-1]]
        c.path(out + inn, closed=True, fill=tint("series2", 0.30), color="series2", width=0.8, layer=FILL)


@figure("g2-11-far-switch", size=(W, H),
        alt="Top left, a round paw bud with an orange patch at its back edge, and a cat paw print with five toes. Top right, a paw bud with orange patches at both edges, and a paw print with seven toes. Bottom, "
            "a line of one million base pairs. The gene SHH is a thin mark near the right end. The gene LMBR1 is a wide box near the left end, and an orange mark inside it is the switch. A bar shows 100,000 "
            "base pairs.")
def far(c):
    inch(c, W, H)
    for x, both, words, toes, extra in ((0.70, False, "most cats", FIVE, ()), (3.30, True, "the changed letter", SEVEN, (0, 1))):
        head(c, x + 0.64, H - 0.12, words)
        bud(c, x, 2.32, 0.42, both)
        c.arrow((x + 0.60, 2.32), (x + 0.86, 2.32), color="ink", width=1.6)
        print_of(c, x + (1.46 if both else 1.40), 2.18, 0.54, toes, extra)
        say(c, x - 0.40, 1.86, "front")
        say(c, x + 0.40, 1.86, "back")
    y, x0, x1 = 0.86, 0.16, W - 0.16
    top, low = 156960000, 155745000

    def px(p):
        return x0 + (top - p) / (top - low) * (x1 - x0)
    for k, d in enumerate((0.028, -0.028)):
        c.segment((x0, y + d), (x1, y + d), color=STRAND[k], width=1.5, layer=BACK)
    for (a, b), words in ((LMBR1, "LMBR1"), (SHH, "SHH")):
        c.rounded_rect(px(b), y - 0.13, px(a), y + 0.13, 0.02, fill=GEN if words != "SHH" else "ink", color="ink", width=0.9, layer=FILL)
        say(c, (px(a) + px(b)) / 2, y - 0.27, r"\textit{" + words + "}")
    s = px(SWITCH)
    c.rounded_rect(s - 0.035, y - 0.13, s + 0.035, y + 0.13, 0.01, fill=tint("series2", 0.15), color=REP, width=0.9, layer=MARK)
    say(c, s, y + 0.27, "the switch", color=REP)
    t = np.linspace(0, math.pi, 40)
    a, b = s + 0.40, px(SHH[1])
    c.path(np.stack([(a + b) / 2 - (b - a) / 2 * np.cos(t), y + 0.24 + 0.36 * np.sin(t)], axis=1), color=REP, width=1.3, dash="dashed", arrow="->")
    say(c, (a + b) / 2, y + 0.38, "about a million base pairs")
    u = (x1 - x0) * 100000 / (top - low)
    m = (x0 + x1) / 2
    c.segment((m - u / 2, 0.36), (m + u / 2, 0.36), color="ink", width=1.6)
    for e in (-1, 1):
        c.segment((m + e * u / 2, 0.31), (m + e * u / 2, 0.41), color="ink", width=1.0)
    say(c, m, 0.17, "100,000 base pairs")
