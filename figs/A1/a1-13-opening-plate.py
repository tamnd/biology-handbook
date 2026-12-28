"""A1, Chapter 13, fig:a1-13-opening-plate (index.md). Sea squirts on a post and a rope in a harbour, and their larva."""

import numpy as np

from _a1_13 import PALE, bag, fishlet, oval, rod, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
LEVEL = 2.42
SEA = tint("series1", 0.84)
WOOD = tint("ink", 0.62)
LIGHT = tint("series3", 0.84)


def larva(c, x, y, s):
    q = lambda z: sh.place(np.asarray(z, float), (x, y), -14, s)
    t = np.linspace(-0.22, 0.5, 60)
    tail = np.stack([t, 0.035 * np.sin((t + 0.22) * 7)], axis=1)
    f = (t + 0.22) / 0.72
    c.polygon(sh.tube(q(tail), s * 0.13 * np.clip((1 - f) / 0.5, 0.02, 1) ** 0.6), fill="white", color="ink", width=0.7)
    c.polygon(sh.tube(q(tail[:54]), s * 0.075 * np.clip((1 - f[:54]) / 0.3, 0.05, 1) ** 0.5), fill=PALE, color="ink", width=0.7)
    c.polygon(q(oval(-0.33, 0.0, 0.17, 0.115)), fill=PALE, color="ink", width=1.0)
    for v in (0.055, 0.0, -0.055):
        c.polygon(q(oval(-0.505, v, 0.020, 0.014)), fill=PALE, color="ink", width=0.7)
    rod(c, q(tail[4:52:5]), 0.045 * s, step=0.06)
    c.circle(q([(-0.33, 0.045)])[0], 0.022 * s, fill="ink", color=None)


@figure("a1-13-opening-plate", size=(W, H), aspect="equal",
        alt="A harbour seen from the side, half above and half below the water. A wooden landing stage stands on a post, and a rope hangs from it into "
            "the water. On the post and the rope sit five see-through bags, each with two short openings at the top. A small fish swims beside them. A "
            "round window at the lower right shows a tadpole-like larva from the water, much enlarged, with a dark spot in its trunk and a rod in its "
            "tail.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, 0.02), (W - 0.02, 0.02), (W - 0.02, LEVEL), (0.02, LEVEL)], fill=SEA, color=None)
    x = np.linspace(0.02, W - 0.02, 200)
    c.path(np.stack([x, LEVEL + 0.018 * np.sin(x * 9)], axis=1), color="ink", width=1.1)
    # far shore with houses
    c.polygon([(3.55, LEVEL + 0.02), (3.70, 2.62), (4.10, 2.70), (4.60, 2.66), (W - 0.02, 2.74), (W - 0.02, LEVEL + 0.02)], fill=tint("ink", 0.80), color=None)
    for u, z in ((4.05, 0.16), (4.30, 0.20), (4.75, 0.15)):
        c.polygon([(u, 2.66), (u + z, 2.66), (u + z, 2.80), (u + z / 2, 2.90), (u, 2.80)], fill=tint("ink", 0.62), color=None)
    # post
    c.polygon([(0.62, 0.02), (0.98, 0.02), (0.98, 2.98), (0.62, 2.98)], fill=WOOD, color="ink", width=1.0)
    rs = sh.rng("a1-13", "wood")
    for u in (0.70, 0.79, 0.89):
        a = rs.uniform(0.1, 0.5)
        c.path([(u, a), (u + 0.01, a + 0.9), (u - 0.01, a + 1.7), (u, 2.90)], color="ink", width=0.45)
    # stage
    for k in range(7):
        c.rounded_rect(0.02 + 0.44 * k, 3.06, 0.44 * k + 0.44, 3.20, 0.02, fill=WOOD, color="ink", width=0.9)
    c.polygon([(0.02, 2.96), (3.08, 2.96), (3.08, 3.06), (0.02, 3.06)], fill=tint("ink", 0.48), color="ink", width=0.9)
    c.rounded_rect(2.40, 3.20, 2.50, 3.38, 0.02, fill="ink", color=None)
    # rope
    r = sh.resample(sh.spline([(2.46, 3.30), (2.47, 2.60), (2.44, 1.80), (2.48, 1.00), (2.45, 0.30)], 20), n=90)
    c.path(r, color="ink", width=5.2)
    c.path(r, color=tint("ink", 0.80), width=3.6)
    for k in range(0, 88, 2):
        c.segment(r[k] + [-0.024, -0.012], r[k + 1] + [0.024, 0.012], color="ink", width=0.5)
    c.polygon(oval(2.45, 0.26, 0.055, 0.08), fill=tint("ink", 0.80), color="ink", width=0.8)
    # bags
    for u, v, s, g, f in ((0.96, 1.42, 0.78, -42, False), (0.97, 0.55, 0.82, -52, False), (2.43, 1.62, 0.62, 44, True), (2.49, 1.12, 0.72, -46, False), (2.43, 0.62, 0.72, 50, True)):
        bag(c, u, v, s, angle=g, flip=f, fill=LIGHT)
    fishlet(c, 3.60, 1.98, 0.52, color=tint("ink", 0.35))
    # round window
    m = (4.22, 0.98)
    c.circle(m, 0.90, fill="white", color="ink", width=1.6)
    larva(c, m[0], m[1], 1.52)
