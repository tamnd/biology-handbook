"""Helpers shared by the figures of A1, Chapter 1, "What counts as an animal".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper. A shape is written once
in its own units and placed with `at(points, x, y, s)`."""

import random

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

GREEN = "plastid"          # the breadcrumb sponge and the green branch
RED = "rna"                # the red sponge of Wilson, and animal cells in general
BROWN = "membrane"         # rock and seaweed
LINE = 0.165               # the distance of two lines of a label, in inches


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(np.asarray(pts, dtype=float), (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def ellipse(a, b, n=36, x=0.0, y=0.0):
    """The outline of an ellipse with the half axes a and b."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def tube(c, pts, wide, fill, color=None, n=30):
    """A canal through the points with one width or a width for each point."""
    line = sh.spline(np.array(pts, dtype=float), n=n)
    if np.ndim(wide):
        s = sh.steps(line)
        wide = np.interp(s / s[-1], np.linspace(0, 1, len(wide)), wide)
    c.polygon(sh.tube(line, wide), fill=fill, color=color, width=0.6)


def cell(c, x, y, r, colour=RED, seed=0, nucleus=True, light=0.55, width=0.6):
    """A round cell with a slightly uneven outline."""
    rng = random.Random(seed)
    a, b = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    t = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    rad = r * (1 + 0.05 * np.cos(2 * t + a) + 0.04 * np.cos(3 * t + b))
    c.polygon(np.stack([x + rad * np.cos(t), y + rad * np.sin(t)], axis=1), fill=tint(colour, light), color=tint(colour, 0.05), width=width)
    if nucleus:
        c.circle((x + 0.1 * r, y), 0.3 * r, color=None, fill=tint(colour, 0.05), n=12)


def hair(c, x, y, angle, length, amp=0.02, waves=1.5, width=0.7, color="ink"):
    """A flagellum: a wavy line from (x, y) in the direction of the angle in degrees."""
    u = np.linspace(0, 1, 26)
    p = np.stack([length * u, amp * np.minimum(1, 4 * u) * np.sin(2 * np.pi * waves * u)], axis=1)
    c.path(at(p, x, y, 1.0, angle=angle), color=color, width=width)


def room(c, x, y, r, n=9, colour=RED, skip=(), water=0.8):
    """A round room of a sponge: small cells around it, each with a hair towards the middle. `skip` holds the angles of
    the canals, where no cell sits."""
    c.circle((x, y), r, color=None, fill=tint("water", water), n=30)
    for k in range(n):
        a = 360 * k / n
        if any(abs((a - s + 180) % 360 - 180) < 200 / n for s in skip):
            continue
        t = np.radians(a)
        q = r * 0.42
        cell(c, x + r * np.cos(t), y + r * np.sin(t), q * 0.62, colour, seed=k, nucleus=False, light=0.35, width=0.5)
        hair(c, x + (r - 0.6 * q) * np.cos(t), y + (r - 0.6 * q) * np.sin(t), a + 180, r * 0.42, amp=r * 0.05, waves=1, width=0.5)


def collared(c, x, y, s, angle=90.0, colour="signal", fingers=7, long=1.0, width=0.8, nucleus=True, tail=1.5):
    """A choanoflagellate with the length s of its cell body, its flagellum in the direction of the angle."""
    # its own units: the body from -0.5 to 0.5 along the x axis, the collar and the flagellum to the right
    def put(p):
        return at(p, x, y, s, angle=angle)
    for v in np.linspace(-1, 1, fingers):
        c.path(put([(0.42, 0.17 * v), (0.42 + 0.72 * long, 0.42 * v)]), color=tint(colour, 0.0), width=width * 0.8)
    u = np.linspace(0, 1, 30)
    c.path(put(np.stack([0.45 + tail * u, 0.1 * np.minimum(1, 3 * u) * np.sin(2 * np.pi * 1.6 * u)], axis=1)), color="ink", width=width)
    t = np.linspace(0, 2 * np.pi, 30, endpoint=False)
    body = np.stack([0.5 * np.cos(t), (0.36 - 0.1 * np.cos(t)) * np.sin(t)], axis=1)
    c.polygon(put(body), fill=tint(colour, 0.6), color=tint(colour, 0.0), width=width)
    if nucleus:
        c.polygon(put(ellipse(0.15, 0.15, n=18, x=-0.12)), fill=tint(colour, 0.15), color=None)


def rod(c, x, y, angle=0.0, long=0.09, thick=0.035, colour="series1"):
    """A bacterium in the shape of a rod."""
    t = np.linspace(-90, 90, 7)
    h, r = (long - thick) / 2, thick / 2
    p = [(h + r * np.cos(np.radians(a)), r * np.sin(np.radians(a))) for a in t]
    p += [(-h - r * np.cos(np.radians(a)), -r * np.sin(np.radians(a))) for a in t]
    c.polygon(at(p, x, y, 1.0, angle=angle), fill=tint(colour, 0.25), color=None)


def ball(c, x, y, n, r, s, **kw):
    """A rosette of n cells: the bodies in a ring of the radius r, the collars outwards."""
    for k in range(n):
        a = 360 * k / n + 90
        collared(c, x + r * np.cos(np.radians(a)), y + r * np.sin(np.radians(a)), s, angle=a, **kw)


def packed(x0, y0, a, b, d):
    """The places of cells of the distance d that fill an ellipse with the half axes a and b."""
    out, row = [], 0
    for y in np.arange(-b, b + d, d * 0.87):
        shift = d / 2 if row % 2 else 0.0
        for x in np.arange(-a - d, a + d, d):
            if ((x + shift) / a) ** 2 + (y / b) ** 2 <= 1.0:
                out.append((x0 + x + shift, y0 + y))
        row += 1
    return out


def fork(c, x0, tips, x1, stem=None, color="ink", width=1.0, y=None):
    """A square fork at x0 to the heights `tips`, each branch to x1 (one number or one for each tip), and a stem."""
    ends = x1 if np.ndim(x1) else [x1] * len(tips)
    c.segment((x0, min(tips)), (x0, max(tips)), color=color, width=width)
    for t, e in zip(tips, ends):
        c.segment((x0, t), (e, t), color=color, width=width)
    mid = y if y is not None else (min(tips) + max(tips)) / 2
    if stem is not None:
        c.segment((stem, mid), (x0, mid), color=color, width=width)
    return mid


def crust(c, x, y, s, cones=((-0.42, 0.16), (0.12, 0.24), (0.52, 0.14)), colour=GREEN, wide=0.85):
    """A crust of the breadcrumb sponge with low cones, its base from x - wide*s to x + wide*s at y. Gives the holes."""
    xs = np.linspace(-wide, wide, 70)
    edge = np.clip((wide - np.abs(xs)) / 0.16, 0, 1) ** 0.5
    top = edge * (0.17 + 0.025 * np.sin(9 * xs) + 0.018 * np.sin(17 * xs + 1))
    for cx, h in cones:
        top += h * np.exp(-((xs - cx) / 0.1) ** 2)
    pts = [(p, q) for p, q in zip(xs, top)] + [(wide, -0.05), (-wide, -0.05)]
    c.polygon(at(pts, x, y, s), fill=tint(colour, 0.45), color=tint(colour, 0.0), width=0.9)
    holes = []
    for cx, h in cones:
        hy = float(np.interp(cx, xs, top))
        c.polygon(at(ellipse(0.045, 0.02, x=cx, y=hy - 0.012), x, y, s), fill=tint("ink", 0.2), color=tint(colour, 0.0), width=0.6)
        holes.append((x + s * cx, y + s * hy))
    return holes
