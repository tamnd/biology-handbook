"""F1, Chapter 8, fig:opening-plate. Two panels: what Brown saw, the jiggling track of a grain, and why it moves, the
grain knocked about by the water molecules around it. After Brown 1827 [brown1828] and Einstein 1905 [einstein1905].
"""

import numpy as np

from _f1_08 import CODE, KEY, w  # noqa: F401
from bhb.figlib import figure, tint


SEED = 148          # a walk that stays in the panel and crosses its own track


@figure("f1-08-opening-plate", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Two panels. The left panel, marked what Brown saw, shows one large round grain seen through a"
            " microscope, with a jagged track of straight segments joining the places it sat at equal beats of a"
            " clock. The track never settles and never heads one way; it doubles back on itself. The right panel,"
            " marked why it moves, zooms in on the same grain surrounded by many tiny water molecules. Short arrows"
            " strike the grain from every side. At one instant more arrows push from the left than the right, so the"
            " grain lurches a little to the right; a moment later the imbalance points elsewhere. The grain is knocked"
            " about at random by its unseen neighbours.")
def opening_plate(a, b):
    # left: the recorded track of one grain, a random walk of straight segments between equal beats of a clock
    rng = np.random.default_rng(SEED)
    ang = rng.uniform(0, 2 * np.pi, 22)
    path = np.concatenate([np.zeros((1, 2)), np.cumsum(np.stack([np.cos(ang), np.sin(ang)], axis=1), axis=0)])
    path = 5.0 + 1.6 * (path - (path.max(axis=0) + path.min(axis=0)) / 2)      # the track in the middle of the panel
    a.circle(path[-1], 0.85, fill=tint(KEY, 0.75), color=KEY, width=1.1)
    a.path(path, color="ink", width=0.9)
    for p in path:
        a.point(p, color="ink", r=1.2)
    a.caption = "what Brown saw"
    # right: the same grain among water molecules; at this instant five push from the left and only three elsewhere
    g, r = np.array([5.0, 5.0]), 1.7
    b.circle(g, r, fill=tint(KEY, 0.75), color=KEY, width=1.2)

    def water(p):
        b.circle(p, 0.2, fill=tint("ink", 0.85), color="muted", width=0.6)

    used = []
    for deg in (130, 155, 180, 205, 230, 62, 0, -62):
        out = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
        p = g + 3.0 * out
        water(p)
        used.append(p)
        b.segment(p - 0.22 * out, g + (r + 0.08) * out, color="ink", width=1.0, arrow="->")
    rng = np.random.default_rng(3)
    while len(used) < 34:                       # the molecules that miss the grain at this instant
        p = rng.uniform(0.6, 9.4, 2)
        if np.hypot(*(p - g)) > 2.4 and min(np.hypot(*(p - q)) for q in used) > 0.95:
            water(p)
            used.append(p)
    b.segment(g - (0.6, 0), g + (0.9, 0), color=KEY, width=1.6, arrow="->")
    b.caption = "why it moves"
