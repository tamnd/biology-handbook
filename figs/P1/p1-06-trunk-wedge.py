"""P1, Chapter 6, fig:p1-06-trunk-wedge (section 5). A slice of a trunk with nine rings, and its bark."""

import math

import numpy as np

from _p1_06 import BAST, WOOD, lead, ring_points, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.25
X, Y = 0.42, 1.62
A = 24
RINGS = [0.36, 0.66, 1.00, 1.30, 1.62, 1.94, 2.20, 2.56, 2.88]
CAMB, INNER, OUTER = 2.93, 3.09, 3.42
HEART = tint("series1", 0.40)


def sector(r0, r1, k=60):
    return np.vstack([ring_points(X, Y, r0, -A, A, k), ring_points(X, Y, r1, A, -A, k)])


@figure("p1-06-trunk-wedge", size=(W, H), aspect="equal",
        alt="A wedge cut from a trunk like a slice of cake. From the middle outwards: dark heartwood with five rings, pale sapwood with four rings, a thin line for the cambium, a narrow pale inner bark, and a rough dark outer bark. In each "
            "ring a wide pale band is followed by a narrow dark line. Fine lines run outwards: the rays.")
def wedge(c):
    c.view(0, W, 0, H)
    # wood
    c.polygon(sector(0.0, RINGS[4]), fill=HEART, color=None)
    c.polygon(sector(RINGS[4], CAMB), fill=WOOD, color=None)
    rs = sh.rng("rays", 3)
    for k in range(21):
        a = math.radians(-A + 2 * A * (k + 0.5) / 21)
        r0 = rs.uniform(0.35, 1.7) if k % 3 else 0.25
        c.path([(X + r * math.cos(a), Y + r * math.sin(a)) for r in (r0, INNER - 0.03)], color=tint("ink", 0.55), width=0.45)
    for r in RINGS:
        c.polygon(sector(r - 0.045, r), fill=tint("ink", 0.30), color=None)
    # inner bark, cambium, outer bark
    c.polygon(sector(CAMB, INNER), fill=BAST, color="ink", width=0.7)
    c.path(ring_points(X, Y, CAMB - 0.01, -A, A), color="ink", width=2.0)
    t = np.linspace(-A, A, 90)
    r = OUTER + 0.055 * np.sin(np.radians(t) * 31) + 0.035 * np.sin(np.radians(t) * 57 + 1)
    rough = np.stack([X + r * np.cos(np.radians(t)), Y + r * np.sin(np.radians(t))], axis=1)
    c.polygon(np.vstack([ring_points(X, Y, INNER, -A, A, 60), rough[::-1]]), fill=tint("ink", 0.50), color="ink", width=0.9)
    for k in range(1, len(t) - 1):
        if r[k] < r[k - 1] and r[k] < r[k + 1]:
            p = np.radians(t[k])
            v = lambda q, d: (X + q * math.cos(p + d), Y + q * math.sin(p + d))
            c.polygon([v(r[k] + 0.03, -0.012), v(3.17, 0.0), v(r[k] + 0.03, 0.012)], fill="white", color=None)
            c.path([v(r[k] + 0.012, -0.012), v(3.17, 0.0), v(r[k] + 0.012, 0.012)], color="ink", width=0.7)
    c.polygon(np.vstack([[(X, Y)], ring_points(X, Y, INNER, -A, A, 60)]), color="ink", width=1.1)
    # labels: the bark at the right, the wood above
    xr = 4.20
    pt = lambda q, a: (X + q * math.cos(math.radians(a)), Y + q * math.sin(math.radians(a)))
    for words, y, q, a in (("outer bark", 2.45, 3.33, 12), ("inner bark", 1.95, 3.02, 5.5), ("cambium", 1.45, 2.925, -3), ("ray", 0.95, 2.72, -A + 2 * A * 5.5 / 21)):
        say(c, xr, y, words, pos="right")
        lead(c, (xr - 0.03, y), pt(q, a))
    say(c, 0.82, 2.62, "heartwood")
    lead(c, (0.92, 2.50), pt(1.16, 13))
    say(c, 1.92, 3.05, "sapwood")
    lead(c, (2.02, 2.93), pt(2.06, 15))
    say(c, 1.35, 0.42, "one ring")
    lead(c, (1.72, 0.44), pt(2.38, -20))
