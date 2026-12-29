"""G2, Chapter 11, fig:g2-11-chapter-map (index.md). Six sections in two rows, with a small picture for each."""

import math

import numpy as np

from _g2_11 import GEN, POL, REP, STRAND, beads, donor, egg, gene, head, helix, inch, lump, pipette, reading, say
from bhb.figlib import BACK, MARK, figure, tint

W, H = 5.29, 3.12
BW, BH = 1.62, 1.12


def strands(c, x0, x1, y):
    for k, d in enumerate((0.025, -0.025)):
        c.segment((x0, y + d), (x1, y + d), color=STRAND[k], width=1.4, layer=BACK)


def nucleus(c, x, y):
    egg(c, x - 0.10, y, 0.30)
    pipette(c, (x - 0.02, y + 0.01), 22, 0.62, 0.05, 0.10)
    donor(c, x - 0.06, y, 0.055)


def messages(c, x, y):
    for i in range(4):
        for j in range(3):
            r = 0.095 if i == j else (0.075 if i == 3 else 0.028)
            c.circle((x - 0.36 + 0.24 * i, y + 0.23 - 0.23 * j), r, fill=tint("series3", 0.35 if r > 0.05 else 0.6), color="series3", width=0.5)


def grooves(c, x, y):
    helix(c, x - 0.62, x + 0.62, y - 0.08, r=0.15, pitch=0.56, width=2.0)
    for k, fam in enumerate(("series1", "series2", "series3")):
        lump(c, x - 0.36 + 0.36 * k, y + 0.13, 0.13, fam, key=k)


def far(c, x, y):
    strands(c, x - 0.64, x + 0.64, y - 0.10)
    gene(c, x - 0.60, x - 0.44, y - 0.10, "", fill=tint("series2", 0.45), color=REP, h=0.18)
    gene(c, x + 0.16, x + 0.56, y - 0.10, "", fill=GEN, h=0.18)
    t = np.linspace(0, math.pi, 24)
    c.path(np.stack([x - 0.12 - 0.40 * np.cos(t), y + 0.05 + 0.24 * np.sin(t)], axis=1), color="ink", width=1.1, arrow="->")


def packed(c, x, y):
    beads(c, [(x - 0.60 + 0.20 * k, y + 0.02 * (-1) ** k) for k in range(7)], r=0.085, skip=(3, 4))
    c.circle((x + 0.08, y + 0.05), 0.045, fill=tint("series1", 0.3), color="series1", width=0.7, layer=MARK)


def loop(c, x, y):
    t = np.linspace(-0.40 * math.pi, 1.40 * math.pi, 50)
    ring = np.stack([x + 0.23 * np.cos(t), y + 0.10 + 0.20 * np.sin(t)], axis=1)[::-1]
    c.path(np.vstack([[(x - 0.62, y - 0.18)], ring, [(x + 0.62, y - 0.18)]]), color=STRAND[0], width=1.8, layer=BACK)
    lump(c, x, y - 0.14, 0.12, "series1", key=5)
    gene(c, x + 0.20, x + 0.56, y - 0.18, "", fill=GEN, h=0.16)
    reading(c, x + 0.20, x + 0.58, y - 0.32, on=True)


@figure("g2-11-chapter-map", size=(W, H),
        alt="Six numbered boxes in two rows, joined by arrows. First row: 1 one nucleus, with a round egg and a pipette; 2 many messages, with columns of dots of different size; 3 proteins on DNA, "
            "with three lobes in a helix. Second row: 4 a far switch, with a short box far from a long box on a line; 5 packed or open, with beads on a string; 6 one gene, with a loop of DNA.")
def chapter_map(c):
    inch(c, W, H)
    stops = [("1  one nucleus", nucleus), ("2  many messages", messages), ("3  proteins on DNA", grooves), ("4  a far switch", far), ("5  packed or open", packed), ("6  one gene", loop)]
    xs = [0.02 + BW / 2, W / 2, W - 0.02 - BW / 2]
    ys = [2.28, 0.70]
    head(c, 0.04, H - 0.12, "What differs?", pos="right")
    head(c, xs[2] - BW / 2 + 0.02, H - 0.12, "The parts", pos="right")
    for k, (words, icon) in enumerate(stops):
        x, y = xs[k % 3], ys[k // 3]
        last = k == 5
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color=POL if last else "muted", width=1.3 if last else 0.8, fill="white", layer=BACK)
        icon(c, x, y + 0.13)
        say(c, x, y - 0.41, words)
        if k % 3 < 2:
            c.arrow((x + BW / 2 + 0.01, y), (xs[k % 3 + 1] - BW / 2 - 0.01, y), color="ink", width=1.6)
    ym = (ys[0] + ys[1]) / 2
    c.path([(xs[2], ys[0] - BH / 2), (xs[2], ym), (xs[0], ym), (xs[0], ys[1] + BH / 2 + 0.01)], color="ink", width=1.6, arrow="->")
