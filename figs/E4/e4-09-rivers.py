"""E4, Chapter 9, fig:e4-09-rivers. Rivers before and after plants on their banks. Schematic, not to scale.

After the abstracts of Davies, Gibling and Rygel (2011) and McMahon and Davies (2018): sheets of sand laid down by wide,
shallow, braided streams, and later single bending channels between muddy plains that plants hold."""
import math
import random

from _e4_09 import GREEN, smooth, w

from bhb.figlib import figure, tint

PANELS = 2
W, H = w(1), 2.35
SAND, MUD, WATER = tint("series2", 0.62), tint("ink", 0.58), tint("water", 0.55)
X0, X1, Y0, Y1, Y2 = -1.26, 1.26, -0.92, -0.18, 0.92
SK = 0.0


def band(c, mid, half, fill, edge=None):
    up = [(x, y + h) for (x, y), h in zip(mid, half)]
    dn = [(x, y - h) for (x, y), h in zip(mid, half)]
    c.polygon(up + dn[::-1], fill=fill, color=edge, width=0.7 if edge else 0)


@figure("e4-09-rivers", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Two blocks of land, each with its surface on top and a cut face in front. In the first the surface is bare "
            "sand with many shallow streams that split and join around bars, and the cut face shows sheets of sand one on another "
            "with hardly any mud. In the second one channel bends across a plain with small plants, and the cut face shows "
            "thick mud with roots and two lens-shaped bodies of sand, one of them under the channel.")
def rivers(a, b):
    rng = random.Random(5)
    for k in (a, b):
        k.view(-1.30, 1.30, -0.98, 0.98)
    a.polygon([(X0, Y1), (X1, Y1), (X1, Y2), (X0, Y2)], fill=SAND, color="ink", width=0.8)
    a.polygon([(X0, 0.02), *smooth([(X0, 0.70), (-0.6, 0.76), (0.1, 0.68), (0.7, 0.76), (X1, 0.70)]),
               *smooth([(X1, 0.00), (0.6, -0.06), (0.0, 0.02), (-0.6, -0.06), (X0, 0.02)])], fill=WATER, color=None, width=0)
    for x, y, L, h in ((-0.92, 0.50, 0.24, 0.07), (-0.98, 0.20, 0.20, 0.06), (-0.44, 0.33, 0.27, 0.09), (-0.30, 0.61, 0.22, 0.05),
                       (-0.38, 0.06, 0.20, 0.045), (0.22, 0.48, 0.26, 0.08), (0.18, 0.18, 0.25, 0.08), (0.76, 0.60, 0.20, 0.05),
                       (0.78, 0.33, 0.25, 0.09), (0.74, 0.07, 0.24, 0.05)):
        up = [(x - L + 2 * L * i / 20, y + h * math.sin(math.pi * i / 20)) for i in range(21)]
        dn = [(x - L + 2 * L * i / 20, y - h * math.sin(math.pi * i / 20)) for i in range(21)]
        a.polygon(up + dn[::-1], fill=SAND, color="series2", width=0.6)
    a.polygon([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], fill=SAND, color="ink", width=0.8)
    for i in range(1, 6):
        y = Y0 + (Y1 - Y0) * i / 6
        a.path([(X0 + (X1 - X0) * j / 40, y + 0.012 * math.sin(j * 0.7 + i * 2)) for j in range(41)], color="series2", width=0.8)
    for _ in range(150):
        a.circle((rng.uniform(X0 + 0.04, X1 - 0.04), rng.uniform(Y0 + 0.04, Y1 - 0.04)), 0.008, color=None, width=0, fill="series2", n=8)
    band(a, [(0.30 + 0.05 * i, -0.548) for i in range(11)], [0.018 * math.sin(math.pi * i / 10) for i in range(11)], MUD)
    b.polygon([(X0, Y1), (X1, Y1), (X1, Y2), (X0, Y2)], fill=tint("wall", 0.55), color="ink", width=0.8)
    arc = [(0.42 + 0.21 * math.cos(math.radians(t)), 0.37 + 0.21 * math.sin(math.radians(t))) for t in range(-90, 91, 30)]
    low = [(-0.36 - 0.26 * math.cos(math.radians(t)), -0.10 + 0.26 * math.sin(math.radians(t))) for t in (0, 30, 60, 90)]
    high = [(-0.36 - 0.17 * math.sin(math.radians(t)), 0.75 - 0.17 * math.cos(math.radians(t))) for t in (0, 30, 60, 90)]
    mid = smooth([(-0.62, Y1), *low, (0.03, 0.16), *arc, (0.03, 0.58), *high, (-0.53, Y2 - 0.06), (-0.53, Y2)], 8)
    pts_l, pts_r = [], []
    for i, (x, y) in enumerate(mid):
        p, q = mid[max(0, i - 1)], mid[min(len(mid) - 1, i + 1)]
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = math.hypot(dx, dy)
        h = 0.085 - 0.03 * i / len(mid)
        if i in (0, len(mid) - 1):
            dx, dy, d = 0, 1, 1
        pts_l.append((x - dy / d * h, y + dx / d * h))
        pts_r.append((x + dy / d * h, y - dx / d * h))
    b.polygon(pts_l + pts_r[::-1], fill=WATER, color="water", width=0.7)
    b.polygon([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], fill=MUD, color="ink", width=0.8)
    for cx, top, L, h in ((-0.62, Y1, 0.30, 0.24), (0.50, -0.52, 0.42, 0.20)):
        lens = [(cx - L + 2 * L * i / 20, top - h * math.sin(math.pi * i / 20)) for i in range(21)]
        b.polygon([(cx - L, top), *lens, (cx + L, top)], fill=SAND, color="series2", width=0.7)
        for _ in range(26):
            u = rng.uniform(-0.8, 0.8)
            b.circle((cx + u * L, top - rng.uniform(0.02, 0.9 * h * math.cos(u * math.pi / 2))), 0.008, color=None, width=0, fill="series2", n=8)
    ch = [(-0.62 - 0.085 + 0.17 * i / 12, Y1 - 0.07 * math.sin(math.pi * i / 12)) for i in range(13)]
    b.polygon(ch, fill=WATER, color="water", width=0.7)
    b.segment((X0, Y1), (X1, Y1), color="ink", width=0.8)
    for x in (-1.12, -0.24, -0.02, 0.20, 0.44, 0.68, 0.90, 1.12):
        for dx in (-0.045, 0.0, 0.05):
            b.segment((x, Y1), (x + dx, Y1 - rng.uniform(0.12, 0.2)), color="white", width=0.9)
    n = 0
    while n < 62:
        x, y = rng.uniform(X0 + 0.06, X1 - 0.06), rng.uniform(Y1 + 0.03, Y2 - 0.14)
        if min(math.hypot(x - u, (y - v)) for u, v in mid) < 0.135 or min(math.hypot(x - u, y + 0.1 - v) for u, v in mid) < 0.10:
            continue
        n += 1
        for s in (-1, 0, 1):
            b.segment((x, y), (x + 0.028 * s, y + 0.085 - 0.012 * abs(s)), color=GREEN, width=0.9)
    a.caption = "sheets of sand"
    b.caption = "banks of mud and roots"
