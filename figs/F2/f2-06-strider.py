"""F2, Chapter 6, fig:strider. A water strider on a pond, each foot pressing a dimple into the tight surface without
breaking it (left), and a close view of one foot with the surface pushing back up (right)."""

import math

from _f2_06 import CODE, WATER, strider as insect, w
from bhb.figlib import figure, tint

import numpy as np


@figure("f2-06-strider", size=(w(0.95), 2.0),
        alt="On the left, a water strider insect standing on the surface of a pond, its six legs each pressing a"
            " small dimple into the water without breaking through, with its body held clear of the surface. On the"
            " right, a close view of one foot: the surface of the water bends down into a dimple under the foot, and"
            " small arrows show the tight surface pushing back up on the foot. A caption notes the insect rests on"
            " the skin, not in the water.")
def strider(c):
    # left: the whole insect on the surface
    insect(c, (0, 0), s=1.0, bed=0.4)
    c.text((0, -0.47), "rests on the skin, not in the water", pos="below")
    # right: a close view of one foot in its dimple
    x0 = 2.8
    top = lambda x: 0.35 - 0.42 * math.exp(-((x / 0.3) ** 2))
    skin = [(x0 + x, top(x)) for x in np.linspace(-1.0, 1.0, 121)]
    c.polygon(skin + [(x0 + 1.0, -0.4), (x0 - 1.0, -0.4)], color=None, fill=tint(WATER, 0.75))
    c.curve(skin, color=WATER, width=1.5)
    c.polygon([(x0 - 0.05, 0.0), (x0 + 0.05, 0.0), (x0 + 0.27, 0.85), (x0 + 0.15, 0.85)], color=None, fill="ink")
    c.circle((x0, 0.0), 0.052, color=None, fill="ink")
    c.text((x0 + 0.27, 0.7), "foot", pos="right")
    for x, dx in ((-0.2, 0.1), (0.0, 0.0), (0.2, -0.1)):
        c.arrow((x0 + x, top(x) - 0.3), (x0 + x + dx, top(x) - 0.03 + 0.02), color="accent", width=1.3)
    c.text((x0, -0.47), "surface pushes back", pos="below", color="accent")
