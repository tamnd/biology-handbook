"""F2, Chapter 5, fig:lab-setup. The kitchen test: oil beads on water in a glass, a drop of washing-up liquid, and a
second glass in which the oil has broken into a cloud of tiny droplets."""

import numpy as np

from _f2_05 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint

OIL = "membrane"


def glass(c, x0, waterline=2.2):
    pts = [(x0, 2.8), (x0 + 0.2, 0.2), (x0 + 1.6, 0.2), (x0 + 1.8, 2.8)]
    c.polyline(pts, color="ink", width=1.1)
    # water body
    c.polygon([(x0 + 0.21, 0.25), (x0 + 1.59, 0.25), (x0 + 1.7, waterline), (x0 + 0.1, waterline)],
              fill=tint(WATER, 0.65), color=None)
    return x0 + 0.9, waterline


@figure("f2-05-lab-setup", size=(w(0.7), 2.4), aspect="auto",
        alt="A clear glass of water with a little cooking oil on the surface gathered into flat beads. Beside it a"
            " bottle of washing-up liquid with one drop falling. An arrow leads to a second glass in which the oil has"
            " broken into a cloudy haze of tiny droplets spread through the water.")
def lab_setup(c):
    rng = np.random.default_rng(2)
    # left glass: oil in beads on the surface
    cx, wl = glass(c, 0.2)
    for dx in (-0.5, -0.1, 0.3, 0.6):
        c.circle((cx + dx, wl + 0.05), 0.12, fill=tint(OIL, 0.4), color=OIL, width=0.6)
    c.text((cx, -0.15), "oil beads up", pos="below", size="footnotesize", color="mutedtext")

    # washing-up liquid bottle with a drop
    c.rounded_rect(2.5, 1.6, 3.0, 2.7, 0.1, color="ink", width=0.9, fill=tint("signal", 0.6))
    c.segment((2.75, 2.7), (2.75, 2.95), color="ink", width=0.9)
    c.circle((2.75, 1.35), 0.08, fill=tint("signal", 0.4), color="signal", width=0.5)
    c.text((2.75, 1.0), "1 drop", pos="below", size="footnotesize", color="mutedtext")

    # arrow to the second glass
    c.arrow((3.3, 1.4), (4.0, 1.4), color="accent", width=1.2)

    # right glass: oil dispersed into a cloud
    cx2, wl2 = glass(c, 4.2)
    for _ in range(45):
        c.circle((cx2 + rng.uniform(-0.6, 0.6), rng.uniform(0.4, wl2)), 0.05,
                 fill=tint(OIL, 0.45), color=OIL, width=0.2)
    c.text((cx2, -0.15), "oil spreads", pos="below", size="footnotesize", color="mutedtext")
