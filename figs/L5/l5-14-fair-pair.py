"""L5, Chapter 14, fig:l5-14-fair-pair (02-what-else-differs.md). Two plans of a lane from above: an unfair choice of places
and a pair."""

import numpy as np

from _l5_14 import BLUE, CODE, GREEN, WOOD, ellipse, w  # noqa: F401
from bhb.figlib import figure, tint

PW, PH = 2.5, 1.95


def ground(p):
    p.view(0, PW, 0, PH)
    p.polygon([(0, 0.02), (PW, 0.02), (PW, PH - 0.02), (0, PH - 0.02)], fill=tint(GREEN, 0.88), color=None)
    p.polygon([(0, 0.78), (PW, 0.78), (PW, 1.2), (0, 1.2)], fill=tint("ink", 0.85), color=None)
    p.segment((0, 0.78), (PW, 0.78), color="muted", width=0.8)
    p.segment((0, 1.2), (PW, 1.2), color="muted", width=0.8)
    p.text((1.25, 0.99), "\\strut lane", color="mutedtext")


def leaves(p, x0, x1, y):
    rng = np.random.default_rng(3)
    xs = np.linspace(x0, x1, 22)
    p.polygon([(x, y + 0.07 + rng.uniform(-0.015, 0.015)) for x in xs] + [(x, y - 0.07 + rng.uniform(-0.015, 0.015)) for x in xs[::-1]],
              fill=tint(GREEN, 0.2), color="ink", width=0.8)


def wire(p, x0, x1, y):
    p.segment((x0, y), (x1, y), color="ink", width=1.0)
    for x in np.linspace(x0, x1, 6):
        p.circle((x, y), 0.04, color="ink", width=0.7, fill=tint(WOOD, 0.3), n=14)


@figure("l5-14-fair-pair", size=(w(1), 2.25), panels=2, aspect="equal",
        alt="Two plans of a lane seen from above. Panel a, unfair: the hedge lies on one side of the lane under a big tree,"
            " and the fence lies on the other side in the sun beside parked motorcycles. Panel b, a pair: hedge and fence"
            " lie on the same side of the lane, one after the other, and both are in the sun.")
def fair_pair(a, b):
    ground(a)
    t = np.linspace(0, 2 * np.pi, 90, endpoint=False)
    r = 0.4 + 0.025 * np.cos(11 * t)
    a.polygon([(0.6 + 1.25 * q * np.cos(s), 1.45 + q * np.sin(s)) for q, s in zip(r, t)], fill=tint(GREEN, 0.6), color=GREEN, width=0.9)
    leaves(a, 0.2, 1.0, 1.36)
    a.text((0.6, 1.63), "\\strut tree")
    a.text((1.42, 1.38), "\\strut hedge")
    wire(a, 1.4, 2.3, 0.62)
    a.text((1.85, 0.42), "\\strut fence")
    for x in np.arange(0.16, 1.2, 0.17):
        a.polygon(ellipse(0.045, 0.15, x, 0.58, 16), fill=tint("ink", 0.45), color="ink", width=0.6)
        a.segment((x - 0.07, 0.66), (x + 0.07, 0.66), color="ink", width=1.0)
    a.text((0.67, 0.28), "\\strut motorcycles")
    a.caption = "unfair"
    ground(b)
    leaves(b, 0.15, 1.1, 1.36)
    wire(b, 1.35, 2.3, 1.36)
    b.text((0.62, 1.6), "\\strut hedge")
    b.text((1.83, 1.6), "\\strut fence")
    b.caption = "a pair"
