"""F1, Chapter 8, fig:opening-plate. Two panels: what Brown saw, the jiggling track of a grain, and why it moves, the
grain knocked about by the water molecules around it. After Brown 1827 [brown1828] and Einstein 1905 [einstein1905].
"""

import numpy as np

from _f1_08 import CODE, KEY, crooked, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-08-opening-plate", size=(w(1), 3.0), panels=2, cols=2, aspect="equal",
        alt="Two panels. The left panel, marked what Brown saw, shows one large round grain seen through a"
            " microscope, with a jagged track of straight segments joining the places it sat at equal beats of a"
            " clock. The track never settles and never heads one way; it doubles back on itself. The right panel,"
            " marked why it moves, zooms in on the same grain surrounded by many tiny water molecules. Short arrows"
            " strike the grain from every side. At one instant more arrows push from the left than the right, so the"
            " grain lurches a little to the right; a moment later the imbalance points elsewhere. The grain is knocked"
            " about at random by its unseen neighbours.")
def opening_plate(a, b):
    # left: the recorded track of one grain, a random walk of straight segments between equal beats of a clock
    rng = np.random.default_rng(20270827)
    ang = rng.uniform(0, 2 * np.pi, 15)
    step = np.stack([np.cos(ang), np.sin(ang)], axis=1)
    path = np.concatenate([np.zeros((1, 2)), np.cumsum(step, axis=0)], axis=0)
    path = path - path.mean(axis=0)
    path = 5.0 + 1.5 * path                 # centre the track in a 0..10 panel
    a.path(path, color="ink", width=1.0)
    for p in path:
        a.point(p, color="ink", r=1.1)
    a.circle(path[-1], 0.9, fill=tint(KEY, 0.5), color=KEY, width=1.1)
    a.caption = "what Brown saw"

    # right: the same grain struck from every side, more arrows from the left at this instant, so it lurches right
    gx, gy, gr = 5.0, 5.0, 1.7
    b.circle((gx, gy), gr, fill=tint(KEY, 0.5), color=KEY, width=1.2)
    ring = 3.8
    for k in range(16):
        a0 = 2 * np.pi * k / 16
        mol = (gx + ring * np.cos(a0), gy + ring * np.sin(a0))
        b.circle(mol, 0.28, fill=tint("ink", 0.9), color="muted", width=0.6)
        hit = (gx + (gr + 0.15) * np.cos(a0), gy + (gr + 0.15) * np.sin(a0))
        b.segment(mol, hit, color="muted", width=0.8, arrow="->")
    for a0 in (np.pi - 0.5, np.pi, np.pi + 0.5):        # an extra push from the left at this instant
        start = (gx + (ring + 0.8) * np.cos(a0), gy + (ring + 0.8) * np.sin(a0))
        hit = (gx + (gr + 0.15) * np.cos(a0), gy + (gr + 0.15) * np.sin(a0))
        b.segment(start, hit, color="ink", width=1.1, arrow="->")
    crooked(b, (gx, gy), (gx + 1.4, gy + 0.2), color=KEY, width=1.2, steps=7, wobble=0.1)
    b.caption = "why it moves"
