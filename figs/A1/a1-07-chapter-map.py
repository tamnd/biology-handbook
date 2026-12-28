"""A1, Chapter 7, fig:a1-07-chapter-map (index.md). Seven sections on one way, with a small picture for each."""

import math

import numpy as np

from _a1_07 import CODE, GREY, INNER, OUTER, PALE, clam, line, oval, plan, put, say, snailcut, squid, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
BW, BH = 1.19, 1.12


def coil(c, x, y):
    t = np.linspace(-3.3 * 2 * math.pi, 0, 200)
    r = 0.36 * 2.0 ** (t / (2 * math.pi))
    p = np.stack([x - 0.03 + r * np.cos(t), y + 0.04 + r * np.sin(t)], axis=1)
    c.polygon(p[-62:], fill=PALE, color=None)
    c.path(p, color="ink", width=1.4)
    c.segment((x - 0.03 + 0.18, y + 0.04), (x - 0.03 + 0.36, y + 0.04), color="ink", width=1.4)


def tongue(c, x, y):
    p = sh.resample(sh.spline(np.array([(x - 0.42, y - 0.16), (x - 0.36, y + 0.10), (x - 0.10, y + 0.17), (x + 0.42, y + 0.10)]), 12), 13)
    n = sh.normals(p)
    n = n * np.sign(n[-1, 1])
    c.polygon(sh.tube(p, 0.09), fill=INNER, color="ink", width=0.7)
    for k in range(1, 12):
        c.polygon([p[k] + n[k] * 0.045 - (p[k] - p[k - 1]) * 0.35, p[k] + n[k] * 0.17 - (p[k] - p[k - 1]) * 0.9, p[k] + n[k] * 0.045 + (p[k] - p[k - 1]) * 0.35], fill="ink", color="ink", width=0.4)


def eye(c, x, y):
    c.circle((x, y), 0.30, fill="white", color="ink", width=1.3)
    a = np.radians(np.linspace(-115, 115, 60))
    ring = lambda r: np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1)  # noqa: E731
    c.polygon(np.vstack([ring(0.29), ring(0.23)[::-1]]), fill=OUTER, color="ink", width=0.5)
    c.circle((x - 0.17, y), 0.095, fill=PALE, color="ink", width=0.9)
    for u in (-0.14, -0.05, 0.05, 0.14):
        line(c, (x + math.sqrt(0.09 - u * u), y + u), (x + 0.40, y + u * 0.7), (x + 0.50, y + u * 0.4), color="ink", width=0.8)


@figure("a1-07-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes on one way. First row: 1 one plan, 2 the twist, 3 clams that filter, 4 a shell grows. Second row, from right to left: 5 a tongue of teeth, "
            "6 squid and octopus, 7 two eyes. Each box holds a small picture, and arrows lead from box to box.")
def chapter_map(c):
    c.view(0, W, 0, H)
    xs = [0.63 + 1.343 * k for k in range(4)]
    items = [(xs[0], 2.12, "1  one plan", lambda x, y: plan(c, x, y - 0.02, 0.44)), (xs[1], 2.12, "2  the twist", lambda x, y: snailcut(c, x - 0.02, y, 0.48)),
             (xs[2], 2.12, "3  the filter", lambda x, y: clam(c, x - 0.06, y + 0.04, 0.42)), (xs[3], 2.12, "4  the coil", lambda x, y: coil(c, x, y)),
             (xs[3], 0.62, "5  the tongue", lambda x, y: tongue(c, x, y)), (xs[2], 0.62, "6  the jet", lambda x, y: squid(c, x, y + 0.02, 0.45)),
             (xs[1], 0.62, "7  two eyes", lambda x, y: eye(c, x - 0.06, y + 0.02))]
    for x, y, words, icon in items:
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
        icon(x, y + 0.13)
        say(c, x, y - 0.43, words)
    for k in range(3):
        c.arrow((xs[k] + BW / 2 + 0.01, 2.12), (xs[k + 1] - BW / 2 - 0.01, 2.12), width=1.4)
    c.arrow((xs[3], 2.12 - BH / 2 - 0.02), (xs[3], 0.62 + BH / 2 + 0.02), width=1.4)
    for k in (3, 2):
        c.arrow((xs[k] - BW / 2 - 0.01, 0.62), (xs[k - 1] + BW / 2 + 0.01, 0.62), width=1.4)
