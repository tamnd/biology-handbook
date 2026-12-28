"""L5, Chapter 10, fig:l5-10-growth-forms (03-a-life-together.md). Crust, leaf and shrub from the side, and a slice through a leaf lichen."""

import numpy as np

from _l5_10 import CODE, CLEAR, FAINT, GREY, MID, PALE, RED, ROSE, SOFT, closed, head, line, oval, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.22
XS = [0.86, 2.645, 4.43]
G = 2.20            # the top of the stone
rng = np.random.default_rng(11)


def stone(c, x):
    c.polygon(np.vstack([np.stack([np.linspace(x - 0.80, x + 0.80, 30), G + 0.018 * np.sin(np.linspace(0, 11, 30) + x)], axis=1), [(x + 0.80, G - 0.24), (x - 0.80, G - 0.24)]]),
              fill=PALE, color="muted", width=0.9)
    for i in range(26):
        a = x - 0.74 + 1.48 * ((i * 0.618) % 1)
        c.circle((a, G - 0.06 - 0.14 * ((i * 0.37) % 1)), 0.011, fill="muted", color=None)


def crust(c, x):
    """Thin pieces that touch the stone with their whole underside."""
    edge = np.linspace(x - 0.55, x + 0.55, 8)
    for i in range(7):
        a, b = edge[i] + 0.008, edge[i + 1] - 0.008
        t = np.linspace(a, b, 8)
        low = G - 0.045 + 0.022 * np.sin(38 * t)
        c.polygon(np.vstack([np.stack([t, low], axis=1), [(b, G + 0.030), (b - 0.015, G + 0.052), ((a + b) / 2, G + 0.060), (a + 0.015, G + 0.052), (a, G + 0.030)]]), fill=ROSE, color="ink", width=0.9)


def leafy(c, x):
    """A plate that stands off the stone, with free edges and a few anchors."""
    for a in (-0.34, -0.20, -0.07, 0.08, 0.21, 0.36):
        line(c, (x + a, G + 0.13), (x + a + 0.012, G + 0.06), (x + a - 0.005, G - 0.01), width=1.2)
    mid = sh.spline([(x - 0.66, G + 0.33), (x - 0.50, G + 0.17), (x - 0.25, G + 0.14), (x, G + 0.17), (x + 0.26, G + 0.14), (x + 0.50, G + 0.18), (x + 0.68, G + 0.36)], 8)
    c.polygon(sh.tube(mid, 0.075), fill=ROSE, color="ink", width=0.9)
    for a in (-0.16, 0.14):
        c.polygon(closed((x + a - 0.09, G + 0.31), (x + a - 0.05, G + 0.18), (x + a + 0.05, G + 0.18), (x + a + 0.09, G + 0.31), (x + a, G + 0.285), n=6), fill=RED, color="ink", width=0.9)


def shrub(c, x):
    """A small bush that is joined to the stone at one point."""
    def branch(p, a, long, wide, depth):
        q = p + long * np.array([np.cos(a), np.sin(a)])
        c.polygon(sh.tube(sh.spline([p, (p + q) / 2 + 0.03 * long * np.array([-np.sin(a), np.cos(a)]), q], 6), np.linspace(wide, wide * 0.75, 13)), fill=ROSE, color="ink", width=0.8)
        if depth:
            for m, s in ((1, 0.78), (-1, 0.84)):
                branch(q, a + m * (0.44 - 0.03 * depth), long * s, wide * 0.72, depth - 1)
    for a in (0.86, 1.57, 2.28):
        branch(np.array([x, G + 0.01]), a, 0.24, 0.055, 3)
    c.polygon(oval(x, G + 0.015, 0.07, 0.035), fill=ROSE, color="ink", width=0.8)


def slice_(c, x0, x1, y0):
    """Four layers of a leaf lichen."""
    n = 44
    dx = (x1 - x0) / n
    c.polygon([(x0, y0), (x1, y0), (x1, y0 + 1.16), (x0, y0 + 1.16)], fill=CLEAR, color=None)
    for y, rows in ((y0 + 1.02, 3), (y0 + 0.03, 2)):
        for r in range(rows):
            for i in range(n):
                a = x0 + (i + 0.5 + 0.5 * (r % 2)) * dx
                if a < x1 - 0.01:
                    c.polygon(oval(a, y + 0.055 * r, dx * 0.52, 0.030, n=10), fill=SOFT, color="ink", width=0.5)
    for i in range(46):
        a = x0 + 0.03 + (x1 - x0 - 0.1) * ((i * 0.618034) % 1)
        y = y0 + 0.18 + 0.42 * ((i * 0.7548) % 1)
        t = rng.uniform(-0.7, 0.7)
        d = 0.16 * np.array([np.cos(t), np.sin(t)])
        p = np.array([a, y])
        q = np.array([min(a + 2 * d[0], x1 - 0.01), np.clip(y + 2 * d[1], y0 + 0.14, y0 + 0.66)])
        line(c, p, (p + q) / 2 + rng.uniform(-0.05, 0.05, 2), q, color=GREY, width=1.1)
    done = []
    for _ in range(3000):
        p = np.array([rng.uniform(x0 + 0.05, x1 - 0.05), rng.uniform(y0 + 0.70, y0 + 0.93)])
        if all(np.hypot(*(p - q)) > 0.098 for q in done):
            done.append(p)
    for p in done:
        line(c, p + [-0.055, -0.05], p + [0.0, -0.062], p + [0.055, -0.03], color=GREY, width=0.9)
        c.circle(p, 0.044, fill=RED, color="ink", width=0.6)
    for i in range(6):
        a = x0 + 0.25 + (x1 - x0 - 0.5) * i / 5
        line(c, (a, y0), (a + 0.02, y0 - 0.09), (a - 0.01, y0 - 0.19), width=2.0)


@figure("l5-10-growth-forms", size=(W, H), aspect="equal",
        alt="Three drawings in the upper row. Crust: a row of flat pieces grown into the stone. Leaf: a plate with two cups that stands a little off the stone, "
            "with free edges. Shrub: a small branched bush joined to the stone at one point. Below, a slice through a leaf lichen with four layers from top to "
            "bottom: upper skin, round partner cells, loose threads, and lower skin with anchors.")
def growth_forms(c):
    c.view(0, W, 0, H)
    for x, name, words, draw in zip(XS, ("Crust", "Leaf", "Shrub"), ("joined all over", "joined in places", "joined at one point"), (crust, leafy, shrub), strict=True):
        stone(c, x)
        draw(c, x)
        head(c, x, H - 0.13, name)
        say(c, x, G - 0.40, words)
    x0, x1, y0 = 0.10, 3.05, 0.24
    slice_(c, x0, x1, y0)
    for y, words in ((1.08, "upper skin"), (0.815, "partner cells"), (0.40, "loose threads"), (0.055, "lower skin, anchors")):
        c.path([(x1 + 0.05, y0 + y), (x1 + 0.27, y0 + y)], color="ink", width=0.8)
        say(c, x1 + 0.30, y0 + y, words, pos="right")
