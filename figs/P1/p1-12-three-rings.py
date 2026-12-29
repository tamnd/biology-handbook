"""P1, Chapter 12, fig:p1-12-three-rings (section 5). The rounds of moss, fern and bean as rings; the thickness stands for the size of a body."""

import numpy as np

from _p1_12 import DIP, HAP, bean_plant, embryo_sac, frond, head, heart, moss_shoot, nodding, pollen, say, sets, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
R = 0.74
THICK, THIN, LINE = 0.17, 0.055, 0.035


def arc(c, x, y, a0, a1, wide, fill):
    t = np.radians(np.linspace(a0, a1, 70))
    c.polygon(sh.tube(np.stack([x + R * np.cos(t), y + R * np.sin(t)], 1), wide), fill=fill, color="ink", width=0.7)


def mark(c, x, y, down):
    """A small triangle that shows the way round."""
    d = -1 if down else 1
    c.polygon([(x - 0.055, y - 0.045 * d), (x + 0.055, y - 0.045 * d), (x, y + 0.065 * d)], fill="ink", color="white", width=0.7)


@figure("p1-12-three-rings", size=(W, H), aspect="equal",
        alt="Three rings side by side, each with a dot for fertilisation and a square for meiosis at the same places. Moss: the haploid arc marked n is thick and "
            "carries a leafy shoot, the diploid arc marked 2n is thin and carries a stalk with a capsule. Fern: both arcs are thick, one with a heart, the other "
            "with a large divided leaf. Bean: the haploid arc is a thin line with a pollen grain and an embryo sac, the diploid arc is thick and carries a bean plant.")
def rings(c):
    c.view(0, W, 0, H)
    y = 1.28
    for x, name, a, b in ((0.88, "Moss", THICK, THIN), (W / 2, "Fern", THICK, THICK), (W - 0.88, "Bean", LINE, THICK)):
        head(c, x, H - 0.13, name)
        arc(c, x, y, 90, 270, a, HAP)
        arc(c, x, y, 90, -90, b, DIP)
        mark(c, x - R, y, False)
        mark(c, x + R, y, True)
        c.circle((x, y + R), 0.085, fill="white", color="ink", width=1.4)
        c.polygon([(x - 0.075, y - R - 0.075), (x + 0.075, y - R - 0.075), (x + 0.075, y - R + 0.075), (x - 0.075, y - R + 0.075)], fill="white", color="ink", width=1.4)
        sets(c, x - 0.24, y - 0.42)
        sets(c, x + 0.24, y - 0.42, two=True)
        if name == "Moss":
            moss_shoot(c, x - 0.24, y - 0.24, 0.50, rows=7, leaf=0.21, threads=False, width=0.45)
            nodding(c, x + 0.20, y - 0.24, 0.40, s=0.19, width=1.3)
        elif name == "Fern":
            heart(c, x - 0.33, y - 0.02, 0.26)
            frond(c, [(x + 0.08, y - 0.28), (x + 0.13, y + 0.0), (x + 0.21, y + 0.26), (x + 0.32, y + 0.44)], 0.46, pairs=12, lobes=5, bare=0.10, width=0.35)
        else:
            pollen(c, x - 0.34, y + 0.22, 0.10)
            embryo_sac(c, x - 0.34, y - 0.12, 0.36, width=0.7)
            bean_plant(c, x + 0.20, y - 0.26, 0.58, size=0.9, leaves=2)
    c.circle((1.42, 0.16), 0.075, fill="white", color="ink", width=1.4)
    say(c, 1.56, 0.16, "fertilisation", pos="right")
    c.polygon([(3.05, 0.09), (3.19, 0.09), (3.19, 0.23), (3.05, 0.23)], fill="white", color="ink", width=1.4)
    say(c, 3.27, 0.16, "meiosis", pos="right")
