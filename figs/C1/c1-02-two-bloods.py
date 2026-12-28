"""C1, Chapter 2, fig:two-bloods. The red cells of an elephant and a mouse at one scale."""

import numpy as np

from _c1_kit import elephant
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


@figure("c1-02-two-bloods", size=(4.8, 3.3), aspect="equal",
        alt="Two round fields of view at the same scale. The left field holds pale red discs of an elephant, the "
            "right field discs of a mouse that are a little smaller. A scale bar of 10 micrometres stands below "
            "both. Small outlines of an elephant and a mouse, not to scale, name the fields.")
def two_bloods(c):
    assert round(ELEPHANT, 1) == 8.0 and round(MOUSE, 1) == 6.0
    left, right = -FIELD - 5, FIELD + 5
    field(c, left, 15, ELEPHANT, seed=3)
    field(c, right, 15, MOUSE, seed=17)
    ground = FIELD + 5
    elephant(c, (left - 4, ground), 40)
    bio.mouse(c, at=(right - 18, ground), long=24)
    c.text((left - 4, ground + 26), "elephant", pos="above")
    c.text((right, ground + 26), "mouse", pos="above")
    bio.not_to_scale(c, (0, ground + 24), pos="above")
    bio.scale_bar(c, (-5, -FIELD - 1), 10)
