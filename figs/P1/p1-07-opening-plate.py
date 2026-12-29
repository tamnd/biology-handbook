"""P1, Chapter 7, fig:p1-07-opening-plate (index.md). A bean with one leaf in a clear bag, beside rice in water, in the sun."""

import math

import numpy as np

from _p1_07 import SOIL, bean_leaf, blade, leaflet, line, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
STALK = tint("plastid", 0.15)


def rice_tuft(c, x, y, s, seed):
    rng = np.random.default_rng(seed)
    for a in np.linspace(-0.85, 0.85, 9):
        a += rng.normal(0, 0.05)
        h = s * (1.0 - 0.28 * abs(a)) * rng.uniform(0.92, 1.05)
        blade(c, [(x + 0.03 * a, y), (x + 0.16 * a * s, y + 0.50 * h), (x + 0.46 * a * s, y + 0.86 * h), (x + (0.78 * a + 0.05) * s, y + (0.92 - 0.30 * abs(a)) * h)], 0.055 * s, width=0.6, rib=False)


@figure("p1-07-opening-plate", size=(W, H), aspect="equal",
        alt="A garden at noon beside a rice field. The sun stands at the upper right. In the garden soil at the left stands a bean plant with leaves of three leaflets. A clear bag is tied "
            "round one of its leaves, and drops of water hang on the inside of the bag. At the right, tufts of rice with narrow leaves stand in shallow water.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0.62), (W, 0.62), (W, H), (0, H)], fill=tint("water", 0.90), color=None)
    c.circle((4.72, 2.98), 0.25, fill=tint("rna", 0.45), color="ink", width=0.9)
    for a in np.linspace(0, 2 * math.pi, 13)[:-1]:
        q = np.array([math.cos(a), math.sin(a)])
        c.segment(np.array([4.72, 2.98]) + 0.31 * q, np.array([4.72, 2.98]) + 0.41 * q, color="rna", width=1.2)
    # The field and the garden.
    c.polygon([(3.05, 0.0), (W, 0.0), (W, 0.60), (3.05, 0.60)], fill=SOIL, color=None)
    c.polygon([(2.98, 0.42), (W, 0.42), (W, 0.74), (2.98, 0.74)], fill=tint("water", 0.55), color=None)
    c.path([(3.0, 0.74), (W, 0.74)], color="water", width=1.2)
    p = np.array([(0, 0), (0, 0.70), (0.8, 0.74), (1.7, 0.70), (2.6, 0.78), (2.9, 0.86), (3.10, 0.80), (3.26, 0.46), (3.42, 0.0)])
    c.polygon(np.vstack([p[:1], sh.spline(p[1:], 12)]), fill=SOIL, color=None)
    c.spline([tuple(q) for q in p[1:]], color="ink", width=1.0)
    for x, s, k in ((3.62, 1.35, 1), (4.42, 1.50, 2), (5.02, 1.25, 3)):
        rice_tuft(c, x, 0.70, s, k)
        for v in (-0.10, 0.04):
            c.segment((x + v - 0.10, 0.66 + v * 0.3), (x + v + 0.12, 0.66 + v * 0.3), color="water", width=0.8)
    # The bean. Its first two leaves are single and opposite, the later ones have three leaflets.
    line(c, (1.10, 0.72), (1.08, 1.35), (1.14, 2.0), (1.10, 2.95), color=STALK, width=3.4)
    leaflet(c, 1.08, 1.20, 0.46, math.radians(-14), wide=0.42)
    leaflet(c, 1.08, 1.20, 0.46, math.radians(194), wide=0.42)
    for x, y, a, s, t in ((1.10, 1.62, 152, 0.56, 0.46), (1.10, 2.62, 150, 0.46, 0.44)):
        r = math.radians(a)
        q = np.array([x, y]) + 0.40 * np.array([math.cos(r), math.sin(r)])
        c.path([(x, y), tuple(q)], color=STALK, width=1.9)
        bean_leaf(c, *q, s, angle=math.radians(a + 12), stalk=0)
    bean_leaf(c, 1.10, 2.93, 0.34, angle=math.radians(80), stalk=0)
    # The leaf in the bag: the stalk, the bag with its string, the leaf, the drops.
    c.path([(1.13, 2.02), (1.56, 2.14)], color=STALK, width=1.9)
    bag = [(1.52, 2.13), (1.66, 2.22), (1.72, 2.62), (2.02, 2.82), (2.62, 2.78), (2.92, 2.50), (2.94, 2.02), (2.76, 1.62), (2.20, 1.50), (1.78, 1.68), (1.66, 2.04)]
    c.spline(bag + bag[:1], fill="white", color="ink", width=1.2)
    bean_leaf(c, 1.93, 2.16, 0.64, angle=math.radians(2), stalk=0.62)
    c.segment((1.55, 2.07), (1.60, 2.22), color="accent", width=2.6)
    for x, y, r in ((1.84, 2.56, 0.026), (2.10, 2.72, 0.032), (2.42, 2.74, 0.026), (2.74, 2.58, 0.030), (2.84, 2.30, 0.026), (2.84, 1.98, 0.034), (2.68, 1.72, 0.030), (2.40, 1.60, 0.036), (2.10, 1.60, 0.028), (1.86, 1.78, 0.030)):
        c.circle((x, y), r, fill="water", color=None)
    say(c, 2.46, 3.06, "a clear bag with drops")
