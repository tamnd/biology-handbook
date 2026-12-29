"""B1, Chapter 4, fig:b1-04-mat (section 5). The upper centimetre of a microbial mat, and oxygen and sulfide by day at the same depths."""

import numpy as np

from _b1_04 import CODE, GREEN, PALE, curve, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
TOP = 2.62
S = 0.225          # inches for one millimetre
D = 10


@figure("b1-04-mat", size=(W, H), aspect="equal",
        alt="Left: a block cut from a microbial mat, with a ruler from 0 to 10 millimetres. The top 2 millimetres are green with threads, the next 4 are a "
            "paler layer, and below is a dark layer that goes on to 60 millimetres. Right: a graph at the same depths. Oxygen is high in the top layer and "
            "falls to zero at 2 millimetres. Sulfide starts at about 2 millimetres, rises slowly to 6 and is high below.")
def mat(c):
    c.view(0, W, 0, H)
    rng = np.random.default_rng(5)
    x0, x1 = 0.42, 2.30
    lay = [(0, 2, GREEN), (2, 6, PALE), (6, D, tint("ink", 0.35))]
    for a, b, f in lay:
        c.polygon([(x0, TOP - S * a), (x1, TOP - S * a), (x1, TOP - S * b), (x0, TOP - S * b)], fill=f, color=None)
    for _ in range(34):
        y = TOP - S * rng.uniform(0.15, 1.85)
        x = rng.uniform(x0 + 0.02, x1 - 0.5)
        k = rng.uniform(0.3, 0.48)
        pts = np.clip(np.array([(x, y), (x + k / 3, y + rng.normal(0, 0.035)), (x + 2 * k / 3, y + rng.normal(0, 0.035)), (x + k, y)]), (x0, TOP - 2 * S + 0.02), (x1, TOP - 0.02))
        c.path(curve(pts, 30), color=tint("plastid", 0.0), width=0.9)
    for _ in range(46):
        x, y = rng.uniform(x0 + 0.05, x1 - 0.12), TOP - S * rng.uniform(2.25, 5.8)
        c.path([(x, y), (x + 0.055, y + rng.uniform(-0.02, 0.02))], color="ink", width=1.0)
    for _ in range(46):
        x, y = rng.uniform(x0 + 0.05, x1 - 0.08), TOP - S * rng.uniform(6.25, D - 0.3)
        c.circle((x, y), 0.016, fill="white", color=None)
    for a, _, _ in lay:
        c.path([(x0, TOP - S * a), (x1, TOP - S * a)], color="ink", width=0.8)
    for x in (x0, x1):
        c.path([(x, TOP), (x, TOP - S * D)], color="ink", width=0.8)
    z = np.linspace(x0, x1, 9)
    c.path([(u, TOP - S * D - (0.05 if k % 2 else -0.02)) for k, u in enumerate(z)], color="ink", width=0.8)
    say(c, (x0 + x1) / 2, TOP - S * D - 0.06, r"down to 60\,mm", pos="below", gap=0.5)
    for d in range(0, D + 1, 2):
        c.path([(x0 - 0.07, TOP - S * d), (x0, TOP - S * d)], color="ink", width=0.8)
        say(c, x0 - 0.09, TOP - S * d, str(d), pos="left", gap=0.5)
    say(c, 0.02, H - 0.24, "depth in mm", pos="right", gap=0.0)
    # the graph
    g0, g1 = 2.62, 4.98
    for d in (2, 6):
        c.path([(x1, TOP - S * d), (g1, TOP - S * d)], color="light", width=0.8, dash="dashed")
    c.path([(g0, TOP - S * D), (g0, TOP), (g1 + 0.05, TOP)], color="ink", width=0.8)
    X = (g1 - g0) / 0.6
    for v in (0, 0.2, 0.4, 0.6):
        c.path([(g0 + X * v, TOP), (g0 + X * v, TOP + 0.05)], color="ink", width=0.8)
        say(c, g0 + X * v, TOP + 0.05, "0" if v == 0 else f"{v:.1f}", pos="above", gap=0.5)
    say(c, (g0 + g1) / 2, H - 0.10, r"oxygen in mol/m$^3$")
    ox = [(0.24, 0), (0.42, 0.3), (0.505, 0.65), (0.505, 0.95), (0.40, 1.3), (0.14, 1.75), (0.0, 2.0)]
    c.path(curve([(g0 + X * v, TOP - S * d) for v, d in ox], 80), color="series1", width=1.8)
    su = [(0.0, 2.0), (0.03, 3.2), (0.07, 4.6), (0.13, 6.0), (0.30, 7.0), (0.41, 8.3), (0.44, 10.0)]
    c.path(curve([(g0 + X * v, TOP - S * d) for v, d in su], 80), color="series2", width=1.8, dash="dashed")
    say(c, g0 + X * 0.42, TOP - S * 1.62, "oxygen", pos="right", color="series1", gap=0.5)
    say(c, g0 + X * 0.33, TOP - S * 6.6, "sulfide", pos="right", color="series2", gap=0.5)
    say(c, g0 + 0.04, TOP - S * D - 0.06, "sulfide: no scale", pos="below right", color="mutedtext", gap=0.5)
