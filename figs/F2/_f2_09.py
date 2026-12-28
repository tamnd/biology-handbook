"""Helpers shared by the figures of F2, Chapter 9, "Gases"."""

import math

import numpy as np

from bhb.figlib import tint

CODE = "F2"

SEA, SUMMIT = 13.33, 4.0      # kPa, the oxygen partial pressure in the alveoli at the sea and on Everest

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def pressure(h, p0=100.0, scale=7.6):
    """Air pressure at height h in km, as a fraction of p0, falling exponentially with scale height `scale` km."""
    return p0 * math.exp(-h / scale)


def saturation(p_mmhg):
    """Oxygen saturation (per cent) from the Severinghaus 1979 dissociation equation, p in mmHg."""
    if p_mmhg <= 0:
        return 0.0
    return 100.0 / (23400.0 / (p_mmhg ** 3 + 150.0 * p_mmhg) + 1.0)


def sat_kpa(p_kpa):
    """Oxygen saturation (per cent) as a function of oxygen partial pressure in kPa."""
    return saturation(p_kpa / 0.1333224)


def spread(box, n, seed=1, top=None):
    """n points in the box (x0, y0, x1, y1) that keep apart. With `top`, the box is air up to that height in km and the
    points thin out with the pressure."""
    x0, y0, x1, y1 = box
    rng, out = np.random.default_rng(seed), []
    thin = lambda y: 1.0 if top is None else pressure((y - y0) / (y1 - y0) * top, 1.0)
    for _ in range(n):
        best, far, tries = None, -1.0, 0
        while best is None or tries < 30:
            tries = 0 if best is None else tries + 1
            p = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1)])
            if rng.uniform() > thin(p[1]):
                continue
            d = min((np.hypot(*(p - q)) for q in out), default=1.0) * thin(p[1]) ** 0.5
            if d > far:
                best, far = p, d
        out.append(best)
    return out


def molecule(c, p, r=0.035, oxygen=False):
    """A molecule of the air: a light dot for oxygen, a dark one for nitrogen."""
    if oxygen:
        c.circle(p, r, fill=tint("accent", 0.6), color="accent", width=0.6)
    else:
        c.circle(p, r, fill=tint("ink", 0.35), color=None)


def air(c, box, n, seed=1, r=0.035, top=None):
    """Air in a box: n molecules, one in five of them oxygen."""
    for i, p in enumerate(spread(box, n, seed, top)):
        molecule(c, p, r, oxygen=i % 5 == 0)


def column(c, x, y, wide, high, n, r=0.03):
    """A column of air from the sea to 8.8 km, `high` inches high, that thins with the height."""
    c.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], fill=tint("water", 0.9), width=0.9)
    m = r + 0.03
    air(c, (x + m, y + m, x + wide - m, y + high - m), n, seed=3, r=r, top=8.8)


def mountain(c, x, y, wide, high):
    """A mountain with its summit at (x, y + high) and snow on the top."""
    left = [(-0.5, 0), (-0.36, 0.24), (-0.3, 0.3), (-0.19, 0.6), (-0.13, 0.67), (0, 1)]
    right = [(0.1, 0.72), (0.15, 0.68), (0.26, 0.38), (0.34, 0.3), (0.5, 0)]
    at = lambda pts: [(x + a * wide, y + b * high) for a, b in pts]
    c.polygon(at(left + right), fill=tint("ink", 0.82), width=1.0)
    c.polygon(at([(-0.13, 0.67), (0, 1), (0.1, 0.72), (0.05, 0.62), (0.01, 0.7), (-0.05, 0.6), (-0.08, 0.68)]),
              fill="white", width=0.8)


def cell(c, at=(0.0, 0.0), s=1.0):
    """A red blood cell, seen a little from the side."""
    x, y = at
    ring = lambda a, b: [(x + s * a * math.cos(t), y + s * b * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 73)[:-1]]
    c.polygon(ring(0.3, 0.2), fill=tint("energy", 0.45), width=0.9)
    c.polygon(ring(0.17, 0.09), fill=tint("energy", 0.65), color="energy", width=0.6)


def s_curve(c, x, y, wide, high, color="accent", width=1.3):
    """The saturation curve of haemoglobin from 0 to 16 kPa in a small frame. It gives the place of a pressure on it."""
    at = lambda p: (x + wide * p / 16, y + high * sat_kpa(p) / 100)
    c.polyline([(x, y + high), (x, y), (x + wide, y)], color="muted", width=0.8)
    c.path([(x, y)] + [at(p) for p in np.linspace(0.1, 16, 120)], color=color, width=width)
    return at
