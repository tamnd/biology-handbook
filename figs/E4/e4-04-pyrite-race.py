"""E4, Chapter 4, fig:e4-04-pyrite-race (01-river-grains-without-oxygen.md). A grain of pyrite on its way, in two kinds of air."""

import numpy as np

from _e4_04 import CODE, ROCK, RUST, SAND, SEA, SEA_PALE, cube, curve, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3
STOPS = (0.62, 1.98, 3.2, 4.52)


def row(c, y, oxygen):
    """The land from the hill to the delta, its foot at the height y."""
    c.polygon([(0.04, y), (W - 0.04, y), (W - 0.04, y + 1.42), (0.04, y + 1.42)], fill=tint("water", 0.9) if oxygen else tint("rna", 0.88), color=None)
    c.polygon([(3.9, y), (W - 0.04, y), (W - 0.04, y + 0.3), (3.9, y + 0.3)], fill=SEA, color=None)
    land = curve([(0.04, y + 1.0), (0.3, y + 0.94), (0.75, y + 0.72), (1.25, y + 0.5), (1.9, y + 0.42), (2.7, y + 0.38), (3.5, y + 0.33), (3.95, y + 0.28), (4.4, y + 0.14), (W - 0.04, y + 0.06)], n=10)
    c.polygon(np.concatenate([land, [(W - 0.04, y), (0.04, y)]]), fill=ROCK, color="ink", width=0.8)
    part = np.array([p for p in land if 0.9 < p[0] < 4.0])
    c.path(part + (0, 0.03), color="water", width=3.0)
    bed = np.array([p for p in land if p[0] >= 3.95])
    c.polygon(np.concatenate([bed, (bed + (0, 0.07))[::-1]]), fill=SAND, color="ink", width=0.5)
    for k, (x, r, soft, rim) in enumerate(((STOPS[0], 0.19, 0.0, 0.0), (STOPS[1], 0.165, 0.55, 0.3 if oxygen else 0.0), (STOPS[2], 0.135 if not oxygen else 0.11, 0.85, 0.62 if oxygen else 0.0), (STOPS[3], 0.125, 1.0, 0.0))):
        ground = float(np.interp(x, land[:, 0], land[:, 1]))
        z = ground + r + (0.02 if k == 0 else 0.03 if k < 3 else 0.0)
        if k == 3 and oxygen:
            z = ground + 0.05
            c.polygon(curve([(x - 0.3, z + 0.02), (x - 0.12, z + 0.025), (x + 0.1, z), (x + 0.3, z - 0.035), (x + 0.12, z - 0.04), (x - 0.14, z - 0.02)], n=8, closed=True), fill=RUST, color=None)
        else:
            cube(c, x, z, r, turn=18 + 25 * k, soft=soft, rim=rim)
        if k < 3:
            x2 = STOPS[k + 1]
            z2 = float(np.interp(x2, land[:, 0], land[:, 1])) + 0.2
            t = np.linspace(0, 1, 24)
            a, b = np.array([x + 0.22, z + 0.1]), np.array([x2 - (0.2 if k < 2 or not oxygen else 0.3), z2 + 0.12])
            c.path([a + (b - a) * u + (0, 0.13 * 4 * u * (1 - u)) for u in t], color="ink", width=1.0, arrow="->")
    c.polygon([(0.04, y), (W - 0.04, y), (W - 0.04, y + 1.42), (0.04, y + 1.42)], fill=None, color="ink", width=0.8)


@figure("e4-04-pyrite-race", size=(W, H), aspect="equal",
        alt="Two rows with the same river from a hill on the left to a delta on the right. In the upper row, without oxygen, a pyrite grain with corners becomes smaller and rounder and lies in"
            " the sand of the delta. In the lower row, with oxygen, the grain gets a brown rim of rust on the way, and in the delta only a brown stain is left.")
def race(c):
    c.view(0, W, 0, H)
    row(c, 1.8, False)
    row(c, 0.28, True)
    say(c, 3.2, 3.02, "\\textbf{air without oxygen}")
    say(c, 3.2, 1.5, "\\textbf{air with oxygen}")
    say(c, 4.5, 2.62, "a round grain arrives")
    say(c, 4.5, 1.02, "a stain arrives")
    for x, t in ((0.42, "hill"), (2.6, "river"), (4.6, "delta")):
        say(c, x, 0.13, t)
