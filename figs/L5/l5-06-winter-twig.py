"""L5, Chapter 6, fig:l5-06-winter-twig (05-a-tree-in-winter.md). Three twigs in winter. Marks of the buds and twigs: refs
woodlandhorsechestnut, ncstateaesculus, treesshrubsaesculus, woodlandash, woodlandlime; seven vein scars as in the
picture of the horse chestnut in the article Leaf scar of Wikipedia; the ring of scale scars: wikitwig."""

import numpy as np

from _l5_06 import BROWN, CODE, GREEN, RED, head, lead, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
Y = 2.42
TWIG = tint(BROWN, 0.55)
DARK = tint(RED, 0.15)


def bud(c, p, long, wide, angle, fill, scales=0, width=0.8):
    """A pointed bud with its foot at p; scales are drawn as crossed arcs."""
    pts = sh.spline([(0, -0.36 * wide), (0.32 * long, -0.5 * wide), (0.74 * long, -0.23 * wide), (long, 0), (0.74 * long, 0.23 * wide), (0.32 * long, 0.5 * wide),
                     (0, 0.36 * wide)], 8, closed=True)
    c.polygon(sh.place(pts, p, angle), fill=fill, color="ink", width=width)
    for k in range(scales):
        t = 0.16 + 0.62 * k / max(scales - 1, 1)
        h = 0.46 * wide * (1 - 0.88 * t ** 2)
        q = np.array([(t * long - 0.02, -h), (t * long + 0.13 * long, 0.0), (t * long - 0.02, h)])
        c.path(sh.place(sh.spline(list(q), 8), p, angle), color="ink", width=0.55)


def scar(c, p, s, angle=0.0):
    """A leaf scar seen from the front, like a horseshoe, with seven vein scars. The bud is on its right side."""
    pts = sh.spline([(0.10, -0.52), (-0.28, -0.42), (-0.52, 0.0), (-0.28, 0.42), (0.10, 0.52), (0.20, 0.36), (0.06, 0.0), (0.20, -0.36)], 8, closed=True)
    c.polygon(sh.place(pts * s, p, angle), fill=tint(BROWN, 0.82), color="ink", width=0.9)
    for a in np.linspace(-1, 1, 7):
        t = a * 1.42
        q = np.array([(-0.32 * np.cos(t) + 0.06, 0.38 * np.sin(t) / np.sin(1.42))]) * s
        c.circle(tuple(sh.place(q, p, angle)[0]), 0.045 * s, color=None, fill="ink", n=14)


def chestnut(c):
    top = [(0.10, 0.11), (0.95, 0.115), (1.03, 0.15), (1.12, 0.12), (1.45, 0.12), (1.53, 0.165), (1.63, 0.125), (2.72, 0.13), (2.82, 0.175), (2.92, 0.13), (3.42, 0.14),
           (3.52, 0.17)]
    up = sh.spline([(x, Y + h) for x, h in top], 6)
    down = sh.spline([(x, Y - h) for x, h in top], 6)
    c.polygon(np.vstack([up, down[::-1]]), fill=TWIG, color="ink", width=1.0)
    for k in range(6):                                                # the ring of scale scars
        x = 1.44 + 0.034 * k
        h = 0.125 + 0.035 * np.sin(np.pi * k / 5)
        c.path(sh.spline([(x, Y + h), (x + 0.03, Y), (x, Y - h)], 6), color="ink", width=0.7)
    rs = sh.rng("pores")
    for x in np.linspace(0.22, 3.35, 26):
        if 0.85 < x < 1.15 or 1.4 < x < 1.68 or 1.98 < x < 2.60 or 2.7 < x < 2.98:
            continue
        c.polygon(sh.place(sh.blob(0.026, 0.012, rough=0, n=10), (x, Y + rs.uniform(-0.08, 0.08))), fill="white", color="ink", width=0.35)
    for x, s in ((1.02, 0.30), (2.82, 0.36)):                         # two pairs from the side
        for z in (-1, 1):
            c.polygon([(x - 0.10, Y + z * 0.135), (x + 0.01, Y + z * 0.18), (x + 0.03, Y + z * 0.15), (x - 0.08, Y + z * 0.11)], fill=tint(BROWN, 0.82), color="ink", width=0.7)
            bud(c, (x + 0.03, Y + z * 0.14), s, 0.17, z * 40, DARK, scales=3)
    bud(c, (2.24, Y), 0.32, 0.17, 0, DARK, scales=3)                  # one of the pair in front, with its scar
    scar(c, (2.16, Y), 0.23)
    bud(c, (3.50, Y), 0.68, 0.40, 0, DARK, scales=4, width=1.0)


