"""E4, Chapter 3, fig:e4-03-mat-growth (01-the-mounds-of-shark-bay.md). The top of a mound in the four steps of
mech:e4-03-mat-growth, after the description of Reid and co-workers (2000). Our own drawing, not to scale."""

import numpy as np

from _e4_03 import MAT, MAT_PALE, SAND, SAND_PALE, curve, oval, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e4-03-mat-growth
W, H = 1.25, 1.3


def grains(c, y, rows, seed, thin=1.0):
    """Rows of sand grains from the height y up. Gives the height of their top."""
    r = np.random.RandomState(seed)
    a = 0.085
    for j in range(rows):
        for k in range(-1, 8):
            x = 0.1 + 0.175 * k + (0.087 if j % 2 else 0) + r.uniform(-0.012, 0.012)
            q = oval(x, y + 0.15 * j + 0.08 + r.uniform(-0.01, 0.01), a * r.uniform(0.88, 1.0), a * r.uniform(0.75, 0.88), turn=r.uniform(0, 180))
            if q[:, 0].min() > 0 and q[:, 0].max() < W:
                c.polygon(q, fill=SAND, color="ink", width=0.5)
    return y + 0.15 * rows + 0.01


def threads(c, y0, y1, seed, n=7):
    r = np.random.RandomState(seed)
    for k in range(n):
        x = 0.14 + (W - 0.28) * k / (n - 1)
        ys = np.linspace(y0, y1 * 1.0 - r.uniform(0, 0.08), 6)
        c.path(curve([(np.clip(x + r.uniform(-0.055, 0.055), 0.03, W - 0.03), y) for y in ys]), color=MAT, width=1.5)


def rock(c):
    """The old layers below, hard since long."""
    c.polygon([(0, 0), (W, 0), (W, 0.3), (0, 0.3)], fill=SAND_PALE, color=None)
    for y, k in ((0.1, 0.6), (0.2, 0.6), (0.3, 1.8)):
        c.segment((0, y), (W, y), color="ink", width=k)


def film(c, y):
    x = np.linspace(0, W, 60)
    top = y + 0.1 + 0.012 * np.sin(8 * x)
    c.polygon([(0, y - 0.02), (W, y - 0.02)] + list(zip(x[::-1], top[::-1])), fill=MAT_PALE, color=None)
    c.path(list(zip(x, top)), color=MAT, width=1.4)


@figure("e4-03-mat-growth", size=(w(1), 1.72), panels=PANELS, cols=4,
        alt="Four cuts through the top of a mound. Sand grains with green threads between them; a smooth green film over the grains; a thin dark crust on the grains under the film;"
            " new grains on the crust with threads that run up between them.")
def growth(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
        rock(c)
        top = grains(c, 0.31, 2, 3)
    a_top = top
    threads(a, 0.33, a_top + 0.13, 1)
    a.caption = "sand is caught"
    film(b, a_top + 0.02)
    b.caption = "a film spreads"
    crust(d, a_top)
    film(d, a_top + 0.09)
    d.caption = "a crust forms"
    crust(e, a_top)
    t = grains(e, a_top + 0.06, 2, 8)
    threads(e, a_top + 0.07, t + 0.13, 5)
    e.caption = "sand comes again"


def crust(c, y):
    x = np.linspace(0, W, 40)
    c.polygon([(0, y - 0.02), (W, y - 0.02)] + list(zip(x[::-1], (y + 0.055 + 0.008 * np.sin(13 * x))[::-1])), fill="ink", color=None)
