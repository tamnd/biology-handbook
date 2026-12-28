"""L5, Chapter 10, fig:l5-10-four-lenses (01-four-kinds-of-growth.md). Green film, moss, lichen and fungus as a hand lens shows them."""

import numpy as np

from _l5_10 import CODE, CLEAR, DARK, FAINT, GREY, MID, PALE, RED, ROSE, closed, head, line, moss, oval, put, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.0
R = 0.60
XS = [0.66 + 1.323 * i for i in range(4)]
Y = 1.02


def clip(pts, x, y, r):
    """The points pulled back onto the round edge when they lie outside of it."""
    p = np.asarray(pts, float) - [x, y]
    d = np.hypot(p[:, 0], p[:, 1])
    return p * np.minimum(1, r / np.maximum(d, 1e-9))[:, None] + [x, y]


def film(c, x, y):
    rng = np.random.default_rng(2)
    done = []
    while len(done) < 150:
        a, z = rng.uniform(0, 2 * np.pi), (R - 0.06) * np.sqrt(rng.random())
        p = (x + z * np.cos(a), y + z * np.sin(a))
        if all(np.hypot(p[0] - u, p[1] - v) > 0.052 for u, v in done) and rng.random() < 0.75 + 0.25 * np.sin(6 * p[0]) * np.cos(5 * p[1]):
            done.append(p)
            c.circle(p, rng.uniform(0.020, 0.032), fill=GREY, color=DARK, width=0.4)


def stems(c, x, y):
    moss(c, put(x - 0.23, y - 0.46, 0.70, 4), open=1.0, fill=GREY, k=0.9, pairs=6)
    moss(c, put(x + 0.17, y - 0.50, 0.64, -4), open=1.0, fill=GREY, k=0.9, pairs=6, capsule=True)


def plate(c, x, y):
    """The edge of a leaf lichen: lobes to the right, cups on the plate."""
    n = 60
    a = np.linspace(-1.25, 1.25, n)
    e = 0.80 + 0.13 * np.abs(np.cos(5.2 * a)) ** 0.6
    edge = np.stack([x - 0.48 + e * np.cos(a), y + e * np.sin(a) * 0.95], axis=1)
    t = np.linspace(np.pi * 0.62, np.pi * 1.38, 30)
    back = np.stack([x + R * np.cos(t), y + R * np.sin(t)], axis=1)
    c.polygon(clip(np.vstack([edge, back]), x, y, R - 0.01), fill=ROSE, color="ink", width=0.9)
    for b in (-0.905, -0.302, 0.302, 0.905):
        q = np.array([(0.79 * np.cos(b), 0.79 * np.sin(b) * 0.95), (0.62 * np.cos(b + 0.03), 0.62 * np.sin(b + 0.03) * 0.95), (0.47 * np.cos(b), 0.47 * np.sin(b) * 0.95)]) + [x - 0.48, y]
        line(c, *q, width=0.7)
    for u, v, r in ((-0.36, 0.14, 0.10), (-0.22, -0.18, 0.115), (-0.12, 0.10, 0.075), (-0.43, -0.10, 0.07), (-0.24, 0.36, 0.075)):
        c.polygon(oval(x + u, y + v, r, r * 0.9), fill=ROSE, color="ink", width=0.9)
        c.polygon(oval(x + u, y + v, r * 0.70, r * 0.62), fill=RED, color="ink", width=0.5)


def gills(c, x, y):
    """The underside of a cap, with the cut look of the stem in the middle."""
    r = 0.49
    c.polygon(oval(x, y, r, r * 0.97, n=60), fill=MID, color="ink", width=1.0)
    c.polygon(oval(x, y, r * 0.93, r * 0.90, n=60), fill=FAINT, color="ink", width=0.6)
    n = 44
    for i in range(n):
        a = 2 * np.pi * i / n
        s = 0.11 if i % 2 == 0 else 0.27
        c.path([(x + s * np.cos(a), y + s * np.sin(a) * 0.97), (x + r * 0.92 * np.cos(a), y + r * 0.89 * np.sin(a))], color="ink", width=0.7)
    c.polygon(oval(x, y, 0.10, 0.10, n=30), fill="white", color="ink", width=1.0)


@figure("l5-10-four-lenses", size=(W, H), aspect="equal",
        alt="Four round views as through a lens. First, green film: many tiny round grains scattered on stone, with no leaves. Second, moss: two upright stems set "
            "with small pointed leaves, and one thin stalk with a capsule. Third, lichen: a flat plate with a wavy lobed edge and small round cups on it. Fourth, "
            "fungus: the underside of a small cap with thin gills that run from the stem to the edge.")
def four_lenses(c):
    c.view(0, W, 0, H)
    for x, name, words, draw in zip(XS, ("Green film", "Moss", "Lichen", "Fungus"), ("grains", "stems with leaves", "plate with cups", "gills"), (film, stems, plate, gills), strict=True):
        c.circle((x, Y), R, fill=CLEAR, color=None)
        draw(c, x, Y)
        c.polygon(oval(x, Y, R + 0.012, n=90), fill=None, color="ink", width=2.4)
        head(c, x, H - 0.14, name)
        say(c, x, 0.17, words)
