"""A1, Chapter 10, fig:a1-10-skin-cut (section 2). A cut across one ring of a joint-legged animal, and a piece of its wall enlarged. The layers of cells
have the look of the whole volume; the skeleton, which is no layer of cells, is dark grey."""

import numpy as np

from _a1_10 import lead, oval, say, w
from _layers import OUTER, hollow, inner, middle, outer
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 2
W = w(1)
HARD, LOWER, SOFT = tint("ink", 0.35), tint("ink", 0.62), tint("ink", 0.80)


def body(x, y, a, b, n=80):
    """A closed outline with a high arch above and a flat belly below."""
    t = 2 * np.pi * np.arange(n) / n
    u, v = np.cos(t), np.sin(t)
    return np.stack([x + a * np.sign(u) * abs(u) ** 0.85, y + np.where(v > 0, b * abs(v) ** 0.9, -0.45 * b * abs(v) ** 0.7)], axis=1)


def leg(c, m, x):
    """A leg with three hard tubes, soft skin at the joints, a blue lining and a muscle."""
    p = np.array([(0.62, -0.30), (0.98, -0.42), (1.22, -0.70), (1.38, -0.98)]) * (m, 1) + (x, 0)
    for a, b, h in zip(p[:-1], p[1:], (0.115, 0.09, 0.055), strict=True):
        t = (b - a) / np.hypot(*(b - a))
        n = np.array([-t[1], t[0]])
        a, b = a + 0.035 * t, b - 0.035 * t
        c.polygon([a - 0.07 * t + n * h * 0.55, a + n * h, a - n * h, a - 0.07 * t - n * h * 0.55], fill=SOFT, color="ink", width=0.5)
        c.polygon([a + n * h, b + n * h * 0.85, b - n * h * 0.85, a - n * h], fill=HARD, color="ink", width=0.6)
        c.polygon([a + n * (h - 0.030), b + n * (h * 0.85 - 0.030), b - n * (h * 0.85 - 0.030), a - n * (h - 0.030)], fill=OUTER, color="ink", width=0.3)
        c.polygon([a + n * (h - 0.050), b + n * (h * 0.85 - 0.050), b - n * (h * 0.85 - 0.050), a - n * (h - 0.050)], fill="white", color=None)


@figure("a1-10-skin-cut", size=(W, 3.6), aspect="equal", panels=PANELS, cols=1,
        alt="Panel a: a cut across one ring of a joint-legged animal. A dark grey hard skin runs all the way round, with a thin blue layer of skin cells inside it. A wide white blood "
            "room fills the ring. In it lie a small heart tube at the top, brown blocks of muscle that hold on to the skin, a green gut in the middle and a small blue nerve cord at the "
            "bottom. A jointed leg hangs on each side. Panel b: a piece of the wall in large. From outside to inside: a thin outer film, a dark hard layer, a lighter inner layer with "
            "thin lines, and one row of blue living cells. In the middle the wall has no hard layer and lies in a soft fold.")
