"""Helpers shared by the figures of F1, Chapter 8, "The slow walk".

One colour keeps one meaning in the whole chapter, and colour is never the only sign. The one wandering molecule, the
one key line, is the rust-red accent (KEY). Diffusion is always a thin crooked arrow (crooked); a flow or a motor is
always a long smooth arrow (flow). The diffusion coefficient of a small molecule in water is about 1000 micrometres
squared per second, and of a protein in the cell about 10. A time along one direction is x squared over 2 D.
"""

import math

import numpy as np

CODE = "F1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

KEY = "accent"             # the one wandering molecule, the one key line

D_SMALL = 1000.0           # micrometres squared per second, a small molecule in water
D_PROTEIN = 10.0           # micrometres squared per second, a protein in the crowded cell

YEAR = 365.25 * 24 * 3600.0    # seconds in one year


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def time_dir(length, D):
    """The time to diffuse the length `length` (micrometres) along one direction, in seconds (D in micrometres
    squared per second)."""
    return length * length / (2 * D)


def lg(x):
    """The base ten logarithm, so that a log-log plot is a Frame in the units of the exponent."""
    return math.log10(x)


def decade_grid(c, f, x_exps, y_exps):
    """A light grid at each power of ten, for a Frame f whose units are the exponents of a log-log plot."""
    x0, x1 = x_exps[0], x_exps[-1]
    y0, y1 = y_exps[0], y_exps[-1]
    for e in x_exps:
        c.path([f(e, y0), f(e, y1)], color="light", width=0.4, layer=0)
    for e in y_exps:
        c.path([f(x0, e), f(x1, e)], color="light", width=0.4, layer=0)


def log_line(c, f, p, q, color=KEY, width=1.2, dash="solid"):
    """A straight line on a log-log Frame f between the data points p and q, each a pair (x, y)."""
    return c.path([f(lg(p[0]), lg(p[1])), f(lg(q[0]), lg(q[1]))], color=color, width=width, dash=dash)


def crooked(c, p, q, color=KEY, width=0.9, steps=9, wobble=0.16, seed=0, arrow="->"):
    """A thin crooked arrow from p to q: the sign of diffusion, a random walk that drifts from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    length = float(np.hypot(*d)) or 1.0
    normal = np.array([-d[1], d[0]]) / length
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, steps)
    off = rng.normal(0, 1, steps)
    off[0] = off[-1] = 0.0
    pts = p[None, :] + t[:, None] * d[None, :] + wobble * length * off[:, None] * normal[None, :]
    return c.path(pts, color=color, width=width, arrow=arrow)


def flow(c, p, q, color="signal", width=1.4, bow=0.0, arrow="->"):
    """A long smooth arrow from p to q: the sign of a flow or a motor. `bow` bends it to one side."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    normal = np.array([-d[1], d[0]])
    mid = (p + q) / 2 + bow * normal
    return c.path([p, mid, q], color=color, width=width, smooth=True, arrow=arrow)


def walks(seed, n_walkers, n_steps, step=1.0):
    """The paths of `n_walkers` random walks of `n_steps` unit steps from the origin, one fixed set."""
    rng = np.random.default_rng(seed)
    a = rng.uniform(0, 2 * np.pi, (n_walkers, n_steps))
    steps = step * np.stack([np.cos(a), np.sin(a)], axis=2)
    path = np.cumsum(steps, axis=1)
    return np.concatenate([np.zeros((n_walkers, 1, 2)), path], axis=1)
