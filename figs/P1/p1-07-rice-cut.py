"""P1, Chapter 7, fig:p1-07-rice-cut (section 1). A cut through the leaf of rice, with each kind of cell in one colour.

The arrangement follows the leaf sections of rice in Figure 2 of Cho et al. 2018 [@cho2018], looked at for this drawing."""

import math

import numpy as np

from _p1_07 import GREEN, PHLOEM, SKIN, SOFT, WALL, XYLEM, FAINT, lead, line, lobed, oval, plastids, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.56
HARD = tint("wall", 0.15)
R = 5.25
XS = (0.95, 2.62, 4.30)        # the veins
SIZE = (0.80, 1.30, 0.80)
Y0 = 1.42


def up(x):
    return Y0 + 0.53 + 0.15 * math.cos(2 * math.pi * (x - XS[1]) / 1.68)


def low(x):
    return Y0 - 0.52 - 0.07 * math.cos(2 * math.pi * (x - XS[1]) / 1.68)


def rice_vein(c, x, y, s):
    r = 0.30 * s
    n = 10 if s > 1.2 else 8
    for k in range(n):
        a = 2 * math.pi * (k + 0.5) / n
        c.polygon(oval(x + r * math.cos(a), y + r * math.sin(a), 2.55 * r / n + 0.012, 0.25 * r, angle=a + math.pi / 2), fill="white", color=WALL, width=0.8)
    c.circle((x, y), 0.80 * r, fill=FAINT, color=None)
    if s > 1.2:
        for dx, dy, q in ((-0.42, 0.06, 0.25), (0.42, 0.06, 0.25), (0.0, 0.40, 0.17)):
            c.circle((x + dx * r, y + dy * r), q * r, fill=XYLEM, color="ink", width=1.4)
        for dx, dy, q in ((-0.20, -0.30, 0.13), (0.08, -0.26, 0.12), (0.30, -0.38, 0.11), (-0.06, -0.52, 0.13), (0.20, -0.60, 0.11), (-0.30, -0.54, 0.10)):
            c.circle((x + dx * r, y + dy * r), q * r, fill=PHLOEM, color="ink", width=0.4)
    else:
        for dx, dy, q in ((-0.26, 0.26, 0.24), (0.26, 0.26, 0.24)):
            c.circle((x + dx * r, y + dy * r), q * r, fill=XYLEM, color="ink", width=1.3)
        for dx, dy, q in ((-0.28, -0.32, 0.18), (0.08, -0.26, 0.17), (0.34, -0.38, 0.14), (-0.06, -0.60, 0.15)):
            c.circle((x + dx * r, y + dy * r), q * r, fill=PHLOEM, color="ink", width=0.4)


@figure("p1-07-rice-cut", size=(W, H), aspect="equal",
        alt="A cut through a rice leaf, drawn large. The upper side is wavy, with three ridges and two valleys. In each ridge lies a "
            "vein with a ring of large clear cells. In each valley sits a fan of five large clear cells. Many small green cells with "
            "lobes lie in rows between the veins. Both skins have pores.")
def cut(c):
    c.view(0, W, 0.24, 0.24 + H)
    t = 0.10
    # Fans of swollen cells in the two valleys.
    fans = [(XS[0] + XS[1]) / 2, (XS[1] + XS[2]) / 2]
    # Green cells in rows.
    rng = np.random.default_rng(7)
    y, j = Y0 - 0.60, 0
    while y < Y0 + 0.70:
        x = 0.09 + (0.062 if j % 2 else 0)
        while x < R - 0.05:
            clear = low(x) + t + 0.055 < y < up(x) - t - 0.055
            clear = clear and all(math.hypot(x - vx, y - Y0) > 0.30 * s * 1.27 + 0.055 for vx, s in zip(XS, SIZE))
            clear = clear and not any(abs(x - vx) < 0.17 and (y > up(vx) - t - 0.19 or y < low(vx) + t + 0.19) for vx in XS)
            clear = clear and all(math.hypot((x - f) / 0.36, (y - up(f)) / 0.44) > 1 for f in fans)
            hole = any(math.hypot(x - q, y - e) < 0.10 for q, e in HOLES)
            if clear and not hole and rng.random() > 0.07:
                p = lobed(x + rng.normal(0, 0.006), y + rng.normal(0, 0.006), 0.060, 0.051, lobes=6, depth=0.16, turn=rng.random() * 6)
                c.polygon(p, fill=GREEN, color=WALL, width=0.5)
            x += 0.124
        y += 0.103
        j += 1
    for f in fans:
        for dx, dy, a, b, g in ((-0.255, 0.00, 0.070, 0.105, 0.5), (0.255, 0.00, 0.070, 0.105, -0.5), (-0.135, -0.055, 0.080, 0.165, 0.22), (0.135, -0.055, 0.080, 0.165, -0.22), (0, -0.09, 0.082, 0.215, 0)):
            c.polygon(oval(f + dx, up(f) - 0.10 + dy + 0.02, a, b, angle=g), fill="white", color=WALL, width=1.0)
    # The two skins.
    for edge, sign, pores in ((up, -1, PU), (low, 1, PL)):
        x = 0.04
        while x < R:
            d = 0.105
            e = x + d
            m = (x + e) / 2
            if sign == -1 and any(abs(m - f) < 0.33 for f in fans):
                x = e
                continue
            y = edge(m)
            g = math.atan2(edge(e) - edge(x), d)
            if any(x <= q < e for q in pores):
                for k in (-1, 1):
                    c.polygon(oval(m + k * 0.030 * math.cos(g), y + sign * 0.045 + k * 0.030 * math.sin(g), 0.021, 0.040, angle=g), fill="ink", color=None)
            else:
                c.polygon(oval(m, y + sign * 0.045, 0.050, 0.044, angle=g), fill=SKIN, color=WALL, width=0.8)
            x = e
    # Fibres above and below each vein, then the veins.
    for vx, s in zip(XS, SIZE):
        r = 0.30 * s * 1.25
        for lo_, hi_ in ((max(Y0 + r + 0.02, up(vx) - t - 0.14), up(vx) - t), (low(vx) + t, min(Y0 - r - 0.02, low(vx) + t + 0.14))):
            y = lo_ + 0.035
            while y < hi_ - 0.02:
                for k in (-1, 0, 1):
                    c.circle((vx + k * 0.072 + (0.036 if int((y - lo_) / 0.066) % 2 else 0) - 0.018, y), 0.032, fill=HARD, color="ink", width=0.7)
                y += 0.066
        rice_vein(c, vx, Y0, s)
    # Words.
    for x, y, words, p in ((1.02, 2.66, "fan of clear cells", (fans[0], up(fans[0]) - 0.02)), (2.62, 2.66, "fibres", (2.62, up(2.62) - 0.14)), (4.16, 2.66, "pore", (PU[3], up(PU[3]) + 0.01)),
                           (0.56, 0.38, "green cells", (0.30, 1.05)), (1.86, 0.38, "lower skin", (1.80, low(1.80) - 0.01)), (3.06, 0.38, "sugar cells", (2.66, Y0 - 0.20)), (4.44, 0.38, "water vessel", (4.24, Y0 + 0.04))):
        say(c, x, y, words)
        lead(c, (x if words != "fan of clear cells" else x + 0.3, y + (0.10 if y < 1 else -0.10)), p)


PU = (0.40, 1.34, 2.20, 3.06, 4.70)
PL = (0.52, 1.36, 2.20, 3.02, 3.90, 4.78)
HOLES = [(q, up(q) - 0.17) for q in PU] + [(q, low(q) + 0.17) for q in PL]
