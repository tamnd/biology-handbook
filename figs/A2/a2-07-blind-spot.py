"""A2, Chapter 7, fig:a2-07-blind-spot (02-an-eye-as-a-camera-and-not.md). (a) The test of Mariotte with the marks exactly 9.0 cm apart in print. (b) Rods and cones for each square millimetre along the horizontal line through the centre of sight. The points are mean values of eight retinas of Curcio and co-workers 1990, read near the horizontal line (within about 25 degrees of it) and joined by smooth curves; no data set is stored."""

import numpy as np

from _a2_07 import PALE, lead, say, w
from bhb.figlib import figure

W, H = w(1), 3.45
CONES_T = [(0, 196890), (.25, 157049), (.5, 123160), (.75, 97091), (1, 80004), (2, 44595), (3, 30208), (4, 23092), (5, 17500), (10, 11500), (15, 8803), (20, 6735), (25, 5767), (30, 5090), (40, 4356), (50, 3854), (60, 3500)]
RODS_T = [(0, 0), (.25, 13), (.5, 33), (.75, 963), (1, 3864), (2, 28398), (3, 44689), (4, 61894), (5, 72400), (10, 110545), (15, 137334), (20, 141286), (25, 137026), (30, 135518), (40, 120469), (50, 111855), (60, 90700)]
CONES_N = [(0, 196890), (.25, 150513), (.5, 115876), (.75, 91175), (1, 74233), (2, 43014), (3, 30397), (4, 23931), (5, 19000), (10, 12274), (20, 6900), (25, 7232), (30, 6150), (40, 6068), (50, 5490), (60, 4900)]
RODS_N = [(0, 0), (.25, 8), (.5, 34), (.75, 621), (1, 969), (2, 27210), (3, 43537), (4, 57283), (5, 73600), (10, 113940), (20, 125414), (25, 126731), (30, 144842), (40, 138896), (50, 123090), (60, 108800)]
X0, X1, Y0, Y1 = 0.66, 5.10, 0.52, 2.38


def smooth(data, t):
    """A curve through the points that never overshoots them (cubic pieces with limited slopes)."""
    x, y = np.array(data, float).T
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    for k in range(1, len(x) - 1):
        if d[k - 1] * d[k] > 0:
            a, b = 2 * h[k] + h[k - 1], h[k] + 2 * h[k - 1]
            m[k] = (a + b) / (a / d[k - 1] + b / d[k])
    m[0], m[-1] = d[0], d[-1]
    k = np.clip(np.searchsorted(x, t) - 1, 0, len(h) - 1)
    s = (t - x[k]) / h[k]
    return y[k] * (1 + 2 * s) * (1 - s) ** 2 + h[k] * m[k] * s * (1 - s) ** 2 + y[k + 1] * s ** 2 * (3 - 2 * s) + h[k] * m[k + 1] * s ** 2 * (s - 1)


def at(deg, n):
    return X0 + (deg + 60) / 120 * (X1 - X0), Y0 + n / 200000 * (Y1 - Y0)


def curve(c, left, right, **kw):
    t = np.concatenate([np.linspace(60, 6, 60), np.linspace(5.8, 0, 90)])
    lt = np.stack(at(-t, smooth(left, t)), axis=1)
    u = np.concatenate([np.linspace(0, 5.8, 90), np.linspace(6, 13, 12)])
    ru = np.stack(at(u, smooth(right, u)), axis=1)
    v = np.linspace(18, 60, 50)
    c.path([*lt, *ru[1:]], **kw)
    c.path(np.stack(at(v, smooth(right, v)), axis=1), **kw)


@figure("a2-07-blind-spot", size=(W, H), aspect="equal",
        alt="Two parts. (a) A cross at the left and a black dot at the right, 9 centimetres apart. (b) A graph of light cells per square millimetre against the "
            "angle from the centre of sight, from 60 degrees on the side of the temple to 60 degrees on the side of the nose. The cones have a tall thin peak of "
            "197,000 at the centre and stay near 5,000 outside. The rods are zero at the centre, rise to about 140,000 near 20 degrees on both sides and then fall "
            "slowly. A grey band without any cells stands near 15 degrees on the side of the nose.")
def blind_spot(c):
    c.view(0, W, 0, H)
    say(c, 0.02, 3.30, "(a)", pos="right")
    x, y, d = (W - 3.543) / 2, 3.05, 0.085
    c.segment((x - d, y), (x + d, y), color="ink", width=1.8)
    c.segment((x, y - d), (x, y + d), color="ink", width=1.8)
    c.circle((x + 3.543, y), 0.105, fill="ink", color="ink")
    say(c, 0.02, 2.62, "(b)  thousand cells for each square millimetre", pos="right")
    a, b = at(13, 0)[0], at(18, 0)[0]
    c.polygon([(a, Y0), (b, Y0), (b, Y1), (a, Y1)], fill=PALE, color="none", width=0)
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.9)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=0.9)
    for k in range(0, 201, 50):
        q = at(-60, k * 1000)
        c.segment((X0 - 0.05, q[1]), q, color="ink", width=0.8)
        say(c, X0 - 0.07, q[1], str(k), pos="left")
    for g in range(-60, 61, 20):
        q = at(g, 0)
        c.segment(q, (q[0], Y0 - 0.05), color="ink", width=0.8)
        say(c, q[0], Y0 - 0.15, str(abs(g)))
    curve(c, RODS_T, RODS_N, color="ink", width=1.6)
    curve(c, CONES_T, CONES_N, color="accent", width=1.6)
    say(c, *at(-41, 146000), "rods")
    say(c, *at(-3, 178000), "cones", pos="left", color="accent")
    say(c, *at(23, 178000), "no cells", pos="right")
    lead(c, at(22, 178000), at(16.5, 170000))
    say(c, X0, 0.10, "towards the temple", pos="right")
    say(c, X1, 0.10, "towards the nose", pos="left")
    say(c, (X0 + X1) / 2, 0.10, "degrees")
