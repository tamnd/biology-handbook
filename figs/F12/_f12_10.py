"""Shared drawings of F12 Chapter 10: a sitting cat, a lying dog, a head of a dog, a shark, a flat fish, a bee, prints of shoes."""

import numpy as np

from bhb.figlib import tint as mix
from bhb.figlib.bio import shape as sh


def tint(colour, k):
    """A colour with the share k of white; a hex colour stays a hex colour."""
    if not colour.startswith("#"):
        return mix(colour, k)
    v = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(a + (255 - a) * k):02X}" for a in v)


GREY = tint("ink", 0.45)
MID = tint("ink", 0.62)
DARK = tint("ink", 0.18)
PALE = tint("muted", 0.72)
FAINT = tint("muted", 0.88)
RED = tint("accent", 0.42)
SHADE = tint("accent", 0.80)
SAND = tint("#C9AE7C", 0.45)
SEA = tint("#2493B8", 0.86)
BLUE = "#2F6DB5"


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def limb(pts, wide):
    p = sh.spline(list(pts), 8)
    t = np.linspace(0, 1, len(p))
    return sh.tube(p, np.interp(t, np.linspace(0, 1, len(wide)), wide))


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def cat(c, q, fill, edge="ink", eyes="#C9E08A", k=1.0, slit=False, nose="ink"):
    """A cat that sits and looks at us. It stands on y = 0 and is 1.0 high at the ears."""
    tail = limb([(0.20, 0.07), (0.36, 0.05), (0.42, 0.14), (0.38, 0.24)], [0.09, 0.09, 0.07])
    c.polygon(q(tail), fill=fill, color=edge, width=0.9 * k)
    body = closed((-0.17, 0.0), (-0.26, 0.10), (-0.22, 0.32), (-0.13, 0.52), (-0.12, 0.62), (0.12, 0.62), (0.13, 0.52), (0.22, 0.32), (0.26, 0.10), (0.17, 0.0))
    skull = oval(0, 0.73, 0.19, 0.155)
    ears = [[(m * 0.185, 0.74), (m * 0.17, 0.99), (m * 0.03, 0.87)] for m in (1, -1)]
    c.polygon(q(sh.union([body, skull, *ears], 0.008, 1.2)), fill=fill, color=edge, width=1.0 * k)
    line(c, *q([(-0.05, 0.02), (-0.045, 0.18), (-0.07, 0.32)]), color=edge, width=0.7 * k)
    line(c, *q([(0.05, 0.02), (0.045, 0.18), (0.07, 0.32)]), color=edge, width=0.7 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.078, 0.755, 0.046, 0.042, 24)), fill=eyes, color="ink", width=0.5 * k)
        c.polygon(q(oval(m * 0.078, 0.755, 0.010 if slit else 0.022, 0.034 if slit else 0.024, 16)), fill="ink" if slit else "white", color=None)
        for v in (0.02, -0.01, -0.04):
            c.path(q([(m * 0.07, 0.675 + v * 0.4), (m * 0.31, 0.68 + v)]), color=edge, width=0.45 * k)
    c.polygon(q([(-0.022, 0.697), (0.022, 0.697), (0, 0.672)]), fill=nose, color=None)


def dog(c, q, fill=RED, k=1.0):
    """A dog that lies with its head up and one ear raised. It lies on y = 0, 2.3 long, and looks to the right."""
    ink = "ink"
    c.polygon(q(limb([(-0.86, 0.14), (-1.10, 0.06), (-1.30, 0.10), (-1.42, 0.22)], [0.13, 0.11, 0.08, 0.05])), fill=fill, color=ink, width=1.0 * k)
    parts = [oval(-0.55, 0.29, 0.38, 0.29), limb([(-0.55, 0.36), (-0.10, 0.36), (0.32, 0.42)], [0.44, 0.44, 0.52]),
             limb([(0.36, 0.34), (0.50, 0.66), (0.60, 0.96)], [0.52, 0.36, 0.28]), oval(0.66, 1.03, 0.205, 0.175),
             limb([(0.72, 0.99), (0.92, 0.95), (1.06, 0.94)], [0.24, 0.17, 0.13])]
    c.polygon(q(sh.union(parts, 0.010, 2.0)), fill=fill, color=ink, width=1.1 * k)
    c.polygon(q(limb([(0.34, 0.16), (0.60, 0.08), (1.06, 0.07)], [0.19, 0.14, 0.13])), fill=fill, color=ink, width=1.0 * k)
    c.polygon(q(limb([(-0.52, 0.07), (-0.20, 0.07), (0.04, 0.07)], [0.13, 0.12, 0.12])), fill=fill, color=ink, width=1.0 * k)
    line(c, *q([(-0.80, 0.10), (-0.76, 0.38), (-0.52, 0.48), (-0.28, 0.36), (-0.30, 0.15)]), width=0.9 * k)
    c.polygon(q(closed((0.52, 1.08), (0.44, 1.30), (0.42, 1.48), (0.56, 1.38), (0.68, 1.18))), fill="ink", color=None)
    c.polygon(q(oval(1.12, 0.985, 0.045, 0.038, 20)), fill="ink", color=None)
    c.polygon(q(oval(0.80, 1.075, 0.026, 0.026, 16)), fill="ink", color=None)
    line(c, *q([(1.10, 0.90), (0.98, 0.895), (0.88, 0.905)]), width=0.8 * k)


