"""L5, Chapter 6, fig:l5-06-street-trees (04-trees-of-one-street.md). Six street trees of Vietnam. The leaves have one scale,
1 inch for 32 cm, and their measures come from the floras:
dau rai: blade 9 to 25 x 3.5 to 15 cm, 11 to 20 pairs of straight side veins, stalk 2.5 to 4.5 cm (proseadipterocarpus; crown: proseadipterocarpusgenus)
sao den: blade 7 to 14 x 3 to 7 cm, 9 to 12 pairs of arched side veins (proseahopea)
pride of India: leaves in pairs, broadly ovate to oblong (nparkslagerstroemia); length 18 cm in the drawing
yellow flame: twice pinnate, 4 to 15 pairs of side stalks, stalk and axis 25 to 30 cm (proseapeltophorum)
dry-zone mahogany: 3 to 6 pairs of leaflets, 5 to 12 x 2.5 to 5 cm, axis and stalk up to 25 cm (protakhaya)
Indian almond: 15 to 25 x 8 to 15 cm, broadest near the tip (proseaterminalia)"""

import numpy as np

from _l5_06 import CODE, Leaf, dome, feather, fern, head, narrow, person, say, stalk, tiers, umbrella, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
K = 1 / 32.0            # inches for each centimetre of a leaf
PW, PH = W / 3, 1.70


def upright(c, x, y, foot, long, broad, veins, **kw):
    c.path([(x, y), (x, y + foot * K)], color="ink", width=1.3)
    arch, rise, at, blunt, bow = (kw.get(k, d) for k, d in (("arch", 0.0), ("rise", 0.16), ("at", 0.5), ("blunt", 0.6), ("bow", 0.0)))
    Leaf((x, y + foot * K), 90, long * K, broad * K, at=at, blunt=blunt, bow=bow).draw(c, veins=veins, arch=arch, rise=rise, width=0.8, rib=0.7, vein=0.4)


def dau_rai(c, x, y):
    narrow(c, x + 0.50, y, 1.34, "rai", wide=0.20)
    person(c, x + 0.20, y, 0.11)
    upright(c, x + 1.32, y + 0.12, 3.5, 21, 10.5, 15, at=0.45, blunt=0.55, rise=0.11)


def sao_den(c, x, y):
    dome(c, x + 0.50, y, 1.25, "sao", wide=0.29, low=0.42)
    person(c, x + 0.14, y, 0.125)
    upright(c, x + 1.32, y + 0.12, 1.5, 11, 5, 9, at=0.36, blunt=0.8, arch=0.55, rise=0.15, bow=0.05)


def pride(c, x, y):
    dome(c, x + 0.50, y, 1.1, "pride", wide=0.33, low=0.27)
    person(c, x + 0.10, y, 0.19)
    q = np.array([x + 1.32, y + 0.48])
    c.path([q - [0, 0.36], q + [0, 0.42]], color="membrane", width=2.6)
    for a in (40, 140):
        Leaf(q, a, 15 * K, 7 * K, at=0.45, blunt=0.5).draw(c, veins=8, arch=0.3, rise=0.14, width=0.8, rib=0.7, vein=0.4)


def flame(c, x, y):
    umbrella(c, x + 0.50, y, 1.1, "flame", wide=0.38)
    person(c, x + 0.16, y, 0.16)
    fern(c, (x + 1.36, y + 0.05), 90, 28 * K, 9, 10 * K, 11, 1.25 * K, 1.0, start=0.25, lean=66)


def khaya(c, x, y):
    dome(c, x + 0.50, y, 1.2, "khaya", wide=0.35, low=0.28)
    person(c, x + 0.08, y, 0.135)
    feather(c, (x + 1.32, y + 0.08), 90, 21 * K, 4, 9.5 * K, 3.8 * K, start=0.30, lean=58, veins=0, blunt=0.5)


def almond(c, x, y):
    tiers(c, x + 0.50, y, 1.15, "almond", wide=0.40)
    person(c, x + 0.16, y, 0.15)
    upright(c, x + 1.32, y + 0.18, 1.2, 22, 13, 8, at=0.68, blunt=0.62, arch=0.3, rise=0.13)


CELLS = [(dau_rai, "dầu rái"), (sao_den, "sao đen"), (pride, "pride of India"), (flame, "yellow flame"), (khaya, "dry-zone mahogany"), (almond, "Indian almond")]


@figure("l5-06-street-trees", size=(W, H), aspect="equal",
        alt="Six panels, each with the outline of a tree, a person, and one leaf. Dau rai: tall bare trunk, narrow open crown, an oval leaf with many straight"
            " side veins. Sao den: rounded crown, a small pointed leaf with curved side veins. Pride of India: dense crown, a pair of oval leaves. Yellow"
            " flame: umbrella crown, a leaf divided twice. Dry-zone mahogany: broad dome, a leaf with four pairs of leaflets and none at the tip. Indian"
            " almond: tiers of branches, a leaf that is widest near the tip. A bar marks 10 centimetres for the leaves.")
def plate(c):
    c.view(0, W, 0, H)
    for k, (f, name) in enumerate(CELLS):
        x, y = PW * (k % 3), H - PH * (k // 3 + 1) + 0.03
        f(c, x, y)
        c.segment((x + 0.03, y), (x + 1.0, y), color="muted", width=0.8)
        head(c, x + 0.03, y + PH - 0.13, name, pos="right")
    for x in (PW, 2 * PW):
        c.segment((x - 0.02, 0.20), (x - 0.02, H - 0.05), color="muted", width=0.5)
    c.segment((2.20, 0.07), (2.20 + 10 * K, 0.07), color="ink", width=2.0)
    say(c, 2.58, 0.07, "10 cm, for the leaves", pos="right")
