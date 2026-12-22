"""C1, Chapter 2, fig:two-bloods. The red cells of an elephant and a mouse at one scale."""

import numpy as np

from bhb.figlib import WIDE, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE  # noqa: F401

# red cell width (micrometres): the human disc is 7.5 at a cell volume of 99; width grows as the cube root of volume.
# elephant volume 121 (steyrer2021), mouse volume 50.74 (silvasantana2020).
ELEPHANT = 7.5 * (121.0 / 99.0) ** (1 / 3)
MOUSE = 7.5 * (50.74 / 99.0) ** (1 / 3)
FIELD = 30.0        # radius of each round field, micrometres
RED = tint("energy", 0.5)
PALE = tint("energy", 0.82)


def disc(c, centre, d, edge, seed):
    """One red cell of diameter d. Flat on: a pale ring. On edge: a thin dumb-bell seen from the side."""
    r = d / 2
    rng = np.random.default_rng(seed)
    a = rng.uniform(0, np.pi)
    u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    if edge:
        t = np.linspace(0, 2 * np.pi, 48)
        w = 0.34 * r * (1 - 0.55 * np.cos(2 * t))       # a dent on each flat side
        pts = [centre + r * np.cos(s) * u + w0 * np.sin(s) * v for s, w0 in zip(t, w)]
        c.spline(pts, color="ink", width=0.6, closed=True, fill=RED)
    else:
        c.circle(centre, r, fill=RED, color="ink", width=0.6)
        c.circle(centre, 0.52 * r, fill=PALE, color=None)


def field(c, cx, cells, d, seed):
    """A round field of view at cx, filled with about `cells` red cells of diameter d without much overlap."""
    c.circle((cx, 0), FIELD, color="muted", width=1.0, fill="white")
    rng = np.random.default_rng(seed)
    placed = []
    tries = 0
    while len(placed) < cells and tries < 4000:
        tries += 1
        rr = (FIELD - d) * np.sqrt(rng.uniform(0, 1))
        th = rng.uniform(0, 2 * np.pi)
        p = np.array([cx + rr * np.cos(th), rr * np.sin(th)])
        if all(np.hypot(*(p - q)) > 0.92 * d for q in placed):
            placed.append(p)
    for i, p in enumerate(placed):
        disc(c, p, d, edge=(i % 6 == 0), seed=seed + i)


@figure("c1-02-two-bloods", size=(WIDE, 3.0), aspect="equal",
        alt="Two round fields of view at the same scale. The left field holds pale red discs of an elephant, the "
            "right field discs of a mouse that are a little smaller. A scale bar of 10 micrometres stands below "
            "both. Small outlines of an elephant and a mouse, not to scale, name the fields.")
def two_bloods(c):
    assert round(ELEPHANT, 1) == 8.0 and round(MOUSE, 1) == 6.0
    left, right = -FIELD - 6, FIELD + 6
    field(c, left, 15, ELEPHANT, seed=3)
    field(c, right, 15, MOUSE, seed=17)
    bio.mouse(c, at=(right, FIELD + 20), long=40)
    _elephant(c, (left, FIELD + 18), 48)
    c.text((left, FIELD + 34), "elephant", pos="center", color="muted")
    c.text((right, FIELD + 34), "mouse", pos="center", color="muted")
    bio.not_to_scale(c, (0, FIELD + 26))
    bio.scale_bar(c, (-5, -FIELD - 8), 10)


def _elephant(c, at, w):
    """A plain side outline of an elephant, to name a field. Not to scale."""
    x, y = at
    s = w / 48
    body = [(-22, 2), (-20, 12), (-10, 18), (4, 20), (16, 18), (22, 12), (23, 2), (20, -2), (14, -1),
            (8, -2), (-6, -2), (-16, -1), (-20, -2)]
    c.spline([(x + px * s, y + py * s) for px, py in body], color="muted", width=1.0, closed=True,
             fill="light")
    # trunk and ear
    c.spline([(x + px * s, y + py * s) for px, py in [(20, 6), (26, 2), (28, -6), (26, -14), (23, -18)]],
             color="muted", width=2.2)
    c.circle((x + 10 * s, y + 8 * s), 7 * s, fill="light", color="muted", width=0.9)
    for lx in (-16, -6, 10, 18):        # four legs
        c.path([(x + lx * s, y - 1 * s), (x + lx * s, y - 16 * s)], color="muted", width=3.0)
    c.path([(x - 22 * s, y + 2 * s), (x - 27 * s, y - 2 * s), (x - 26 * s, y - 8 * s)], color="muted", width=1.6)
