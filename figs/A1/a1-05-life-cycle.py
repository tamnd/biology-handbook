"""A1, Chapter 5, fig:a1-05-life-cycle (02-one-plan-two-forms.md). The life of a moon jellyfish in six steps."""

import numpy as np

from _a1_05 import CLEAR, CODE, at, bell, curve, polyp, rings, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 6
W, H = 1.7, 1.32


def ledge(c, y=0.12):
    c.polygon([(0.12, y - 0.1), (W - 0.12, y - 0.1), (W - 0.12, y), (0.12, y)], fill=tint("muted", 0.65), color="ink", width=0.7)


def larva(c, x, y, s, angle=0.0):
    p = sh.blob(1.0, 0.55, rough=0, n=40)
    n = sh.normals(p, closed=True)
    for k in range(0, 40, 2):
        c.segment(at([p[k]], x, y, s, angle=angle)[0], at([p[k] + 0.24 * n[k] * (1 if np.dot(n[k], p[k]) > 0 else -1)], x, y, s, angle=angle)[0], color="ink", width=0.5)
    c.polygon(at(p, x, y, s, angle=angle), fill=CLEAR, color="ink", width=0.8)


def star(c, x, y, s, turn=0.0, squash=1.0):
    """A young medusa from above: eight arms with a notch at each end."""
    pts = []
    for k in range(8):
        a = turn + 2 * np.pi * k / 8
        for r, d in ((0.45, -0.39), (0.72, -0.2), (1.0, -0.15), (0.86, 0.0), (1.0, 0.15), (0.72, 0.2)):
            pts.append((r * np.cos(a + d), r * np.sin(a + d) * squash))
    c.polygon(at(pts, x, y, s), fill=CLEAR, color="ink", width=0.8)
    c.polygon(at([(0.2 * np.cos(t), 0.2 * np.sin(t) * squash) for t in np.linspace(0, 2 * np.pi, 20)[:-1]], x, y, s), fill="white", color="ink", width=0.6)


def stack(c, x, y, s, n=5):
    """A foot with n discs on it, the largest on top."""
    c.polygon(at(np.array([(-0.13, 0), (-0.1, 0.35), (0.1, 0.35), (0.13, 0)]), x, y, s), fill=CLEAR, color="ink", width=0.8)
    c.polygon(at([(-0.09, 0.3), (0.09, 0.3), (0.09, 0.4 + 0.19 * (n - 1)), (-0.09, 0.4 + 0.19 * (n - 1))], x, y, s), fill=CLEAR, color="ink", width=0.8)
    for k in range(n):
        r, h = 0.3 + 0.045 * k, 0.4 + 0.19 * k
        disc = np.array([(-0.12, -0.07), (-r * 0.8, -0.03), (-r, 0.09), (-r * 0.6, 0.05), (0, 0.07), (r * 0.6, 0.05), (r, 0.09), (r * 0.8, -0.03), (0.12, -0.07)])
        c.polygon(at(sh.spline(disc, n=5, closed=True) + (0, h), x, y, s), fill=CLEAR, color="ink", width=0.8)


@figure("a1-05-life-cycle", size=(w(1), 3.5), panels=PANELS, cols=3,
        alt="Six panels: an oval larva with short hairs and its path; a small polyp on a ledge; a polyp with a bud on its side; a"
            " polyp pinched into a pile of five discs; a young medusa with eight arms that leaves the pile; a round bell with"
            " tentacles and four arms.")
def life_cycle(a, b, d, e, f, g):
    for c in (a, b, d, e, f, g):
        c.view(0, W, 0, H)
    larva(a, 1.12, 0.78, 0.26, 20)
    a.path(curve((0.15, 0.3), (0.32, 0.5), (0.5, 0.42), (0.66, 0.58)), color="accent", width=1.2, dash="dashed", arrow="->")
    a.caption = "larva"
    ledge(b)
    polyp(b, W / 2, 0.12, 0.68, arms=7)
    b.caption = "polyp"
    ledge(d)
    polyp(d, W / 2 - 0.08, 0.4, 0.36, arms=5, angle=-52, edge=0.7)
    polyp(d, W / 2 - 0.12, 0.12, 0.68, arms=7)
    d.caption = "buds"
    ledge(e)
    stack(e, W / 2, 0.12, 0.92)
    e.caption = "stack of discs"
    ledge(f)
    stack(f, 0.5, 0.12, 0.8, n=3)
    star(f, 1.16, 0.92, 0.33, turn=0.2)
    f.path(curve((0.62, 0.72), (0.7, 0.82), (0.79, 0.88)), color="accent", width=1.2, arrow="->")
    f.caption = "young medusa"
    bell(g, W / 2, 0.68, 0.6, threads=17)
    rings(g, W / 2, 0.68, 0.6)
    g.caption = "medusa"
