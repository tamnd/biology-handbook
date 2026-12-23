"""F2, Chapter 2, fig:orbitals. The shapes that build the first shells: one round s orbital and three dumbbell p
orbitals, pointing along three directions at right angles. Each shape is a map of where the electron is likely to be,
and holds at most two electrons, so the four shapes hold eight.
"""

from _f2_02 import CODE, p_orbital, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f2-02-orbitals", size=(w(1), 2.9), aspect="equal",
        alt="Four shapes on a common set of axes. On the left, an s orbital drawn as a single round cloud centred on"
            " the core, densest in the middle. To the right, three p orbitals, each a pair of lobes meeting at the"
            " core, one pair along the left-right axis, one along the up-down axis, and one along the front-back axis."
            " A note says each shape holds at most two electrons, so the four shapes together hold eight.")
def orbitals(c):
    # the s orbital: a round cloud, densest at the centre
    sx, sy = 1.2, 1.4
    c.circle((sx, sy), 0.55, color="ink", width=1.0, fill=tint("accent", 0.8))
    c.circle((sx, sy), 0.32, color=None, width=0.0, fill=tint("accent", 0.55))
    c.point((sx, sy), r=1.4)
    c.text((sx, sy - 0.75), "s orbital", pos="below", size="footnotesize", math=False)

    # the three p orbitals, sharing a core at (px, py)
    px, py = 4.3, 1.4
    p_orbital(c, px, py, 1, 0, lobe=0.42, color="ink", width=1.0, fill=tint("accent", 0.82))   # x, left-right
    p_orbital(c, px, py, 0, 1, lobe=0.42, color="ink", width=1.0, fill=tint("accent", 0.82))   # y, up-down
    p_orbital(c, px, py, 0.7, 0.7, lobe=0.34, color="ink", width=0.9)                           # z, front-back
    c.point((px, py), r=1.4)
    c.text((px, py - 0.95), "three p orbitals", pos="below", size="footnotesize", math=False)

    c.text((2.75, -0.1), "each shape holds at most two electrons: four shapes, eight electrons",
           pos="below", size="footnotesize", color="mutedtext", math=False)
