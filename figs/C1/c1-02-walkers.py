"""C1, Chapter 2, fig:walkers. Twenty random walks from the centre of a cell after 1, 10 and 100 steps. Simulated."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, KEY  # noqa: F401

WALKERS = 20
STEP = 1.0
RADIUS = 22.0       # radius of the drawn cell, in step lengths


def walks(seed):
    """The paths of WALKERS random walks of 100 unit steps from the origin, one fixed set."""
    rng = np.random.default_rng(seed)
    a = rng.uniform(0, 2 * np.pi, (WALKERS, 100))
    steps = STEP * np.stack([np.cos(a), np.sin(a)], axis=2)
    path = np.cumsum(steps, axis=1)
    return np.concatenate([np.zeros((WALKERS, 1, 2)), path], axis=1)


def panel(c, paths, n):
    """One cell with the first n steps of every walk; the walk of one molecule is drawn in the accent colour."""
    c.circle((0, 0), RADIUS, fill=tint("plastid", 0.86), color="ink", width=1.0)
    c.circle((0, 0), np.sqrt(n) * STEP, color="muted", width=0.7, dash="dashed")        # the typical distance
    for w in range(WALKERS):
        pts = paths[w, : n + 1]
        key = w == 0
        c.path(pts, color=KEY if key else "muted", width=1.1 if key else 0.5)
        c.point(pts[-1], color=KEY if key else "ink", r=1.6 if key else 1.0)


@figure("c1-02-walkers", size=(FULL, 2.15), panels=3,
        alt="Three round cells side by side, each with 20 thin crooked paths that start at the centre. After 1 "
            "step the ends form a small ring. After 10 steps they lie in a small cloud. After 100 steps the "
            "cloud is about ten times as wide as the first ring, not a hundred times.")
def walkers(a, b, c):
    assert round(np.sqrt(100) / np.sqrt(1)) == 10
    paths = walks(20270101)
    assert np.hypot(*np.moveaxis(paths, 2, 0)).max() < RADIUS
    for panel_c, n, cap in ((a, 1, "1 step"), (b, 10, "10 steps"), (c, 100, "100 steps")):
        panel_c.view(-RADIUS - 0.3, RADIUS + 0.3, -RADIUS - 4.5, RADIUS + 0.3)
        panel(panel_c, paths, n)
        panel_c.caption = cap
    bio.not_to_scale(a, (0, -RADIUS - 0.3))
