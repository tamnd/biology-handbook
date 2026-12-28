"""A1, Chapter 5, fig:a1-05-opening-plate (index.md). Four animals of the group in one drawing of the sea."""

import numpy as np

from _a1_05 import CLEAR, CODE, FLESH, at, bell, coral, curve, ellipse, leader, lines, polyp, rings, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
SURFACE = 3.0


def man_of_war(c, x, y, s):
    """The float with its crest at (x, y) on the water and the tentacles below; s is the half length of the float."""
    for k, (d, deep) in enumerate(((-0.62, 1.1), (-0.4, 1.75), (-0.15, 1.4), (0.1, 1.6), (0.35, 1.15), (0.55, 0.8))):
        u = np.linspace(0, 1, 90)
        turns = 5 + 2 * (k % 3)
        px = x + d * s + 0.045 * np.sin(2 * np.pi * turns * u) * np.minimum(1, 5 * u) + 0.05 * u * (k - 2)
        c.path(np.stack([px, y - 0.05 - deep * 0.98 * u], axis=1), color="water", width=1.0)
    for d in np.linspace(-0.68, 0.6, 9):
        c.polygon(at(sh.capsule(0.2, 0.075), x + d * s, y - 0.09, angle=90), fill=tint("water", 0.35), color="ink", width=0.5)
    body = curve((-1.0, 0.0), (-0.8, 0.25), (-0.2, 0.42), (0.4, 0.36), (0.85, 0.2), (1.12, 0.12), (0.9, -0.05), (0.2, -0.14), (-0.6, -0.12))
    c.polygon(at(body, x, y, s), fill=tint("water", 0.5), color="ink", width=0.9)
    crest = curve((-0.7, 0.3), (-0.45, 0.62), (0.0, 0.72), (0.4, 0.55), (0.62, 0.29))
    low = curve((0.62, 0.29), (0.3, 0.39), (-0.2, 0.42), (-0.7, 0.3))
    c.polygon(at(np.vstack([crest, low]), x, y, s), fill=tint("water", 0.8), color="ink", width=0.7)
    for d in (-0.4, -0.18, 0.05, 0.28):
        c.path(at([(d, 0.42), (d - 0.02, 0.6)], x, y, s), color="ink", width=0.4)


@figure("a1-05-opening-plate", size=(W, H), aspect="equal",
        alt="Four animals in the sea. Upper left, a clear moon jellyfish with short tentacles and frilled arms. Upper right, a blue"
            " float on the surface with long coiled tentacles. Lower left, a sea anemone on a rock. Lower right, a branched coral"
            " with small polyps.")
def plate(c):
    c.view(0, W, 0, H)
    u = np.linspace(0.03, W - 0.03, 160)
    c.path(np.stack([u, SURFACE + 0.022 * np.sin(2 * np.pi * u / 0.42)], axis=1), color="water", width=1.1)
    floor = np.vstack([curve((0.03, 0.42), (0.35, 0.62), (0.9, 0.66), (1.4, 0.52), (2.0, 0.3), (2.7, 0.24), (3.3, 0.33), (3.9, 0.5), (4.6, 0.52),
                             (5.26, 0.4)), [(5.26, 0.03), (0.03, 0.03)]])
    c.polygon(floor, fill=tint("muted", 0.72), color="ink", width=0.8)
    bell(c, 1.0, 2.2, 0.62, threads=19)
    rings(c, 1.0, 2.2, 0.62)
    lines(c, 1.78, 2.42, ["moon jellyfish,", "about 25 cm"], pos="right", gap=0)
    man_of_war(c, 3.65, SURFACE + 0.03, 0.47)
    lines(c, 4.22, 2.62, ["Portuguese", "man o' war,", "tentacles", "up to 30 m"], pos="right", gap=0)
    polyp(c, 0.85, 0.6, 0.55, arms=9, tall=0.62, reach=0.42, fill=FLESH, stem=0.33, cup=0.36, thick=0.11)
    lines(c, 1.52, 1.0, ["sea anemone,", "a few cm"], pos="right", gap=0)
    coral(c, 4.45, 0.45, 0.98)
    lines(c, 3.75, 0.88, ["coral, many polyps", "on one stone"], pos="left", gap=0)
