"""F6, Chapter 11, fig:f6-11-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_11 import bent, penguin, pod, say, seed, w
from bhb.figlib import figure, tint

W, H = w(1), 3.20
X = [0.52, 1.36, 2.21, 3.07, 3.93, 4.74]
MID, AMP = 1.60, 0.20


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


def hill(x0, x1, y0, tall, n=40):
    x = np.linspace(-2.4, 2.4, n)
    return np.stack([x0 + (x + 2.4) / 4.8 * (x1 - x0), y0 + tall * np.exp(-x * x / 2)], axis=1)


@figure("f6-11-chapter-map", size=(W, H), aspect="equal",
        alt="A path from left to right with six numbered stops and a small picture at each. One, a rule, a ring of dots with an arrow. Two, a seed, a pea pod under a seed. Three, a test, a hill of counts with a limit on each side. Four, "
            "samples, a group of penguins and an arrow to one of them. Five, the bootstrap, a hill of means with a bracket under it. Six, where it fails, a large penguin outside a fence with small ones inside.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.10, W - 0.10, 180)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    # 1: a ring
    t = np.linspace(0, 2 * np.pi, 9)[:-1] + np.pi / 2
    for a in t:
        c.circle((0.52 + 0.27 * np.cos(a), 2.42 + 0.27 * np.sin(a)), 0.035, n=20, fill="ink", color="ink", width=0.5)
    s = np.linspace(np.pi / 2 - 0.25, -np.pi, 14)
    bent(c, *[(0.52 + 0.16 * np.cos(a), 2.42 + 0.16 * np.sin(a)) for a in s], color="accent", width=1.2)
    say(c, 0.52, 3.00, "a rule")
    # 2: a seed and its pod
    seed(c, 1.36, 1.00, 0.24)
    pod(c, 1.36, 0.58, 0.72, 0, row="wooww", k=0.6)
    say(c, 1.36, 0.16, "a seed")
    # 3: a hill between two limits
    h = hill(1.95, 2.47, 2.18, 0.42)
    c.polygon(h, fill=tint("wall", 0.55), color="ink", width=0.9)
    c.segment((1.86, 2.18), (2.56, 2.18), color="ink", width=1.0)
    for v in (1.93, 2.49):
        c.segment((v, 2.10), (v, 2.68), color="accent", width=1.3, dash="dashed")
    say(c, 2.21, 3.00, "a test")
    # 4: a group and a sample
    for i, v in enumerate((2.68, 2.86, 2.77)):
        penguin(c, "Gentoo", v, (0.62, 0.62, 0.42)[i], 0.42, k=0.6)
    c.arrow((3.02, 0.76), (3.24, 0.76), width=1.2)
    penguin(c, "Gentoo", 3.40, 0.54, 0.42, k=0.6)
    say(c, 3.07, 0.16, "samples")
    # 5: a hill with a bracket
    c.polygon(hill(3.60, 4.26, 2.26, 0.42), fill=tint("ink", 0.72), color="ink", width=0.9)
    c.path([(3.70, 2.18), (3.70, 2.12), (4.16, 2.12), (4.16, 2.18)], color="accent", width=1.3)
    say(c, 3.93, 3.00, "the bootstrap")
    # 6: outside the fence
    for v in np.linspace(4.28, 4.76, 6):
        c.segment((v, 0.42), (v, 0.70), color="membrane", width=1.4)
    for y in (0.50, 0.62):
        c.segment((4.24, y), (4.80, y), color="membrane", width=1.2)
    for v in (4.40, 4.62):
        penguin(c, "Gentoo", v, 0.74, 0.32, k=0.5)
    penguin(c, "Gentoo", 5.02, 0.42, 0.62, k=0.7)
    say(c, 4.70, 0.16, "where it fails")
