"""M1, Chapter 10, fig:m1-10-summary (summary.md). Same ends, chosen substrate, held hilltop."""

import numpy as np

from _m1_10 import GREY, PLUM, head, lobes, ring, route, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.1
EDGES = [(0.02, 1.74), (1.82, 3.54), (3.62, W - 0.02)]


def ends(c, x):
    a, b = 0.62, 0.50
    route(c, [(x - 0.76, a), (x - 0.50, a), (x, 1.66), (x + 0.50, b), (x + 0.76, b)], GREY, 1.4)
    route(c, [(x - 0.76, a), (x - 0.50, a), (x, 1.02), (x + 0.50, b), (x + 0.76, b)], "protein", 2.2)
    say(c, x, 0.18, "sooner, not further")


def chosen(c, x):
    lobes(c, x - 0.14, 1.02, 0.92, 0)
    ring(c, x - 0.20, 1.02, 0.135)
    p = (x + 0.66, 1.34)
    for u in (-0.075, 0.075):
        c.circle((p[0] + u, p[1] - 0.05), 0.038, fill="white", color="ink", width=0.8)
    c.circle(p, 0.065, fill=tint("water", 0.55), color="ink", width=0.8)
    say(c, x, 0.18, "water stays out")


def held(c, x):
    """A body whose groove follows the bent stick. The straight stick lies above it."""
    y = 0.98
    bend = np.array([(-0.46, 0.13), (-0.28, 0.07), (-0.12, -0.05), (0.0, -0.13), (0.12, -0.05), (0.28, 0.07), (0.46, 0.13)])
    g = sh.spline([tuple(p) for p in bend], 10)
    out = sh.spline([(0.46, 0.055), (0.56, 0.06), (0.62, -0.04), (0.58, -0.26), (0.34, -0.50), (0.0, -0.55), (-0.34, -0.50), (-0.58, -0.26), (-0.62, -0.04), (-0.56, 0.06), (-0.46, 0.055)], 10)
    c.polygon([*[(x + p[0], y + p[1] - 0.075) for p in g], *[(x + p[0], y + p[1]) for p in out]], fill=PLUM, color="protein", width=1.3)
    c.spline([(x + p[0], y + p[1]) for p in bend], color="series1", width=4.5, cap="round")
    c.spline([(x - 0.46, y + 0.42), (x, y + 0.42), (x + 0.46, y + 0.42)], color="series1", width=4.5, cap="round")
    say(c, x, 0.18, "only the bent form fits")


@figure("m1-10-summary", size=(W, H), aspect="equal",
        alt="Three panels. Same ends: an energy path with a high grey hill and a low plum path between the same two levels. Chosen substrate: a plum enzyme with "
            "a cleft closed round a hexagon, and a small water molecule outside. Held hilltop: a plum body whose groove follows a bent stick, and above it a "
            "straight stick that does not fit the groove.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("Same ends", "Chosen substrate", "Held hilltop"), (ends, chosen, held), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.16, name)
        draw(c, (x0 + x1) / 2)
