"""A2, Chapter 12, fig:a2-12-surfactant. The film in a small and in a large alveolus, and three surface tensions."""

import numpy as np

from _a2_12 import SOFT, WALL, WATER, Plot, inch, lead, rect, say, w
from bhb.figlib import figure

ALT = ("Panel a: a small and a large round sac cut open, with a thin lining of water. On the lining stand small molecules with a round head and two tails. In the small sac they stand close together, and in the large one with gaps between them. "
       "Panel b: bars of surface tension in millinewton per metre: water 70, lungs of babies who died of hyaline membrane disease about 30, lungs without this disease about 8.")
W, H = w(1), 2.75
N = 24


def sac(c, x, y, r):
    c.circle((x, y), r + 0.10, fill=WALL, color="ink", width=1.0)
    c.circle((x, y), r + 0.055, fill=WATER, color="ink", width=0.5)
    c.circle((x, y), r, fill="white", color=None)
    c.circle((x, y), r, color="water", width=0.9)
    for a in np.linspace(0, 2 * np.pi, N + 1)[:-1]:
        u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
        o = np.array([x, y])
        for s in (-1, 1):
            c.path([o + (r - 0.02) * u + 0.010 * s * v, o + (r - 0.075) * u + 0.018 * s * v, o + (r - 0.13) * u + 0.013 * s * v], color="ink", width=0.7)
        c.circle(o + (r - 0.004) * u, 0.030, fill="accent", color=None)


@figure("a2-12-surfactant", size=(W, H), alt=ALT)
def surfactant(c):
    inch(c, W, H)
    sac(c, 0.52, 1.42, 0.26)
    sac(c, 2.02, 1.42, 0.64)
    say(c, 0.52, 0.90, "small")
    say(c, 2.02, 0.50, "large")
    say(c, 2.02, 1.42, "air")
    lead(c, (0.86, 2.24), (1.545, 1.86))
    say(c, 0.68, 2.34, "head in the water")
    say(c, 1.28, 0.10, "(a)~the film")
    c.path([(0.94, 1.42), (1.21, 1.42)], width=1.3, arrow="<->")
    p = Plot(c, (3.52, 0.62, 5.20, 2.30), (0, 3), (0, 80))
    p.axes([], (0, 20, 40, 60, 80), over=0.04, tip=False)
    for k, (v, fill, words) in enumerate(((70, WATER, "70"), (30, "accent", "about 30"), (8, SOFT, "about 8"))):
        a, b = p(k + 0.20, 0), p(k + 0.80, v)
        rect(c, a[0], a[1], b[0], b[1], fill=fill, width=0.9)
        say(c, (a[0] + b[0]) / 2, b[1] + 0.09, words)
    for k, (one, two) in enumerate((("water", ""), ("with the", "disease"), ("without", "it"))):
        x = p(k + 0.5, 0)[0]
        say(c, x, 0.50, one)
        if two:
            say(c, x, 0.35, two)
    say(c, 3.22, 2.54, "surface tension, mN/m", pos="right", gap=0)
    say(c, 4.36, 0.10, "(b)~the pull of the surface")
