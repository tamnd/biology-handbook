"""L5, Chapter 13, fig:l5-13-opening-plate (index.md). A pond cut open from the side at dusk. Our own drawing; no real place, and the number of fish is made up."""

import numpy as np

from _l5_13 import BLUE, BROWN, CODE, GREEN, ellipse, fish, person, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.4
FISH = [(2.75, 1.32, 0.42, 0, -4), (3.55, 1.42, 0.34, 1, 3), (4.55, 1.3, 0.4, 0, 5), (3.15, 1.04, 0.3, 0, 0), (4.05, 1.12, 0.46, 1, -3),
        (2.85, 0.8, 0.44, 1, 4), (3.6, 0.8, 0.32, 0, 6), (4.45, 0.92, 0.3, 1, 0), (4.72, 1.08, 0.24, 0, 0), (3.35, 0.56, 0.4, 0, -3),
        (4.02, 0.56, 0.3, 1, 0), (4.5, 0.62, 0.36, 0, 4), (2.42, 1.08, 0.26, 1, 0), (3.08, 1.24, 0.22, 1, 0), (3.95, 0.86, 0.22, 0, 0)]
assert len(FISH) == 15


@figure("l5-13-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a pond cut open from the side at dusk. Two people stand on the bank, one with a notebook. On the water are three rings. Below, fifteen fish swim"
            " among weeds. Labels read what you see, and what is there.")
def opening(c):
    c.view(0, W, 0, H)
    # the sky at dusk, the far bank and the water
    c.polygon([(0, 1.95), (1.5, 1.95), (1.5, 2.12), (0, 2.12)], fill=tint(BROWN, 0.78), color=None)
    for k in range(6):
        c.polygon([(0, 2.1 + 0.217 * k), (W, 2.1 + 0.217 * k), (W, 2.32 + 0.217 * k), (0, 2.32 + 0.217 * k)], fill=tint(BROWN if k < 3 else BLUE, 0.78 + 0.05 * k if k < 3 else 0.93 - 0.05 * (k - 3)), color=None)
    c.circle((4.45, 2.42), 0.13, color=None, fill=tint("rna", 0.45), n=40)
    t = np.linspace(0, 1, 40)
    c.polygon([(1.2, 2.05)] + [(1.2 + (W - 1.2) * u, 2.05 + min(1.0, 5 * u) * (0.15 + 0.05 * np.sin(9 * u) + 0.03 * np.sin(23 * u))) for u in t] + [(W, 2.05)], fill=tint(GREEN, 0.4), color=None)
    c.polygon([(1.5, 1.7), (W, 1.7), (W, 2.08), (1.35, 2.08)], fill=tint(BLUE, 0.72), color=None)
    c.polygon([(1.5, 1.7), (W, 1.7), (W, 0.2), (1.5, 0.2)], fill=tint(BLUE, 0.5), color=None)
    c.segment((1.6, 1.7), (W, 1.7), color="ink", width=1.0)
    # the ground
    c.spline([(-0.2, -0.3), (-0.2, 2.02), (0.4, 2.1), (1.25, 2.08), (1.6, 1.86), (1.95, 1.3), (2.3, 0.72), (2.9, 0.36), (3.8, 0.28), (4.5, 0.34), (5.0, 0.7), (5.6, 1.2), (5.6, -0.3)],
             closed=True, fill=tint(BROWN, 0.55), color="ink", width=1.0)
    c.polygon([(W, -0.1), (W + 0.5, -0.1), (W + 0.5, H), (W, H)], fill="white", color=None)
    # weeds and reeds
    rng = np.random.default_rng(5)
    for x, y, tall in ((2.55, 0.5, 0.42), (2.65, 0.45, 0.3), (3.0, 0.34, 0.2), (3.75, 0.28, 0.24), (3.83, 0.28, 0.2), (4.2, 0.3, 0.2), (4.82, 0.52, 0.55), (4.9, 0.6, 0.4), (4.98, 0.66, 0.6)):
        for m in range(3):
            q = np.linspace(0, 1, 8)
            lean = rng.uniform(-0.09, 0.09)
            c.spline(np.stack([x + 0.03 * m + lean * q + 0.02 * np.sin(7 * q + m), y + tall * (0.75 + 0.12 * m) * q], axis=1), color=tint(GREEN, 0.05), width=1.4)
    for k in range(9):
        x = 3.05 + 0.055 * k
        c.path([(x, 2.06), (x + 0.03 * (k % 3 - 1), 2.42 + 0.07 * (k % 4))], color=tint(GREEN, 0.0), width=1.2)
    for a, b, s, m, angle in FISH:
        fish(c, a, b, s, mirror=bool(m), angle=angle)
    # three rings where a fish has jumped
    for r in (0.09, 0.21, 0.36):
        c.path(np.vstack([ellipse(r, 0.32 * r, n=40, x=2.45, y=1.89), ellipse(r, 0.32 * r, n=40, x=2.45, y=1.89)[:1]]), color="ink", width=0.9)
    person(c, 0.45, 2.09, 0.88, tint("accent", 0.35), point=True)
    person(c, 1.02, 2.08, 0.84, tint(GREEN, 0.35), book=True)
    say(c, 2.0, 2.92, "what you see", pos="right")
    c.segment((2.45, 2.82), (2.45, 2.03), color="ink", width=0.7)
    c.rounded_rect(0.18, 0.72, 1.3, 0.98, 0.04, color=None, fill="white")
    say(c, 0.74, 0.85, "what is there")
    c.segment((1.3, 0.85), (2.6, 0.85), color="ink", width=0.7)
