"""C1, Chapter 2, fig:caulerpa-photo. Our own drawing of the green seaweed Caulerpa, feather-shaped fronds on a
sandy floor. We draw it ourselves: the book cannot yet embed a photograph. Not to scale."""

import numpy as np

from bhb.figlib import HALF, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING  # noqa: F401

GREEN = tint(LIVING, 0.25)
SAND = tint("membrane", 0.72)


def frond(c, base, height, tilt):
    """A feather-shaped frond: a central stalk with short leaflets along both sides."""
    a = np.radians(tilt)
    up = np.array([np.sin(a), np.cos(a)])
    side = np.array([up[1], -up[0]])
    tip = base + height * up
    c.path([base, tip], color=GREEN, width=1.6)
    n = 9
    for i in range(1, n + 1):
        t = i / (n + 1)
        p = base + t * height * up
        leaf = (0.42 * height) * (1 - t) + 0.08 * height
        for s in (1, -1):
            q = p + s * leaf * side + 0.12 * height * up
            c.path([p, q], color=GREEN, width=1.1)


@figure("c1-02-caulerpa-photo", size=(HALF, 2.4), aspect="equal",
        alt="A dense bed of bright green, feather-shaped fronds on a sandy sea floor.")
def caulerpa_photo(c):
    c.polygon([(-24, -6), (24, -6), (24, -12), (-24, -12)], color=None, fill=SAND)
    rng = np.random.default_rng(5)
    for x in np.linspace(-22, 22, 11):
        frond(c, np.array([x + rng.uniform(-1, 1), -6]), rng.uniform(16, 24), rng.uniform(-14, 14))
    bio.not_to_scale(c, (0, -15))
