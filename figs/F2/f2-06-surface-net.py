"""F2, Chapter 6, fig:surface-net. Why water has a surface tension. A molecule deep in the water is pulled equally on
all sides, so the pulls cancel. A molecule at the surface has no neighbours above, so it is pulled inward."""

import math

from _f2_06 import CODE, WATER, water_molecule, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f2-06-surface-net", size=(w(0.8), 2.6), aspect="auto",
        alt="A body of water with a flat top surface and air above. One molecule deep inside is shown with arrows"
            " pulling it equally in all directions, so the pulls balance. One molecule at the surface is shown with"
            " arrows pulling it down and sideways but none upward into the air, so there is a net downward pull. A"
            " label marks the unbalanced pull at the surface.")
def surface_net(c):
    surf = 3.1
    # water body
    c.polygon([(0.2, 0.2), (5.0, 0.2), (5.0, surf), (0.2, surf)], fill=tint(WATER, 0.82),
              color=WATER, width=0.8)
    c.text((4.6, surf + 0.25), "air", pos="above", size="footnotesize", color="mutedtext")
    c.text((4.6, 0.45), "water", pos="right", size="footnotesize", color="mutedtext")

    # surface molecule, pulled down and sideways but not up
    sm = (1.7, surf)
    water_molecule(c, sm, r=0.17, angle=-90.0, color=WATER)
    for ang in (200, 250, 290, 340):
        a = math.radians(ang)
        c.arrow(sm, (sm[0] + 0.55 * math.cos(a), sm[1] + 0.55 * math.sin(a)), color="accent", width=0.9)
    c.text((1.7, surf + 0.35), "surface: pulled inward", pos="above", size="footnotesize", color="accent")

    # deep molecule, pulled equally on all sides
    dm = (3.5, 1.3)
    water_molecule(c, dm, r=0.17, angle=90.0, color=WATER)
    for k in range(8):
        a = math.radians(45 * k)
        c.arrow(dm, (dm[0] + 0.5 * math.cos(a), dm[1] + 0.5 * math.sin(a)), color="ink", width=0.7)
    c.text((3.5, 0.35), "deep: pulls balance", pos="below", size="footnotesize", color="mutedtext")