def nose_down(c, q, fill=RED, k=1.0):
    """The head of a dog, with its nose to the ground at (0, 0). The neck leaves at the upper left."""
    parts = [limb([(-1.15, 0.86), (-0.85, 0.72), (-0.58, 0.52)], [0.50, 0.44, 0.36]), oval(-0.50, 0.46, 0.25, 0.20), limb([(-0.42, 0.40), (-0.18, 0.20), (-0.05, 0.11)], [0.28, 0.20, 0.15])]
    c.polygon(q(sh.union(parts, 0.010, 1.8)), fill=fill, color="ink", width=1.0 * k)
    c.polygon(q(closed((-0.66, 0.60), (-0.52, 0.55), (-0.50, 0.25), (-0.60, 0.10), (-0.72, 0.28))), fill="ink", color=None)
    c.polygon(q(oval(0.02, 0.085, 0.045, 0.04, 20)), fill="ink", color=None)
    c.polygon(q(oval(-0.34, 0.47, 0.026, 0.026, 16)), fill="ink", color=None)


def shark(c, q, fill=GREY, k=1.0, gape=False):
    """A small catshark, 1.0 long, that swims to the right. Its middle is (0, 0)."""
    body = closed((0.50, 0.005), (0.44, 0.045), (0.30, 0.075), (0.10, 0.080), (-0.10, 0.060), (-0.28, 0.035), (-0.44, 0.040), (-0.56, 0.075), (-0.60, 0.050), (-0.50, 0.000),
                  (-0.46, -0.035), (-0.40, -0.030), (-0.28, -0.012), (-0.10, -0.035), (0.10, -0.050), (0.30, -0.050), (0.44, -0.030))
    fins = [[(-0.02, 0.05), (-0.13, 0.15), (-0.15, 0.04)], [(-0.24, 0.03), (-0.32, 0.10), (-0.34, 0.02)], [(-0.08, -0.02), (-0.18, -0.10), (-0.19, -0.02)], [(-0.27, -0.01), (-0.35, -0.065), (-0.36, -0.01)]]
    c.polygon(q(sh.union([body, *fins], 0.005, 0.9)), fill=fill, color="ink", width=0.9 * k)
    c.polygon(q([(0.24, -0.035), (0.10, -0.15), (0.13, -0.04)]), fill=fill, color="ink", width=0.8 * k)
    c.polygon(q(oval(0.385, 0.030, 0.014, 0.011, 14)), fill="ink", color=None)
    for u in (0.21, 0.235, 0.26):
        c.path(q([(u, 0.035), (u - 0.006, -0.005)]), width=0.6 * k)
    line(c, *q([(0.44, -0.020), (0.40, -0.018), (0.36, -0.030)]), width=0.7 * k)


def flatfish(c, q, fill=tint("#8A6A48", 0.35), k=1.0):
    """A flat fish from the side in the sand, 0.7 long."""
    c.polygon(q(closed((0.32, 0.0), (0.18, 0.075), (-0.05, 0.085), (-0.22, 0.03), (-0.36, 0.06), (-0.36, -0.05), (-0.22, -0.02), (-0.05, -0.05), (0.18, -0.045))), fill=fill, color="ink", width=0.9 * k)
    for u in (0.20, 0.25):
        c.polygon(q(oval(u, 0.075 - 0.3 * (u - 0.20), 0.020, 0.020, 14)), fill="white", color="ink", width=0.6 * k)


def field(c, x, y, r=(0.30, 0.42), squash=0.72, color="accent"):
    """Curved lines above a thing at (x, y): the electric field."""
    for a in r:
        t = np.linspace(np.radians(25), np.radians(155), 22)
        c.path([(x + a * np.cos(u), y + a * squash * np.sin(u)) for u in t], color=color, width=1.3)


def bee(c, x, y, s=0.26, angle=20.0, fill="#E0AC25"):
    """A bee from above."""
    q = put(x, y, s, angle)
    for m in (1, -1):
        c.polygon(q(put(0.10, m * 0.12, 1, m * 128)(oval(0.26, 0, 0.27, 0.10, 24))), fill="white", color="ink", width=0.6)
    c.polygon(q(oval(-0.22, 0, 0.36, 0.17)), fill=fill, color="ink", width=0.7)
    for u in (-0.40, -0.24, -0.08):
        c.path(q([(u, -0.145), (u, 0.145)]), width=1.3)
    c.polygon(q(oval(0.26, 0, 0.13, 0.13, 20)), fill="ink", color=None)
    for m in (1, -1):
        c.path(q([(0.34, m * 0.06), (0.50, m * 0.14)]), width=0.6)


def shoe(c, x, y, s, angle, fill, left=True):
    """The print of a shoe, s long."""
    q = put(x, y, s, angle, flip=left)
    c.polygon(q(closed((0.0, 0.5), (0.17, 0.36), (0.15, 0.10), (0.08, -0.06), (-0.12, -0.06), (-0.20, 0.14), (-0.15, 0.40))), fill=fill, color=None)
    c.polygon(q(closed((0.07, -0.16), (0.09, -0.34), (-0.02, -0.46), (-0.13, -0.34), (-0.12, -0.16))), fill=fill, color=None)


def plant(c, x, y, s=1.0, leaf=tint("plastid", 0.45)):
    for a, r in ((58, 0.27), (90, 0.31), (122, 0.27), (24, 0.20), (156, 0.20)):
        q = put(x, y + 0.13 * s, r * s, a)
        c.polygon(q(closed((0.0, 0.0), (0.45, 0.17), (1.0, 0.0), (0.45, -0.17))), fill=leaf, color="ink", width=0.7)
    c.polygon([(x - 0.10 * s, y + 0.15 * s), (x - 0.07 * s, y), (x + 0.07 * s, y), (x + 0.10 * s, y + 0.15 * s)], fill=GREY, color="ink", width=0.9)
