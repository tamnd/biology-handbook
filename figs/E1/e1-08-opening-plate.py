"""E1, Chapter 8, fig:e1-08-opening-plate (index.md). A black-headed gull carries an empty eggshell away from its nest,
while a crow looks for food. Our own drawing, not to scale."""

import random

import numpy as np

from _e1_08 import CODE, EGG, at, egg, gull, shell, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3


def tuft(c, x, y, s, seed, n=7, colour=None):
    """A tuft of dry grass."""
    rng = random.Random(seed)
    for k in range(n):
        lean = (k - (n - 1) / 2) * 0.13 + rng.uniform(-0.05, 0.05)
        h = s * rng.uniform(0.7, 1.05)
        c.spline([(x + 0.03 * (k - n / 2), y), (x + lean * s * 0.45, y + 0.6 * h), (x + lean * s * 1.5, y + h)],
                 color=colour or tint(EGG, 0.2), width=0.8)


def nest(c, x, y):
    """A flat nest of grass with one chick and two eggs."""
    rng = random.Random(4)
    u = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    c.polygon(np.stack([x + 0.78 * np.cos(u), y + 0.2 * np.sin(u)], axis=1), fill=tint(EGG, 0.62), color=None)
    egg(c, x - 0.36, y + 0.12, 0.42, angle=12)
    egg(c, x + 0.0, y + 0.07, 0.42, angle=-14)
    chick(c, x + 0.38, y + 0.05)
    for _ in range(110):                       # the front rim of the nest, over the lower part of the eggs
        t = rng.uniform(np.pi * 0.97, np.pi * 2.03)
        p = np.array([x + 0.8 * np.cos(t), y + 0.2 * np.sin(t)])
        d = np.array([-np.sin(t), 0.35 * np.cos(t)]) * rng.uniform(0.08, 0.2)
        d[1] += rng.uniform(-0.05, 0.05)
        c.path([p - d, p + d], color=tint(EGG, rng.choice([0.05, 0.2, 0.4])), width=0.8)


def chick(c, x, y):
    """A downy chick that lies low, with spots, 0.5 inch long."""
    body = [(-0.27, 0.02), (-0.2, 0.17), (0.0, 0.22), (0.12, 0.27), (0.22, 0.33), (0.32, 0.29), (0.35, 0.2), (0.28, 0.1),
            (0.22, 0.0), (0.0, -0.05), (-0.2, -0.04)]
    c.spline(at(body, x, y), closed=True, fill=tint(EGG, 0.5), color="ink", width=0.7)
    for p in ((-0.14, 0.1), (-0.05, 0.16), (0.03, 0.08), (0.12, 0.17), (0.22, 0.27), (-0.1, 0.02), (0.13, 0.05)):
        c.circle((x + p[0], y + p[1]), 0.016, color=None, fill=tint("ink", 0.25), n=10)
    c.circle((x + 0.28, y + 0.24), 0.017, color=None, fill="ink", n=12)
    c.polygon([(x + 0.34, y + 0.23), (x + 0.42, y + 0.19), (x + 0.33, y + 0.17)], fill=tint("ink", 0.35), color="ink", width=0.5)


def crow(c, x, y, s):
    """A crow in flight, seen from the front and a little below."""
    half = [(0.0, 0.1), (0.25, 0.2), (0.6, 0.42), (1.0, 0.36), (1.35, 0.12), (1.12, 0.14), (1.1, 0.02), (0.92, 0.1), (0.85, -0.03),
            (0.68, 0.06), (0.4, -0.06), (0.16, -0.12)]
    for m in (False, True):
        c.polygon(at(half, x, y, s, m), fill="ink", color="ink", width=0.5)
    c.spline(at([(-0.16, 0.1), (0.0, 0.26), (0.16, 0.1), (0.14, -0.2), (0.2, -0.46), (0.0, -0.5), (-0.2, -0.46), (-0.14, -0.2)],
                x, y, s), closed=True, fill="ink", color="ink", width=0.5)
    c.polygon(at([(-0.05, 0.22), (0.06, 0.12), (-0.02, 0.06)], x, y, s), fill="white", color="ink", width=0.4)


@figure("e1-08-opening-plate", size=(W, H), aspect="equal",
        alt="A black-headed gull with a dark head and a red bill walks over sand away from its nest. It holds half of an"
            " empty eggshell, spotted outside and white inside. In the nest are a downy chick and two spotted eggs with"
            " the colour of the sand. High on the right a crow flies.")
def opening_plate(c):
    c.view(0, W, 0, H)
    ground = [(0, 0), (W, 0), (W, 1.62), (4.4, 1.7), (3.3, 1.58), (2.2, 1.72), (1.1, 1.62), (0, 1.76)]
    c.polygon(ground, fill=tint(EGG, 0.86), color=None)
    c.spline([(0, 1.76), (1.1, 1.62), (2.2, 1.72), (3.3, 1.58), (4.4, 1.7), (W, 1.62)], color=tint(EGG, 0.4), width=0.8)
    rng = random.Random(8)
    for _ in range(90):
        c.circle((rng.uniform(0.05, W - 0.05), rng.uniform(0.52, 1.45)), 0.008, color=None, fill=tint(EGG, 0.45), n=8)
    for k, (x, y, s) in enumerate(((0.3, 1.5, 0.5), (0.68, 1.58, 0.36), (2.3, 1.58, 0.42), (3.0, 1.56, 0.34))):
        tuft(c, x, y, s, seed=k)
    nest(c, 1.02, 0.92)
    tuft(c, 0.22, 0.72, 0.62, seed=11, n=8)
    tuft(c, 1.98, 0.62, 0.42, seed=12, n=6)
    gull(c, 3.55, 0.62, 0.58)
    crow(c, 4.45, 2.82, 0.42)
    c.text((1.02, 0.38), "chick and eggs, hard to see")
    c.text((4.25, 0.3), "empty shell, white inside")
    c.segment((4.72, 0.42), (4.86, 1.3), color="muted", width=0.7)
    c.text((3.78, 2.8), "a crow looks for food", pos="left")