def ash(c, x0, y):
    up = sh.spline([(x0, y + 0.055), (x0 + 0.42, y + 0.06), (x0 + 0.54, y + 0.10), (x0 + 0.66, y + 0.06), (x0 + 1.30, y + 0.06), (x0 + 1.42, y + 0.11), (x0 + 1.54, y + 0.06),
                    (x0 + 1.88, y + 0.08)], 6)
    low = up * [1, -1] + [0, 2 * y]
    c.polygon(np.vstack([up, low[::-1]]), fill=tint("ink", 0.70), color="ink", width=0.9)
    for x in (0.55, 1.43):
        for z in (-1, 1):
            bud(c, (x0 + x, y + z * 0.075), 0.17, 0.12, z * 48, tint("ink", 0.12), width=0.7)
    for z in (-1, 1):
        bud(c, (x0 + 1.80, y + z * 0.075), 0.17, 0.11, z * 40, tint("ink", 0.12), width=0.7)
    bud(c, (x0 + 1.87, y), 0.27, 0.18, 0, tint("ink", 0.12), width=0.8)


def lime(c, x0, y):
    knots = [(0.0, -0.05), (0.42, 0.05), (0.84, -0.05), (1.26, 0.05), (1.68, -0.04), (1.92, 0.03)]
    p = np.array(knots) + [x0, y]
    c.path(p, color="ink", width=5.6)
    c.path(p, color=tint(GREEN, 0.45), width=4.2)
    c.path(p + [0, 0.012], color=tint(RED, 0.30), width=2.2)
    for k, (a, b) in enumerate(p[1:-1]):
        z = 1 if k % 2 == 0 else -1
        bud(c, (a, b + z * 0.03), 0.16, 0.095, z * 48, tint("accent", 0.15), width=0.7)
    bud(c, p[-1], 0.17, 0.10, 20, tint("accent", 0.15), width=0.7)


@figure("l5-06-winter-twig", size=(W, H), aspect="equal",
        alt="Above: a thick leafless twig of horse chestnut with buds in pairs. Six names: end bud, side bud, leaf scar, vein scars, pores, ring of scale scars."
            " A bar from the ring to the end bud marks one year of growth. The leaf scar is like a horseshoe with seven dots. Below: two thinner twigs. Ash has"
            " black buds in pairs. Lime is a zigzag twig with small red buds, one by one.")
def plate(c):
    c.view(0, W, 0, H)
    chestnut(c)
    head(c, 0.05, 3.38, "horse chestnut", pos="right")
    c.path([(1.54, 2.98), (3.50, 2.98)], color="accent", width=1.2, arrow="<->")
    say(c, 2.52, 3.13, "one year of growth", color="accent")
    for x in (1.54, 3.50):
        c.segment((x, 2.90), (x, 3.06), color="accent", width=1.0)
    say(c, 4.35, 2.42, "end bud", pos="right")
    lead(c, (4.33, 2.42), (4.10, 2.42))
    say(c, 3.32, 1.88, "side bud", pos="right")
    lead(c, (3.30, 1.92), (3.02, 2.12))
    say(c, 2.42, 1.62, "leaf scar")
    lead(c, (2.40, 1.74), (2.12, 2.31))
    say(c, 1.72, 1.86, "vein scars")
    lead(c, (1.88, 1.98), (2.09, 2.39))
    say(c, 0.05, 2.90, "ring of scale scars", pos="right")
    lead(c, (1.14, 2.80), (1.48, 2.58))
    say(c, 0.42, 1.98, "pores")
    lead(c, (0.46, 2.10), (0.53, 2.37))
    c.segment((0.05, 1.40), (W - 0.05, 1.40), color="muted", width=0.5)
    head(c, 0.05, 1.22, "ash", pos="right")
    ash(c, 0.12, 0.68)
    say(c, 1.25, 0.17, "in pairs, black")
    head(c, 2.95, 1.22, "small-leaved lime", pos="right")
    lime(c, 3.02, 0.68)
    say(c, 4.05, 0.17, "one by one, red")
