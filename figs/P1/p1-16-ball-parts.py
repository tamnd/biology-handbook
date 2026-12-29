"""P1, Chapter 16, fig:p1-16-ball-parts (section 1). The two balls from above, a flower of the cactus and a cup of the spurge, both cut in half."""

import numpy as np

from _p1_16 import BODY, FLESH, LEAF, PETAL, PETALD, SOFT, curve, from_above, head, lead, leaf, oval, say, w
from bhb.figlib import figure

W, H = w(1), 3.58


def half_flower(c, x, y):
    """A flower of the star cactus, cut in half, on its woolly cushion. Its foot is at (x, y)."""
    c.polygon(oval(x, y - 0.30, 0.90, 0.28)[:25], fill=BODY, color="ink", width=1.0)
    foot = (x, y + 0.60)
    for k, (n, long, fill) in enumerate(((8, 0.82, PETALD), (6, 0.74, PETAL))):              # the petals behind the cut
        for a in sorted(np.linspace(-74 + 10 * k, 74 - 10 * k, n), key=abs, reverse=True):
            leaf(c, foot, 90 - a, long, 0.21, fill=fill, width=0.7, rib=False)
    wall = [(0.05, 0.02), (0.17, 0.10), (0.20, 0.26), (0.15, 0.42), (0.17, 0.58), (0.30, 0.74), (0.22, 0.75), (0.09, 0.62), (0.06, 0.47)]
    out = curve([(p[0], p[1]) for p in wall[:6]], 40)
    skin = np.vstack([out, [(0.23, 0.77), (0.10, 0.64), (0.0, 0.60)]])
    c.polygon(np.array([x, y + 0.02]) + np.vstack([skin, (skin * [-1, 1])[::-1]]), fill=LEAF, color="ink", width=0.9)
    c.polygon(oval(x, y + 0.27, 0.115, 0.135), fill=FLESH, color="ink", width=0.8)            # the room of the seeds
    for m in (1, -1):
        for v in (0.18, 0.25, 0.32):
            c.path([(x + m * 0.108, y + v + 0.01), (x + m * 0.065, y + v)], color="ink", width=0.5)
            c.circle((x + m * 0.052, y + v), 0.025, fill="white", color="ink", width=0.7)
    for k in range(5):                                                                     # stamens on both sides
        for m in (1, -1):
            top = (x + m * (0.09 + 0.055 * k), y + 0.99 - 0.030 * k)
            c.spline([(x + m * (0.04 + 0.026 * k), y + 0.63 + 0.014 * k), (x + m * (0.07 + 0.045 * k), y + 0.84), top], color="ink", width=0.8)
            c.polygon(oval(*top, 0.026, 0.038), fill="white", color="ink", width=0.6)
    c.path([(x, y + 0.40), (x, y + 1.05)], color="ink", width=2.6)                          # the pistil
    c.path([(x, y + 0.40), (x, y + 1.05)], color=SOFT, width=1.5)
    for a in (-60, -30, 0, 30, 60):
        d = np.array([np.sin(np.radians(a)), np.cos(np.radians(a))])
        c.path([(x, y + 1.05), np.array([x, y + 1.05]) + 0.10 * d], color="ink", width=1.6)
    rs = np.random.RandomState(4)                                                          # the wool
    hair = [[(x + 0.24 * u, y - 0.07 + 0.02 * u * u), (x + 0.24 * u + 0.05 * u + d, y + 0.09 - 0.06 * u * u)] for u, d in zip(np.linspace(-1, 1, 34), rs.uniform(-0.02, 0.02, 34), strict=True)]
    c.polygon(oval(x, y, 0.29, 0.075), fill="white", color=None)
    for h in hair:
        c.path(h, color="ink", width=0.6)


