"""E4, Chapter 8, fig:e4-08-early-fishes (07-jaws-and-devonian-reefs.md). Sacabambaspis and Xiushanosteus from the side.

Sacabambaspis janvieri: after the words of Gagnier and Blieck (1989) and of Pradel and co-workers (2007): a body of about
35 centimetres, a large shield above and one below over the front third, about twenty small plates between them, eyes at the
front end, long narrow scales on the body, a tail with a long lower thread and a small web. Xiushanosteus mirabilis: after the
words of Zhu and co-workers (2022) and of the Wikipedia page on it: about 3 centimetres, a flat armoured head with spines that
point back, jaws, two fins on the back with spines, paired fins, small scales. No picture was traced; the outline of the soft
edges and of the tail fins is a choice of this drawing."""

import numpy as np

from _e4_08 import HARD, SHELL, SOFT, W, bar, curve, lead, oval, say
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

H = 3.58


def part(up, lo, a, b):
    """The outline of a body between x = a and x = b."""
    x = np.linspace(a, b, 24)
    return np.vstack([np.stack([x, np.interp(x, up[:, 0], up[:, 1])], 1), np.stack([x, np.interp(x, lo[:, 0], lo[:, 1])], 1)[::-1]])


def straps(c, up, lo, a, b, n, half, width=0.5):
    """Two rows of narrow scales that meet in a line at half the height."""
    for x in np.linspace(a, b, n):
        m = lambda t, x=x: (x + t, *(np.interp(x + t, q[:, 0], q[:, 1]) for q in (up, lo)))  # noqa: E731
        x1, u, v = m(0.0)
        mid = v + half * (u - v)
        c.path([(x1 + 0.07, u), (x1, mid), (x1 + 0.07, v)], color="ink", width=width)


@figure("e4-08-early-fishes", size=(W, H), aspect="equal",
        alt="Two fishes from the side. Above, one with two head shields, a row of small plates, eyes at the front end and a thin tail rod. Below, one with a flat armoured head, a spine, jaws, two back fins and paired fins.")
