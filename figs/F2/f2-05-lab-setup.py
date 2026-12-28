"""F2, Chapter 5, fig:lab-setup. The kitchen test: oil beads on water in a glass, a drop of washing-up liquid, and a
second glass in which the oil has broken into a cloud of tiny droplets."""

import math

from _f2_05 import CODE, WATER, w
from bhb.figlib import figure, tint

import numpy as np

OIL = "membrane"


def glass(c, x, cloudy=False):
    """A glass with its middle at x, in inches, filled to the height 0.85."""
    side = lambda y: 0.4 + 0.1 * y / 1.15
    c.polygon([(x - side(0.03), 0.03), (x + side(0.03), 0.03), (x + side(0.85), 0.85), (x - side(0.85), 0.85)],
              fill=tint(WATER, 0.7), color=None)
    if cloudy:
        rng = np.random.default_rng(2)
        for _ in range(120):
            y = rng.uniform(0.07, 0.81)
            c.circle((x + rng.uniform(-1, 1) * (side(y) - 0.04), y), 0.018, fill=tint(OIL, 0.3), color=None)
    c.segment((x - side(0.85), 0.85), (x + side(0.85), 0.85), color=WATER, width=0.8)
    c.polyline([(x - 0.5, 1.15), (x - 0.4, 0), (x + 0.4, 0), (x + 0.5, 1.15)], width=1.1)


@figure("f2-05-lab-setup", size=(w(0.7), 2.3),
        alt="A clear glass of water with a spoon pouring a little cooking oil onto the surface, where the oil gathers"
            " into flat beads. Beside the glass stands a bottle of washing-up liquid with one drop falling from it."
            " An arrow leads to a second glass, after the drop is stirred in, in which the oil has broken into a"
            " cloudy haze of tiny droplets.")
def lab_setup(c):
    glass(c, 0)
    # flat beads of oil on the water, and a spoon that pours more
    for x, half in ((-0.3, 0.09), (-0.06, 0.12), (0.24, 0.13)):
        c.path([(x + half * math.cos(t), 0.86 + (0.045 if math.sin(t) > 0 else 0.03) * math.sin(t))
                for t in np.linspace(0, 2 * math.pi, 40)], fill=tint(OIL, 0.35), color=OIL, width=0.8, closed=True)
    c.spline([(-0.12, 1.42), (-0.06, 1.38), (-0.05, 1.2), (-0.055, 0.93)], color=OIL, width=1.8)
    c.path([(-0.3 + 0.2 * math.cos(t), 1.44 + 0.1 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 30)],
           fill=tint(OIL, 0.4), color="ink", width=1.0, closed=True)
    c.segment((-0.5, 1.44), (-0.95, 1.6), width=2.0)
    c.text((-0.02, 1.5), "oil", pos="above right", gap=0)
    c.text((0, -0.05), "oil beads up", pos="below")
    # the washing-up liquid, upside down, with one falling drop
    x = 1.25
    c.rounded_rect(x - 0.17, 0.98, x + 0.17, 1.62, 0.06, width=1.0, fill=tint("signal", 0.6))
    c.polygon([(x - 0.05, 0.98), (x + 0.05, 0.98), (x + 0.03, 0.86), (x - 0.03, 0.86)], width=0.9, fill="white")
    c.circle((x, 0.72), 0.045, fill=tint("signal", 0.3), color="signal", width=0.7)
    c.text((x + 0.08, 0.72), "1 drop", pos="right", gap=1)
    c.arrow((0.75, 0.42), (1.8, 0.42), color="accent", width=1.3)
    glass(c, 2.5, cloudy=True)
    c.text((2.5, -0.05), "oil spreads", pos="below")
