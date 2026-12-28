"""Helpers and data shared by the figures of L5, Chapter 14, "Asking a question".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper."""

import itertools

import numpy as np

from bhb.figlib import tint

CODE = "L5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

WOOD = "membrane"          # wood, posts, people
GREEN = "plastid"          # leaves and grass
BLUE = "water"             # water, sky

# Kinds on a stretch, the mean of the rounds that count, for the pairs 1 to 8. An example with made-up numbers.
HEDGE = (6.5, 5.5, 8.5, 3.5, 6, 6, 2.5, 1.5)
FENCE = (3, 3, 3.5, 2.5, 3, 2, 4.5, 1)
DIFF = [a - b for a, b in zip(HEDGE, FENCE)]
MEANS = [sum(s * abs(d) for s, d in zip(signs, DIFF)) / 8 for signs in itertools.product((1, -1), repeat=8)]
REAL = sum(DIFF) / 8
assert REAL == 2.1875 and len(MEANS) == 256 and sum(abs(m) >= REAL for m in MEANS) == 10
assert sum(HEDGE) / 8 == 5 and sum(FENCE) / 8 == 2.8125


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def ellipse(a, b, x=0.0, y=0.0, n=30):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def hedge(c, x0, x1, y, h, seed=1, step=0.09, leaves=True, width=0.7):
    """A clipped hedge from the side, from x0 to x1, its foot at y, h high."""
    rng = np.random.default_rng(seed)
    n = max(4, int((x1 - x0) / step))
    top = [(x, y + h + rng.uniform(-0.02, 0.02) * min(1, h / 0.5)) for x in np.linspace(x0 + 0.02, x1 - 0.02, n)]
    m = max(2, int(h / step))
    left = [(x0 + rng.uniform(-0.015, 0.015), q) for q in np.linspace(y, y + h - 0.02, m)]
    right = [(x1 + rng.uniform(-0.015, 0.015), q) for q in np.linspace(y + h - 0.02, y, m)]
    c.polygon(left + top + right, fill=tint(GREEN, 0.45), color="ink", width=width)
    if leaves:
        for q in np.arange(y + 0.05, y + h - 0.04, step * 0.75):
            for p in np.arange(x0 + 0.05, x1 - 0.04, step):
                a, b = p + rng.uniform(-0.025, 0.025), q + rng.uniform(-0.02, 0.02)
                s = rng.choice((-1, 1)) * 0.024
                c.path([(a - s, b - 0.012), (a, b + 0.014), (a + s, b + 0.006)], color=GREEN, width=0.6)


def fence(c, x0, x1, y, h, posts=4, mesh=0.11, width=0.45):
    """A wire fence from the side: posts, a rail and a net of diamonds."""
    for up in (1, -1):
        for s in np.arange(x0 - h, x1 + h, mesh):
            a, b = (s, y + 0.03), (s + up * h, y + h)
            t0, t1 = sorted(((x0 - a[0]) / (b[0] - a[0]), (x1 - a[0]) / (b[0] - a[0])))
            t0, t1 = max(t0, 0), min(t1, 1)
            if t1 - t0 > 0.02:
                p = [(a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])) for t in (t0, t1)]
                c.segment(p[0], p[1], color="muted", width=width)
    c.segment((x0, y + h), (x1, y + h), color="ink", width=1.0)
    for x in np.linspace(x0, x1, posts):
        c.polygon([(x - 0.022, y - 0.03), (x + 0.022, y - 0.03), (x + 0.022, y + h + 0.03), (x - 0.022, y + h + 0.03)],
                  fill=tint(WOOD, 0.3), color="ink", width=0.6)


