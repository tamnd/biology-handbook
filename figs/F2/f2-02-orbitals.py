"""F2, Chapter 2, fig:orbitals. The shapes that build the first shells: one round s orbital and three dumbbell p
orbitals, pointing along three directions at right angles. Each shape is a map of where the electron is likely to be,
and holds at most two electrons, so the four shapes hold eight.
"""

from _f2_02 import p_orbital, w
from bhb.figlib import figure, tint

# the axes of the picture: left to right, up and down, and the one to the reader, drawn slanted
AXES = [((1, 0), 1.0), ((0, 1), 1.0), ((-0.6, -0.5), 0.85)]
NAMES = ["p, left to right", "p, up and down", "p, front to back"]


@figure("f2-02-orbitals", size=(w(1), 1.9),
        alt="Four shapes in a row, each on its own set of the same three axes. On the left, an s orbital drawn as a"
            " single round cloud centred on the core, densest in the middle. To the right, three p orbitals, each a"
            " pair of lobes meeting at the core, one pair along the left-right axis, one along the up-down axis, and"
            " one along the front-back axis. A note says each shape holds at most two electrons, so the four shapes"
            " together hold eight.")
def orbitals(c):
    for i in range(4):
        x = 1.32 * i
        for (ux, uy), _ in AXES:
            c.arrow((x - 0.55 * ux, -0.55 * uy), (x + 0.55 * ux, 0.55 * uy), color="muted", width=0.5)
        if i == 0:
            c.circle((x, 0), 0.36, width=1.0, fill=tint("accent", 0.8))
            c.circle((x, 0), 0.2, color=None, fill=tint("accent", 0.55))
        else:
            (ux, uy), k = AXES[i - 1]
            p_orbital(c, x, 0, ux, uy, lobe=0.22 * k, width=1.0, fill=tint("accent", 0.75))
        c.point((x, 0), r=1.4)
        c.text((x, -0.65), "s, round" if i == 0 else NAMES[i - 1], pos="below")
    c.text((1.98, -0.95), "each shape holds at most two electrons: four shapes, eight electrons", pos="below",
           color="muted")