def skin(a, b):
    # ---------------------------------------------------------------- the whole ring
    a.view(0, W, -1.02, 0.86)
    x = 2.55
    for m in (1, -1):
        leg(a, m, x)
    skin0 = body(x, 0, 1.0, 0.72)
    a.polygon(skin0, fill=HARD, color="ink", width=0.7)
    outer(a, body(x, 0, 0.945, 0.665), width=0.4)
    hollow(a, body(x, 0, 0.895, 0.615))
    for m in (1, -1):
        middle(a, oval(x + m * 0.40, 0.42, 0.20, 0.10), seed=f"up{m}")
        middle(a, oval(x + m * 0.30, -0.225, 0.17, 0.055), seed=f"low{m}")
        middle(a, [(x + m * 0.70, 0.36), (x + m * 0.79, 0.25), (x + m * 0.72, -0.20), (x + m * 0.60, -0.22)], seed=f"side{m}")
    middle(a, oval(x, 0.485, 0.11, 0.075), seed="heart")
    hollow(a, oval(x, 0.485, 0.07, 0.04))
    inner(a, oval(x, 0.10, 0.25, 0.17), oval(x, 0.10, 0.16, 0.09))
    outer(a, oval(x, -0.215, 0.085, 0.05), width=0.5)
    left = [(0.62, "hard skin", (1.78, 0.52)), (0.30, "skin cells", (1.655, 0.12)), (0.02, "blood room", (2.10, 0.02)), (-0.34, "leg joint", (1.57, -0.42))]
    for y, words, p in left:
        say(a, 0.98, y, words, pos="left")
        lead(a, (1.00, y), p)
    right = [(0.77, "heart", [(2.80, 0.77), (2.62, 0.51)]), (0.44, "muscle", [(3.27, 0.22)]), (0.10, "gut", [(2.76, 0.10)])]
    for y, words, p in right:
        say(a, 4.02, y, words, pos="right")
        lead(a, (4.00, y), *p)
        a.circle(p[-1], 0.018, fill="ink", color=None)
    say(a, x, -0.74, "nerve cord")
    lead(a, (x, -0.65), (x, -0.215))
    a.circle((x, -0.215), 0.018, fill="ink", color=None)
    a.caption = "one ring, cut across"
    # ---------------------------------------------------------------- the wall
    b.view(0, W, 0, 1.50)
    x0, x1, xm = 0.10, 3.35, 1.72
    for m in (1, -1):
        e = x0 if m == 1 else x1
        f = xm - m * 0.36
        b.polygon([(e, 0.62), (f, 0.62), (f + m * 0.04, 0.80), (e, 0.80)], fill=LOWER, color="ink", width=0.5)
        for k in range(1, 4):
            b.segment((e, 0.62 + 0.045 * k), (f + m * 0.01 * k, 0.62 + 0.045 * k), color="ink", width=0.35)
        b.polygon([(e, 0.80), (f + m * 0.04, 0.80), (f + m * 0.05, 1.00), (f - m * 0.03, 1.10), (e, 1.10)], fill=HARD, color="ink", width=0.5)
    fold = [(xm - 0.40, 1.10), (xm - 0.30, 1.02), (xm - 0.29, 0.86), (xm - 0.20, 0.70), (xm, 0.62), (xm + 0.20, 0.70), (xm + 0.29, 0.86), (xm + 0.30, 1.02), (xm + 0.40, 1.10)]
    mid = sh.spline(fold, 8)
    low = [(xm + 0.36, 0.62), (xm + 0.22, 0.56), (xm, 0.48), (xm - 0.22, 0.56), (xm - 0.36, 0.62)]
    b.polygon(np.vstack([mid[8:-8], sh.spline(low, 8)]), fill=SOFT, color="ink", width=0.5)
    b.path([(x0, 1.115), *mid.tolist(), (x1, 1.115)], color="ink", width=2.2)
    top = np.vstack([[(x0, 0.61), (xm - 0.36, 0.61)], sh.spline(low[::-1], 8)[1:-1] - (0, 0.012), [(xm + 0.36, 0.61), (x1, 0.61)]])
    bottom = top - (0, 0.20)
    b.polygon(np.vstack([top, bottom[::-1]]), fill=OUTER, color="ink", width=0.6)
    xs = np.arange(x0, x1 + 0.01, (x1 - x0) / 13)
    yt = np.interp(xs, top[:, 0], top[:, 1])
    for u, v in zip(xs[1:-1], yt[1:-1], strict=True):
        b.segment((u, v), (u, v - 0.20), color="ink", width=0.5)
    for u in (xs[:-1] + xs[1:]) / 2:
        b.circle((u, np.interp(u, top[:, 0], top[:, 1]) - 0.10), 0.033, fill="series1", color=None)
    for y, words, p in ((1.32, "thin outer film", (3.10, 1.12)), (1.02, "hard layer", (3.20, 0.95)), (0.74, "inner layer", (3.20, 0.71)), (0.46, "living cells", (3.28, 0.50))):
        say(b, 3.70, y, words, pos="right")
        lead(b, (3.68, y), p)
    say(b, xm, 1.36, "soft skin of a joint")
    lead(b, (xm, 1.27), (xm, 0.60))
    say(b, xm, 0.13, "blood room")
    b.caption = "the wall, in large"


