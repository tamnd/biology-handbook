"""P1, Chapter 4, fig:p1-04-tip-and-buds (section 3). Where the sugar goes with the tip on, with the tip off, and with sugar fed to a whole plant (pea, after Mason and co-workers 2014)."""

import numpy as np

from _p1_04 import LEAF, STEM, SUGAR, WATER, WOOD, blade, bud, lead, leafy, oval, rod, say, w
from bhb.figlib import figure

W, H = w(1), 3.10
VW, VH = 1.74, 2.62
X = 0.80
NODES = [(0.62, 1), (1.12, -1), (1.62, 1)]


def pea_leaf(c, x, y, m, cut=False):
    """A leaf of pea: a pair of broad stipules at the base, one pair of leaflets and a thin tendril at the end."""
    a = np.array([x + m * 0.05, y])
    b = np.array([x + m * 0.62, y + 0.12])
    if cut:
        b = np.array([x + m * 0.36, y + 0.07])
        c.path([a, b], color="ink", width=1.6)
        return b
    c.path([a, b], color="ink", width=1.4)
    q = a + (b - a) * 0.60
    for s in (1, -1):
        blade(c, q, (10 if m > 0 else 170) + s * 62, 0.27, 0.15, veins=0, width=0.7)
    c.spline([b, b + (m * 0.08, 0.06), b + (m * 0.06, 0.13), b + (m * 0.0, 0.10)], color="ink", width=0.8)
    return b


def plant(c, tip=True, grown=False, fed=False):
    c.view(0, VW, 0, VH)
    top = 2.10 if tip else 1.86
    rod(c, [(X, 0.06), (X, 1.0), (X, top)], 0.105, fill=STEM)
    if tip:
        leafy(c, X, top - 0.02, 0.40, 90, pairs=2)
    else:
        c.polygon(oval(X, top + 0.05, 0.052, 0.022), fill=WOOD, color="ink", width=0.8)
    for k, (y, m) in enumerate(NODES):
        e = pea_leaf(c, X, y, m, cut=fed and k == 0)
        if fed and k == 0:
            g = e + (0.10, -0.08)
            c.rounded_rect(g[0] - 0.08, g[1] - 0.26, g[0] + 0.14, g[1] + 0.02, 0.03, fill=WATER, color="ink", width=0.9)
            c.path([e, (g[0] + 0.02, g[1] - 0.12)], color="ink", width=1.6)
        s = {0: 0.20, 1: 0.27, 2: 0.36}[k] if grown else 0
        if s:
            leafy(c, X + m * 0.045, y + 0.07, s, 90 - m * 24, pairs=1)
        else:
            bud(c, X + m * 0.05, y + 0.05, 0.085, 90 - m * 30)


def sugar(c, p, q, width=2.6):
    c.arrow(p, q, color=SUGAR, width=width)


@figure("p1-04-tip-and-buds", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three drawings of the same pea stem with three leaves and three axillary buds. Panel a, tip on: thick arrows run from the leaves up to the growing tip, and the "
            "buds are small dots. Panel b, tip cut off: the arrows run to the buds, and the upper buds have grown into short shoots. Panel c, tip on and sugar water "
            "fed in through a cut leaf stalk: arrows run to the tip and to the buds, and the buds have grown.")
def buds(a, b, d):
    plant(a)
    sugar(a, (X - 0.16, 1.44), (X - 0.16, 2.10), 3.0)
    sugar(a, (X + 0.16, 0.86), (X + 0.16, 1.42), 3.0)
    say(a, 0.42, 2.45, "tip", pos="left")
    lead(a, (0.43, 2.43), (X - 0.05, 2.38))
    say(a, 0.24, 0.66, "bud")
    lead(a, (0.38, 0.72), (X - 0.08, 1.18))
    a.caption = "tip on"
    plant(b, tip=False, grown=True)
    sugar(b, (X - 0.16, 1.62), (X - 0.16, 1.40), 2.4)
    sugar(b, (X + 0.16, 1.30), (X + 0.16, 1.60), 2.4)
    say(b, 0.50, 2.10, "cut", pos="left")
    lead(b, (0.51, 2.06), (X - 0.05, 1.93))
    b.caption = "tip cut off"
    plant(d, grown=True, fed=True)
    sugar(d, (X - 0.16, 1.62), (X - 0.16, 2.08), 2.4)
    sugar(d, (X + 0.16, 1.02), (X + 0.16, 1.44), 2.4)
    say(d, 0.36, 0.34, "sugar")
    lead(d, (0.60, 0.34), (1.18, 0.45))
    d.caption = "tip on, sugar fed"
    _ = LEAF
