"""C1, Chapter 2, fig:caulerpa-photo. Our own drawing of the green seaweed Caulerpa, feather-shaped fronds on a
sandy floor. We draw it ourselves: the book cannot yet embed a photograph. Not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import HALF, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING  # noqa: F401

def frond(c, base, height, tilt, colour):
    """A feather-shaped frond: a midrib with short leaflets in pairs, shorter towards the tip."""
    a = np.radians(tilt)
    up = np.array([np.sin(a), np.cos(a)])
    side = np.array([up[1], -up[0]])
    c.path([base, base + height * up], color=colour, width=1.6)
    for t in np.linspace(0.14, 0.97, 19):
        p = base + t * height * up
        long = 0.15 * np.sqrt(max(1 - ((t - 0.35) / 0.7) ** 2, 0.02))
        for s in (1, -1):
            c.path([p, p + s * long * side + 0.045 * up], color=colour, width=1.5)


@figure("c1-02-caulerpa-photo", size=(4.0, 2.1), alt="A drawing of a dense bed of bright green, feather-shaped fronds on a sandy sea floor. Creeping stems"
            " on the sand join the fronds.")
def caulerpa_photo(c):
    inches(c, 4.0, 2.1)
    rng = np.random.default_rng(5)
    for y, tone, xs in ((0.62, 0.55, np.linspace(0.45, 3.65, 9)), (0.42, 0.2, np.linspace(0.25, 3.5, 8))):
        ground = [(x, y + 0.03 * np.sin(4 * x + 9 * y)) for x in np.linspace(0, 3.88, 60)]
        c.path([*ground, (3.88, 0.1), (0, 0.1)], color=None, closed=True, fill=tint("membrane", 0.62 + 0.12 * tone))
        c.spline([(x, y + 0.03 + 0.03 * np.sin(4 * x + 9 * y)) for x in np.linspace(xs[0] - 0.2, xs[-1] + 0.25, 30)],
                 color=tint(LIVING, tone), width=2.4)                 # the creeping stem
        for x in xs:
            base = np.array([x, y + 0.03 + 0.03 * np.sin(4 * x + 9 * y)])
            for k in (-0.04, 0.0, 0.05):                              # the holdfasts in the sand
                c.path([base, base + (2 * k, -0.13)], color=tint(LIVING, tone), width=0.7)
            frond(c, base, rng.uniform(0.95, 1.3), rng.uniform(-9, 9), tint(LIVING, tone))
    bio.not_to_scale(c, (1.94, 0.13))
