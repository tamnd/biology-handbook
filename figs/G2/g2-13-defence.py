"""G2, Chapter 13, fig:g2-13-defence (section 1), with mech:g2-13-restriction. A cell marks its own DNA and cuts DNA without marks."""

import math

import numpy as np

from _g2_13 import CELL, OTHER, STRAND, enzyme, inch, lead, rod, say
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint
from bhb.figlib.bio import shape as sh

W, H = 5.29, 3.05


def phage(c, x, y, s):
    """A phage of the kind of lambda: a six-sided head and a long thin tail. (x, y) is the tip of the tail."""
    r = 0.26 * s
    top = y + 0.62 * s
    hexa = [(x + r * math.sin(math.radians(60 * k)), top + r * math.cos(math.radians(60 * k))) for k in range(6)]
    c.path(hexa, closed=True, fill="white", color="protein", width=1.3)
    c.path([(x - 0.03 * s, y), (x + 0.03 * s, y), (x + 0.03 * s, top - r + 0.01), (x - 0.03 * s, top - r + 0.01)], closed=True, fill=tint("protein", 0.72), color="protein", width=0.8)


PANELS = 3  # the three numbered scenes in one drawing


@figure("g2-13-defence", size=(W, H),
        alt="One long cell with two scenes. Left, 1: a grey ring of DNA with small blue dots on it, and a plum enzyme beside it that has not cut. Right, 2: an empty phage stands on the wall, and its orange DNA has come in. "
            "The orange DNA has no dots, and three plum enzymes have cut it into four pieces, 3.")
def defence(c):
    inch(c, W, H)
    y = 1.14
    rod(c, W / 2, y, 5.0, 1.62, width=1.4)
    cx, cy = 1.36, y
    t = np.linspace(0, 2 * math.pi, 240, endpoint=False)
    r = 1 + 0.13 * np.sin(5 * t + 0.6) + 0.06 * np.sin(9 * t)
    ring = np.stack([cx + 0.70 * r * np.cos(t), cy + 0.42 * r * np.sin(t)], axis=1)
    for col, d in zip(STRAND, (0.022, -0.022)):
        n = sh.normals(np.vstack([ring, ring[:1]]))[:-1]
        c.path(ring + d * n, closed=True, color=col, width=1.6, layer=FILL)
    for k in range(9):
        p = ring[int(k * 240 / 9 + 6)]
        c.circle(tuple(p), 0.052, fill="series1", color="series1", width=0.4, layer=MARK)
    enzyme(c, cx, cy + 0.02, 1.15, turn=20, layer=MAIN)
    # the phage and its DNA
    px = 3.72
    phage(c, px, y + 0.82, 1.18)
    whole = sh.resample(sh.spline([(px, y + 0.80), (px - 0.02, y + 0.56), (px - 0.36, y + 0.36), (px - 0.80, y + 0.34), (px - 1.02, y + 0.06), (px - 0.76, y - 0.26), (px - 0.22, y - 0.18), (px + 0.20, y - 0.02),
                                   (px + 0.62, y + 0.14), (px + 0.92, y - 0.08), (px + 0.70, y - 0.40), (px + 0.20, y - 0.52)], 20), n=400)
    n = sh.normals(whole)
    cuts = [0, 0.235, 0.52, 0.76, 1.0]
    for a, b in zip(cuts, cuts[1:]):
        i, j = int(a * 399) + (0 if a == 0 else 10), int(b * 399) - (0 if b == 1 else 10)
        for col, d in zip(OTHER, (0.022, -0.022)):
            c.path((whole + d * n)[i:j + 1], color=col, width=1.6, layer=FILL)
    for s in cuts[1:-1]:
        k = int(s * 399)
        dx, dy = whole[k + 4] - whole[k - 4]
        enzyme(c, *whole[k], 0.85, turn=math.degrees(math.atan2(dy, dx)), layer=MAIN)
    for x, yy, word in ((0.60, y + 0.46, "1"), (px + 0.20, y + 0.56, "2"), (px + 0.52, y - 0.20, "3")):
        c.circle((x, yy), 0.115, fill="white", color="ink", width=0.8, layer=MARK)
        c.text((x, yy), word)
    say(c, 0.10, 0.12, "its own DNA, with marks", pos="right")
    lead(c, (0.94, 0.24), (1.10, 0.62))
    say(c, W - 0.10, 0.12, "DNA of a phage, no marks", pos="left")
    lead(c, (4.20, 0.24), (4.02, 0.58))
    say(c, 1.90, 2.36, "the enzyme that cuts", pos="center")
    lead(c, (1.72, 2.24), (1.42, y + 0.28))
    lead(c, (2.14, 2.24), (2.82, y + 0.40))
