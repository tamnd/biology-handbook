"""F2, Chapter 6, fig:surface-net. Why water has a surface tension. A molecule deep in the water is pulled equally on
all sides, so the pulls cancel. A molecule at the surface has no neighbours above, so it is pulled inward."""

import math

from _f2_06 import CODE, WATER, w, water_molecule
from bhb.figlib import figure, tint


def pulled(c, at, ways, color):
    """A molecule with its neighbours all round and an arrow towards each of them."""
    for a in ways:
        b = math.radians(a)
        q = (at[0] + 0.52 * math.cos(b), at[1] + 0.52 * math.sin(b))
        water_molecule(c, q, r=0.05, angle=a + (70 if a else 250))
        c.arrow((at[0] + 0.14 * math.cos(b), at[1] + 0.14 * math.sin(b)),
                (at[0] + 0.4 * math.cos(b), at[1] + 0.4 * math.sin(b)), color=color, width=1.2)
    water_molecule(c, at, r=0.08, angle=-90)


@figure("f2-06-surface-net", size=(w(0.8), 2.5),
        alt="A body of water with a flat top surface and air above. One molecule deep inside is shown with arrows"
            " pulling it equally in all directions, so the pulls balance. One molecule at the surface is shown with"
            " arrows pulling it down and sideways but none upward into the air, so there is a net downward pull. A"
            " label marks the unbalanced pull at the surface, and a note reads: the surface is pulled tight.")
def surface_net(c):
    c.polygon([(0, 0), (4.1, 0), (4.1, -1.75), (0, -1.75)], color=None, fill=tint(WATER, 0.85))
    c.segment((0, 0), (4.1, 0), color=WATER, width=1.5)
    c.text((3.9, 0.03), "air", pos="above")
    c.text((3.9, -0.03), "water", pos="below")
    pulled(c, (0.9, -0.12), (180, 225, 270, 315, 0), "accent")
    c.text((0.9, 0.03), "surface: pulled inward", pos="above", color="accent")
    pulled(c, (2.75, -0.95), range(0, 360, 60), "ink")
    c.text((2.75, -1.75), "deep: the pulls balance", pos="above")
    c.text((2.05, -1.8), "the surface is pulled tight", pos="below")
