"""F12, Chapter 8, fig:f12-08-seed-waits (03-seeds-that-wait.md). Beal's bottles in four pictures."""

import numpy as np

from _f12_08 import LEAF, LEAF2, SAND, SOIL, STEM, SUN, bottle, head, leaf, rect, say, tint, turf, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.36
PANELS = 4
GAP = 0.08
PW = (W - 3 * GAP) / 4
Y0, Y1 = 0.30, 2.06
GROUND = 1.52


def ground(c, x0, x1):
    rect(c, x0, Y0, x1, GROUND, SOIL)
    turf(c, x0 + 0.05, x1 - 0.03, GROUND, 0.10, f"b{x0:.1f}", 0.06)


def tray(c, x0, x1, y):
    c.polygon([(x0 + 0.10, y), (x1 - 0.10, y), (x1 - 0.04, y + 0.20), (x0 + 0.04, y + 0.20)], fill=SAND, color="ink", width=1.1)


def lamp(c, x):
    c.path([(x, Y1), (x, 1.86)], color="ink", width=1.4)
    c.polygon([(x - 0.24, 1.70), (x + 0.24, 1.70), (x + 0.12, 1.86), (x - 0.12, 1.86)], fill=tint("ink", 0.45), color="ink", width=1.0)
    for d in (-0.30, -0.15, 0.0, 0.15, 0.30):
        c.path([(x + 0.7 * d, 1.64), (x + 1.25 * d, 1.36)], color=SUN, width=1.6)


@figure("f12-08-seed-waits", size=(W, H), aspect="equal",
        alt="Four pictures. 1, 1879: bottles with sand and seeds lie slanting in the ground, mouths down. 2, 141 years: one bottle lies in the dark soil. 3, April 2021: the sand of the bottle "
            "is spread in a flat tray under a lamp. 4, weeks later: small green plants stand in the tray.")
def seed_waits(c):
    c.view(0, W, 0, H)
    rs = sh.rng("tray", 3)
    for k, (name, words) in enumerate((("1879", "buried"), ("141 years", "in the dark"), ("April 2021", "sand under a lamp"), ("weeks later", "20 plants"))):
        x0 = k * (PW + GAP)
        x1 = x0 + PW
        x = (x0 + x1) / 2
        if k == 0:
            ground(c, x0, x1)
            for y in (1.24, 0.94, 0.64):
                bottle(c, (x - 0.36, y + 0.07), 0.72, -13, k=0.55)
        elif k == 1:
            ground(c, x0, x1)
            rect(c, x0, Y0, x1, GROUND, tint("ink", 0.38))
            bottle(c, (x - 0.50, 1.02), 1.02, -13)
        else:
            lamp(c, x)
            tray(c, x0, x1, 0.66)
            rect(c, x0, 0.58, x1, 0.66, tint("#6B4A2F", 0.45), "ink", 0.8)
            for i in range(26):
                c.polygon(np.array([[-1, 0], [0, 0.6], [1, 0], [0, -0.6]]) * 0.017 + [rs.uniform(x0 + 0.14, x1 - 0.14), rs.uniform(0.70, 0.82)], fill="ink", color=None)
            if k == 3:
                for i in range(20):
                    px = x0 + (0.12 + 0.112 * (i // 2)) + 0.05 * (i % 2)
                    h = (0.36, 0.12)[i % 2] + 0.03 * ((3 * i) % 4 - 1)
                    c.path([(px, 0.85), (px, 0.85 + h)], color=STEM, width=1.0)
                    for a in (28, 152):
                        leaf(c, (px, 0.85 + h), a, 0.065, LEAF, width=0.4)
                    leaf(c, (px, 0.85 + h), 90, 0.05, LEAF2, width=0.4)
        c.path([(x0, Y0), (x1, Y0), (x1, Y1), (x0, Y1), (x0, Y0)], color="ink", width=0.9)
        head(c, x, H - 0.15, name)
        say(c, x, 0.14, words)
