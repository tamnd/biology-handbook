"""E4, Chapter 3, fig:e4-03-opening-plate (index.md). Three stromatolites in the shallow water of Hamelin Pool. Our own drawing
after the shapes and sizes that Suosaari and co-workers (2016) describe. One inch is 20 cm."""

import numpy as np

from _e4_03 import CODE, MAT, SAND, SAND_DARK, SAND_PALE, SEA, SEA_PALE, arch, club, curve, lead, pale, say, scale_bar, spots, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3
FLOOR, TOP = 0.52, 3.02
MOUNDS = [(0.98, 1.5, 0.5, 0.3), (4.3, 1.28, 0.56, 0.36), (2.62, 2.2, 0.62, 0.34)]       # x, height, half width, foot


def whole(c, x, y, high, wide, foot, seed):
    out, half, wall = club(x, y, high, wide, foot)
    c.path(out[out[:, 1] > y + 0.52 * high], color=MAT, width=5.0)
    c.polygon(out, fill=pale(0.4, "#8A7A4A"), color="ink", width=1.0)
    r = np.random.RandomState(seed)
    pts = []
    while len(pts) < 230:
        t, u = r.uniform(0.02, 1.1), r.uniform(-0.93, 0.93)
        if r.uniform() < 0.35 + 0.65 * abs(u + 0.3) / 1.3:
            q = (x + half(min(t, 1)) * u, y + wall * t)
            if t <= 1 or q[1] < y + wall + 0.2 * high * (1 - abs(u) ** 2.3) ** 0.55 - 0.04:
                pts.append(q)
    spots(c, pts, 0.007)
    for t in (0.2, 0.42, 0.63, 0.83):
        p = arch(x, y, high, half, wall, t, 0.05)
        c.path(p[10:26], color="ink", width=0.5)
        c.path(p[34:52], color="ink", width=0.5)


def cut(c, x, y, high, wide, foot):
    out, half, wall = club(x, y, high, wide, foot)
    c.path(out[out[:, 1] > y + 0.5 * high], color=MAT, width=6.0)
    c.polygon(out, fill=SAND_PALE, color=None)
    ts = np.linspace(0.05, 1.0, 17)
    for k in range(0, 16, 2):
        a, b = arch(x, y, high, half, wall, ts[k]), arch(x, y, high, half, wall, ts[k + 1])
        side = lambda t0, t1, d: [(x + d * half(t), y + wall * t) for t in np.linspace(t0, t1, 6)]  # noqa: E731
        c.polygon(list(a) + side(ts[k], ts[k + 1], 1) + list(b[::-1]) + side(ts[k + 1], ts[k], -1), fill=SAND, color=None)
    for t in ts:
        c.path(arch(x, y, high, half, wall, t), color="ink", width=0.5)
    c.path(list(out) + [out[0]], color="ink", width=1.1)


@figure("e4-03-opening-plate", size=(W, H), aspect="equal",
        alt="Three rounded, club-shaped mounds on rippled sand in shallow water. The middle one is the tallest and is cut open: many thin layers arch over one another, and a thin green"
            " line runs along the outside. Labels point to the living mat, the layers and the sand; a bar shows 20 centimetres.")
def plate(c):
    c.view(0, W, 0, H)
    x = np.linspace(0, W, 200)
    c.polygon([(0, 0.4), (W, 0.4)] + [(q, TOP + 0.014 * np.sin(9 * q)) for q in x[::-1]], fill=SEA_PALE, color=None)
    c.path([(q, TOP + 0.014 * np.sin(9 * q)) for q in x], color=SEA, width=1.6)
    for a, b, y in ((0.25, 0.85, 2.86), (1.25, 1.6, 2.9), (3.35, 4.0, 2.87), (4.5, 5.0, 2.8)):
        c.path([(a, y), (b, y)], color=SEA, width=0.8)
    back = 0.6 + 0.012 * np.sin(11 * x)
    c.polygon([(0, 0), (W, 0)] + list(zip(x[::-1], back[::-1])), fill=SAND, color=None)
    c.path(list(zip(x, back)), color=SAND_DARK, width=0.8)
    r = np.random.RandomState(4)
    for y in (0.5, 0.4, 0.29, 0.17, 0.07):
        for x0 in np.arange(-0.2, W, 0.62):
            a = x0 + r.uniform(0, 0.2)
            p = curve([(a, y), (a + 0.12, y + 0.022), (a + 0.27, y), (a + 0.42, y + 0.02)])
            p = np.array([q for q in p if 0 < q[0] < W and not (3.8 < q[0] and q[1] < 0.42) and not (q[0] < 0.75 and 0.08 < q[1] < 0.4) and q[1] < 0.42 and not (1.9 < q[0] < 3.3 and q[1] > 0.35)])
            if len(p) > 14:
                c.path(p, color=SAND_DARK, width=0.6)
    whole(c, *MOUNDS[0][:1], FLOOR, *MOUNDS[0][1:], seed=1)
    whole(c, *MOUNDS[1][:1], FLOOR, *MOUNDS[1][1:], seed=2)
    cut(c, *MOUNDS[2][:1], FLOOR - 0.06, *MOUNDS[2][1:])
    for x0, y0, a in ((MOUNDS[0][0], FLOOR, 0.52), (MOUNDS[1][0], FLOOR, 0.58), (MOUNDS[2][0], FLOOR - 0.06, 0.6)):
        u = np.linspace(-1, 1, 30)
        edge = np.stack([x0 + a * u, y0 + 0.05 + 0.03 * np.cos(3.1 * u) + 0.012 * np.sin(9 * u)], axis=1)
        c.polygon(list(edge) + [(x0 + a, y0 - 0.06), (x0 - a, y0 - 0.06)], fill=SAND, color=None)
        c.path(edge, color=SAND_DARK, width=0.8)
    say(c, 3.5, 2.6, "living mat", pos="right")
    lead(c, (3.48, 2.6), (3.05, 2.52))
    say(c, 3.22, 0.98, "layers", pos="right")
    lead(c, (3.2, 0.98), (2.75, 1.05))
    say(c, 0.1, 0.24, "sand", pos="right")
    scale_bar(c, 4.05, 0.13, 1.0, "20 cm", pos="above")