def half_cup(c, x, y):
    """One cup of a male baseball plant, cut in half, with five flowers of one stamen each."""
    c.polygon([(x - 0.07, y - 0.10), (x + 0.07, y - 0.10), (x + 0.07, y + 0.10), (x - 0.07, y + 0.10)], fill=SOFT, color="ink", width=0.9)
    o = curve([(0.0, 0.0), (0.26, 0.05), (0.42, 0.28), (0.44, 0.58), (0.50, 0.80)], 40)
    i = curve([(0.40, 0.80), (0.35, 0.58), (0.33, 0.32), (0.20, 0.15), (0.0, 0.11)], 40)
    half = np.vstack([o, i])
    c.polygon(np.array([x, y]) + np.vstack([i[::-1] * [1, 1], (i * [-1, 1])]), fill=FLESH, color=None)
    c.polygon(np.array([x, y]) + np.vstack([half, (half * [-1, 1])[::-1]]), fill=LEAF, color="ink", width=1.0)
    for m in (1, -1):
        c.polygon(oval(x + m * 0.49, y + 0.83, 0.11, 0.05, m * 12), fill=SOFT, color="ink", width=0.8)
    for u, h in ((-0.22, 0.86), (-0.11, 1.02), (0.0, 0.92), (0.11, 1.06), (0.22, 0.84)):
        a, b = np.array([x + 0.72 * u, y + 0.13 + 0.25 * abs(u)]), np.array([x + u * 1.15, y + h])
        mid = a + 0.52 * (b - a)
        c.path([a, mid], color="ink", width=2.0)
        c.path([mid, b], color="ink", width=1.0)
        c.path([mid + [-0.035, 0], mid + [0.035, 0]], color="ink", width=1.2)
        for m in (1, -1):
            c.polygon(oval(b[0] + m * 0.032, b[1] + 0.03, 0.032, 0.048), fill=PETAL, color="ink", width=0.7)


@figure("p1-16-ball-parts", size=(W, H), aspect="equal",
        alt="Two columns. Left, star cactus: panel a shows the ball from above with eight broad ribs and a row of woolly dots along the middle of each rib. Panel b shows one "
            "flower cut in half on a woolly cushion, with many petals, many stamens and the seeds in a room below the petals. Right, baseball plant: panel c shows the ball "
            "from above with eight ribs, pale bands and small bumps along each edge. Panel d shows one cup cut in half, with five male flowers inside, each of them one "
            "stamen on a stalk.")
def parts(c):
    c.view(0, W, 0, H)
    m = W / 2
    c.path([(m, 0.05), (m, H - 0.05)], color="muted", width=0.7)
    for x0, name in ((0.0, "star cactus"), (m, "baseball plant")):
        head(c, x0 + m / 2, H - 0.12, name)
    for x0, kind, a, b in ((0.0, "cactus", "(a)", "(b)"), (m, "spurge", "(c)", "(d)")):
        from_above(c, x0 + 0.95, 2.62, 0.68, kind)
        say(c, x0 + 0.06, 3.22, a, pos="right")
        say(c, x0 + 0.06, 1.62, b, pos="right")
    say(c, 1.78, 2.98, "woolly dots", pos="right")
    lead(c, (1.78, 2.98), (1.42, 2.93), (1.30, 2.94))
    say(c, 1.78, 2.40, "rib", pos="right")
    lead(c, (1.78, 2.40), (1.42, 2.50))
    say(c, m + 1.78, 2.98, "bumps", pos="right")
    lead(c, (m + 1.78, 2.98), (m + 1.34, 2.95))
    say(c, m + 1.78, 2.40, "pale bands", pos="right")
    lead(c, (m + 1.78, 2.40), (m + 1.47, 2.47))
    x, y = 0.98, 0.33
    half_flower(c, x, y)
    say(c, 1.84, 1.46, "petals", pos="right")
    lead(c, (1.84, 1.46), (1.38, 1.40))
    say(c, 1.84, 1.10, "stamens", pos="right")
    lead(c, (1.84, 1.10), (1.62, 1.08), (1.36, 1.19))
    say(c, 1.84, 0.74, "seeds", pos="right")
    lead(c, (1.84, 0.74), (1.05, 0.58))
    say(c, 1.84, 0.42, "wool", pos="right")
    lead(c, (1.84, 0.42), (1.24, 0.34))
    x, y = m + 0.90, 0.24
    half_cup(c, x, y)
    say(c, m + 1.60, 1.42, "one flower:", pos="right")
    say(c, m + 1.60, 1.24, "one stamen", pos="right")
    lead(c, (m + 1.60, 1.36), (x + 0.21, y + 1.09))
    say(c, m + 1.60, 0.62, "wall of", pos="right")
    say(c, m + 1.60, 0.44, "the cup", pos="right")
    lead(c, (m + 1.60, 0.56), (x + 0.40, y + 0.42))