def person(c, x, y, s, shirt, book=False, mirror=1):
    """A person seen from behind and a little from the side, feet at (x, y), s high."""
    q = lambda pts: [(x + mirror * s * a, y + s * b) for a, b in pts]  # noqa: E731
    c.polygon(q([(-0.1, 0.02), (-0.02, 0.02), (0.0, 0.4), (0.02, 0.02), (0.1, 0.02), (0.105, 0.52), (-0.105, 0.52)]), fill=tint("ink", 0.45), color="ink", width=0.6)
    c.polygon(q([(-0.115, 0.48), (0.115, 0.48), (0.135, 0.8), (0.05, 0.845), (-0.05, 0.845), (-0.135, 0.8)]), fill=shirt, color="ink", width=0.6)
    c.polygon(q([(-0.135, 0.8), (-0.18, 0.55), (-0.17, 0.45), (-0.13, 0.46), (-0.105, 0.68)]), fill=shirt, color="ink", width=0.6)
    if book:
        c.polygon(q([(0.135, 0.8), (0.19, 0.64), (0.3, 0.66), (0.3, 0.61), (0.16, 0.57), (0.105, 0.68)]), fill=shirt, color="ink", width=0.6)
        c.polygon(q([(0.24, 0.6), (0.4, 0.66), (0.38, 0.8), (0.23, 0.74)]), fill="white", color="ink", width=0.6)
    else:
        c.polygon(q([(0.135, 0.8), (0.18, 0.55), (0.17, 0.45), (0.13, 0.46), (0.105, 0.68)]), fill=shirt, color="ink", width=0.6)
    c.polygon(q(ellipse(0.075, 0.09, 0, 0.92, 24)), fill=tint("ink", 0.2), color="ink", width=0.6)


def tree(c, x, y, s):
    """A tree, its foot at (x, y), s high."""
    c.polygon([(x - 0.05 * s, y), (x + 0.05 * s, y), (x + 0.03 * s, y + 0.5 * s), (x - 0.03 * s, y + 0.5 * s)], fill=tint(WOOD, 0.3), color="ink", width=0.6)
    for a, b, r in ((-0.2, 0.6, 0.17), (0.2, 0.6, 0.17), (0, 0.75, 0.2), (0.0, 0.55, 0.16)):
        c.polygon(ellipse(r * s, r * s, x + a * s, y + b * s, 22), fill=tint(GREEN, 0.6), color="ink", width=0.6)


def bracket(c, x0, x1, y, color="accent"):
    """A measured length: a line with a tick at each end."""
    c.segment((x0, y), (x1, y), color=color, width=1.6)
    for x in (x0, x1):
        c.segment((x, y - 0.06), (x, y + 0.06), color=color, width=1.6)


def coin(c, x, y, r):
    c.circle((x, y), r, color="ink", width=0.8, fill=tint(WOOD, 0.75))
    c.circle((x, y), 0.75 * r, color="ink", width=0.4)
    c.polygon([(x + 0.45 * r * np.cos(np.pi / 2 + k * np.pi / 5) * (1 if k % 2 == 0 else 0.42),
                y + 0.45 * r * np.sin(np.pi / 2 + k * np.pi / 5) * (1 if k % 2 == 0 else 0.42)) for k in range(10)], fill="ink", color=None)


def pairs(c, x, y, sx, sy, **kw):
    """The small picture of the paired dots, its middle at (x, y)."""
    for a, b in zip(HEDGE, FENCE):
        c.segment((x - sx, y + sy * (a - 5)), (x + sx, y + sy * (b - 5)), color="accent" if b > a else "ink", width=0.8)


def yaxis(c, x, y0, unit, ticks, title, low=0):
    """A vertical axis in inches: value `low` at the height y0, `unit` inches for one kind, the title above it."""
    top = y0 + unit * (ticks[-1] - low)
    c.segment((x, y0), (x, top + 0.1), color="ink", width=0.9)
    for v in ticks:
        y = y0 + unit * (v - low)
        c.segment((x - 0.05, y), (x, y), color="ink", width=0.9)
        c.text((x - 0.09, y), f"\\strut ${v}$", pos="left")
    c.text((x - 0.25, top + 0.27), "\\strut " + title, pos="right")