def early_fishes(c):
    c.view(0, W, 0, H)
    say(c, 0.03, 3.44, "(a)", pos="right")
    # Sacabambaspis: the head points to the left
    X, Y = 0.22, 2.62
    up = curve([(0, 0.02), (0.10, 0.16), (0.45, 0.31), (1.0, 0.40), (1.55, 0.42), (2.3, 0.33), (3.1, 0.17), (3.75, 0.075)], 14) + np.array([X, Y])
    lo = curve([(0, 0.02), (0.08, -0.10), (0.45, -0.28), (1.0, -0.37), (1.55, -0.35), (2.3, -0.24), (3.1, -0.07), (3.75, 0.015)], 14) + np.array([X, Y])
    web = curve([(3.45, 0.11), (3.66, 0.27), (3.90, 0.21), (3.98, 0.055)], 8)
    under = curve([(3.50, 0.0), (3.68, -0.13), (3.88, -0.10), (3.98, 0.03)], 8)
    for w in (web, under):
        c.polygon(w + np.array([X, Y]), fill=SOFT, color=None)
        c.path(w + np.array([X, Y]), color="ink", width=0.8, dash="dashed")
    rod = curve([(3.70, 0.045), (4.05, 0.04), (4.40, 0.02), (4.62, 0.03)], 10) + np.array([X, Y])
    end = curve([(4.42, 0.02), (4.54, 0.10), (4.68, 0.07), (4.70, 0.02), (4.67, -0.04), (4.54, -0.05)], 6, True) + np.array([X, Y])
    c.polygon(end, fill=SOFT, color=None)
    c.path(end, color="ink", width=0.7, dash="dashed", closed=True)
    body = part(up, lo, X + 1.40, X + 3.75)
    c.polygon(body, fill=SHELL, color="ink", width=0.9)
    straps(c, up, lo, X + 1.62, X + 3.62, 30, 0.52)
    c.polygon(sh.tube(rod, np.linspace(0.062, 0.03, len(rod))), fill=HARD, color="ink", width=0.7)
    # the shields and the plates between them
    seam_u = curve([(0.13, 0.055), (0.6, 0.06), (1.2, 0.10), (1.62, 0.17)], 10) + np.array([X, Y])
    seam_l = curve([(0.13, -0.015), (0.6, -0.03), (1.2, 0.0), (1.60, 0.07)], 10) + np.array([X, Y])
    k = up[:, 0] < X + 1.45
    top = np.vstack([[(X + 0.03, Y + 0.035)], up[k][2:], curve([up[k][-1], (X + 1.68, Y + 0.33), seam_u[-1]], 6), seam_u[::-1]])
    k = lo[:, 0] < X + 1.40
    low = np.vstack([[(X + 0.06, Y - 0.03)], lo[k][3:], curve([lo[k][-1], (X + 1.62, Y - 0.18), seam_l[-1]], 6), seam_l[::-1]])
    c.polygon(np.vstack([seam_u, seam_l[::-1]]), fill="white", color=None)
    n = 20
    for i in range(n):
        a, b = i / n, (i + 0.86) / n
        g = lambda t, q: np.array([np.interp(t, np.linspace(0, 1, len(q)), q[:, j]) for j in (0, 1)])  # noqa: E731
        c.polygon([g(a, seam_u), g(b, seam_u), g(b, seam_l), g(a, seam_l)], fill=HARD, color="ink", width=0.45)
    for o in (top, low):
        c.polygon(o, fill=HARD, color="ink", width=1.0)
    c.polygon(oval(X + 0.115, Y + 0.10, 0.042), fill="white", color="ink", width=0.9)
    c.circle((X + 0.115, Y + 0.10), 0.018, fill="ink", color=None, n=16)
    c.path([(X + 0.012, Y - 0.01), (X + 0.13, Y - 0.045)], color="ink", width=1.4)
    say(c, X + 0.95, 3.44, "upper shield")
    lead(c, (X + 0.95, 3.35), (X + 0.95, Y + 0.25))
    say(c, X + 2.2, 3.44, "small plates")
    lead(c, (X + 2.0, 3.35), (X + 1.22, Y + 0.05))
    say(c, X + 4.05, 3.24, "thin rod")
    lead(c, (X + 4.13, 3.15), (X + 4.18, Y + 0.05))
    say(c, X + 0.62, 2.02, "lower shield")
    lead(c, (X + 0.72, 2.11), (X + 0.80, Y - 0.20))
    cm = 4.70 / 35
    bar(c, 3.85, 3.85 + 10 * cm, 2.12, "10 cm")
    # Xiushanosteus
    say(c, 0.03, 1.66, "(b)", pos="right")
    X, Y = 0.55, 0.92
    up = curve([(0, 0.02), (0.18, 0.13), (0.55, 0.24), (1.05, 0.31), (1.5, 0.30), (2.1, 0.22), (2.7, 0.13), (3.2, 0.13), (3.75, 0.33)], 14) + np.array([X, Y])
    lo = curve([(0, -0.02), (0.2, -0.12), (0.6, -0.20), (1.05, -0.23), (1.5, -0.21), (2.1, -0.12), (2.7, -0.02), (3.2, 0.03), (3.75, 0.29)], 14) + np.array([X, Y])
    fins = [[(1.52, 0.28), (1.72, 0.56), (1.86, 0.55), (1.93, 0.40), (2.02, 0.23)], [(2.28, 0.18), (2.46, 0.42), (2.60, 0.41), (2.66, 0.28), (2.74, 0.12)],
            [(1.14, -0.20), (1.32, -0.40), (1.52, -0.45), (1.58, -0.33), (1.46, -0.20)], [(1.92, -0.13), (2.08, -0.29), (2.24, -0.31), (2.26, -0.20), (2.16, -0.10)],
            [(3.06, 0.04), (3.25, -0.17), (3.44, -0.21), (3.40, -0.02), (3.46, 0.10), (3.75, 0.30)]]
    for f in fins:
        p = curve(f, 8) + np.array([X, Y])
        c.polygon(p, fill=SOFT, color=None)
        c.path(p, color="ink", width=0.8, dash="dashed")
    c.polygon(part(up, lo, X + 0.9, X + 3.75), fill=SHELL, color="ink", width=0.9)
    r = 0.062
    for i, x in enumerate(np.arange(X + 1.42, X + 3.35, r)):
        for y in np.arange(Y - 0.3, Y + 0.35, r):
            y = y + (r / 2 if i % 2 else 0)
            u, v = np.interp(x, up[:, 0], up[:, 1]), np.interp(x, lo[:, 0], lo[:, 1])
            if v + 0.035 < y < u - 0.035:
                c.path([(x - 0.012, y + 0.024), (x + 0.014, y), (x - 0.012, y - 0.024)], color="ink", width=0.45)
    for a, b in (((1.52, 0.28), (1.72, 0.57)), ((2.28, 0.18), (2.46, 0.43))):
        c.polygon(sh.tube(np.linspace(a, b, 8), np.linspace(0.055, 0.015, 8)) + np.array([X, Y]), fill=HARD, color="ink", width=0.7)
    # head armour, trunk armour with the spine, jaws
    trunk = curve([(0.90, 0.295), (1.20, 0.31), (1.42, 0.28), (1.46, 0.06), (1.40, -0.20), (1.15, -0.225), (0.90, -0.21), (0.94, 0.05)], 8, True) + np.array([X, Y])
    c.polygon(trunk, fill=HARD, color="ink", width=1.0)
    spine = [(1.02, -0.03), (1.20, 0.0), (1.90, 0.02), (1.20, -0.10), (1.03, -0.13)]
    c.polygon(np.array(spine) + np.array([X, Y]), fill=HARD, color="ink", width=1.0)
    head = curve([(0.0, 0.02), (0.18, 0.13), (0.55, 0.245), (0.92, 0.30), (0.97, 0.15), (0.92, -0.02), (0.62, -0.05), (0.30, -0.05), (0.05, -0.03)], 8, True) + np.array([X, Y])
    c.polygon(head, fill=HARD, color="ink", width=1.0)
    jaw = curve([(0.05, -0.055), (0.30, -0.07), (0.60, -0.07), (0.68, -0.13), (0.55, -0.19), (0.20, -0.125)], 8, True) + np.array([X, Y])
    c.polygon(jaw, fill=HARD, color="ink", width=1.0)
    c.polygon(oval(X + 0.24, Y + 0.075, 0.052), fill="white", color="ink", width=0.9)
    c.circle((X + 0.24, Y + 0.075), 0.024, fill="ink", color=None, n=16)
    c.path(np.array([(0.44, 0.20), (0.50, 0.06), (0.68, 0.03), (0.94, 0.06)]) + np.array([X, Y]), color="ink", width=0.6)
    say(c, X + 0.55, 1.66, "armoured head")
    lead(c, (X + 0.55, 1.57), (X + 0.62, Y + 0.17))
    say(c, X + 2.08, 1.72, "fins with a spine")
    lead(c, (X + 1.95, 1.63), (X + 1.70, Y + 0.49))
    lead(c, (X + 2.20, 1.63), (X + 2.41, Y + 0.38))
    say(c, 0.42, 0.44, "jaw")
    lead(c, (0.55, 0.53), (X + 0.30, Y - 0.10))
    say(c, 1.45, 0.24, "paired fins")
    lead(c, (1.62, 0.33), (X + 1.34, Y - 0.35))
    lead(c, (1.95, 0.29), (X + 2.10, Y - 0.24))
    bar(c, 3.75, 3.75 + 3.75 / 3, 0.36, "1 cm")
