"""F3, Chapter 4, fig:glucose-chair. The chair of glucose. Every large group, the three hydroxyl groups and the
group holding the sixth carbon, sits equatorial, out in open space, so none crowds another."""

import numpy as np

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure

RING = np.array([
    (-1.5,  0.15),   # C1
    (-0.5,  0.55),   # C2
    (0.5,  0.15),    # ring oxygen
    (1.5, -0.25),    # C4
    (0.5, -0.65),    # C5
    (-0.5, -0.25),   # C6
])
CENTRE = RING.mean(axis=0)
AX_UP = {1, 3, 5}


def outward(i):
    v = RING[i] - CENTRE
    return v / np.linalg.norm(v)


@figure("f3-04-glucose-chair", size=(w(0.95), 2.6),
        alt="The chair of glucose. A six-membered ring in the chair shape, with the ring oxygen marked O. Four large"
            " groups are drawn on bonds that point outward around the rim: three hydroxyl groups marked OH and one"
            " group marked CH2OH, each equatorial. A small hydrogen atom sits on an axial bond, pointing straight"
            " down. A note reads every large group is equatorial, so none crowds another.")
def glucose_chair(c):
    c.polygon([(x, y) for x, y in RING], color="ink", width=1.4)

    # the ring oxygen
    c.point(RING[2], color="white", r=5.5)
    c.label(RING[2], r"\mathrm{O}", pos="center", color="membrane")

    groups = {0: r"\mathrm{OH}", 1: r"\mathrm{CH_2OH}", 3: r"\mathrm{OH}", 5: r"\mathrm{OH}"}
    for i, lab in groups.items():
        x, y = RING[i]
        d = outward(i)
        tip = (x + 0.78 * d[0], y + 0.78 * d[1])
        c.segment((x, y), tip, color="muted", width=1.1)
        pos = "left" if d[0] < -0.3 else "right" if d[0] > 0.3 else ("above" if d[1] > 0 else "below")
        c.label(tip, lab, pos=pos, size="footnotesize", color="membrane")

    # one axial hydrogen, pointing straight down, well clear of the groups
    x, y = RING[4]
    c.segment((x, y), (x, y - 0.6), color="accent", width=1.1)
    c.label((x, y - 0.6), r"\mathrm{H}", pos="below", size="footnotesize")
    c.label((x, y - 0.3), r"\text{axial}", pos="right", size="footnotesize", color="accent", math=False)

    c.text((0.0, -2.25), "every large group is equatorial", pos="center", size="footnotesize", color="mutedtext")
