"""A2, Chapter 3, fig:a2-03-opening-plate (index.md). Four forearms on a table in the sun."""

import numpy as np
from _a2_03 import BLOOD, arm, arms, darker, drop, lighter, w

from bhb.figlib import figure, tint

W, H = w(1), 3.35


@figure("a2-03-opening-plate", size=(W, H), aspect="equal",
        alt="Four forearms lie side by side on a wooden table. From top to bottom: the arm of a grown person with dark brown skin and drops of sweat; the small arm "
            "of a child with light brown skin and a plaster on the back of the hand; the arm of an old person with pale skin, brown spots and fine folds; and the arm of a grown "
            "person with brown skin and short hairs. Each hand has the same creases over its joints.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=tint("membrane", 0.80), color=None)
    for y in (0.86, 1.70, 2.54):
        c.path([(0, y), (W, y)], color=tint("membrane", 0.50), width=0.9)
    rng = np.random.default_rng(3)
    for y in (0.30, 0.62, 1.10, 1.42, 1.98, 2.30, 2.80, 3.10):
        a = rng.uniform(0.2, 3.0)
        c.spline([(a, y), (a + 0.7, y + 0.03), (a + 1.5, y - 0.02), (a + 2.1, y + 0.01)], color=tint("membrane", 0.62), width=0.5)
    tones = arms()
    dark, child, old, brown = "#5C3C2B", tones[6][1], tones[97][1], tones[1][1]

    put = arm(c, 3.05, 2.90, 1.16, dark, flip=True, long=2.7)
    for x, y, r in ((-1.7, 0.10, 0.032), (-1.35, -0.09, 0.026), (-1.0, 0.07, 0.034), (-0.72, -0.05, 0.022), (-2.15, -0.06, 0.028), (-0.35, 0.05, 0.026), (0.2, -0.06, 0.024), (-2.4, 0.09, 0.022)):
        q = put([(x, y)])[0]
        c.polygon(drop(q[0], q[1], r), fill=lighter("#7FB6CC", 0.35), color=darker("#7FB6CC", 0.35), width=0.6)
        c.circle((q[0] - 0.3 * r, q[1] + 0.2 * r), 0.25 * r, fill="white", color=None)

    put = arm(c, 2.15, 2.03, 0.80, child, long=2.8)
    a = put([(0.13, -0.09), (0.42, -0.02), (0.38, 0.10), (0.09, 0.03)])
    c.polygon(a, fill="#EBCB9B", color=darker("#EBCB9B", 0.4), width=0.7)
    m = put([(0.21, -0.055), (0.32, -0.028), (0.29, 0.065), (0.18, 0.038)])
    c.polygon(m, fill="white", color=darker("#EBCB9B", 0.3), width=0.4)
    c.circle(tuple(m.mean(axis=0)), 0.018, fill=BLOOD, color=None)

    put = arm(c, 3.30, 1.36, 1.08, old, flip=True, long=3.2)
    for x, y, r in ((-0.15, 0.06, 0.03), (0.12, -0.05, 0.035), (0.25, 0.08, 0.025), (0.33, -0.08, 0.022), (-0.5, -0.05, 0.026), (-0.8, 0.08, 0.03), (0.05, 0.10, 0.02), (-1.2, -0.02, 0.024)):
        q = put([(x, y)])[0]
        c.polygon(np.array([q + [r * 1.1 * np.cos(t), r * 0.75 * np.sin(t)] for t in np.linspace(0, 2 * np.pi, 20)[:-1]]), fill="#B98C68", color=None)
    for x in np.linspace(-2.7, 0.0, 22) + rng.uniform(-0.05, 0.05, 22):
        y, k = rng.uniform(-0.07, 0.07), rng.uniform(0.4, 1.0)
        c.spline(put([(x, y + 0.09 * k), (x + 0.03 * k, y), (x - 0.01, y - 0.08 * k)]), color=darker(old, 0.18), width=0.6)

    put = arm(c, 2.62, 0.38, 1.14, brown, flip=False, long=2.6)
    for x in np.linspace(-2.45, -0.15, 34):
        y = rng.uniform(-0.17, 0.17)
        c.spline(put([(x, y), (x + 0.06, y - 0.015), (x + 0.11, y - 0.045)]), color=darker(brown, 0.60), width=0.5)
