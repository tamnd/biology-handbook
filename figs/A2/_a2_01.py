"""Helpers shared by the figures of A2, Chapter 1, "A map of the body". One unit of a drawing is one inch on the page.

The right side of a body that faces the reader is at the left of the picture. The spleen is the one organ in the accent colour."""

import numpy as np

from _a2_body import TONE, Body, outlines
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LINE = 0.165
FAINT = tint("muted", 0.90)
PALE = tint("muted", 0.78)
GREY = tint("ink", 0.45)
SHADE = tint("accent", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def lead(c, *pts, color="ink", width=0.6):
    """A thin line from a label to its part."""
    c.path(list(pts), color=color, width=width)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def closed(pts, n=10):
    return sh.spline(pts, n, closed=True)


def placed(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def star(c, x, y, r=0.10, fill="accent"):
    """The mark of the pain."""
    a = np.radians(90 + 360 / 16 * np.arange(16))
    q = np.where(np.arange(16) % 2, 0.42 * r, r)
    c.polygon(np.stack([x + q * np.cos(a), y + q * np.sin(a)], axis=1), fill=fill, color="ink", width=0.6)


def part_above(rings, cut):
    """The pieces of a closed ring above the height `cut`, as one ring."""
    ring = np.asarray(rings, float).reshape(-1, 2)
    out = []
    for p, q in zip(ring, np.roll(ring, -1, axis=0), strict=True):
        if p[1] >= cut:
            out.append(p)
        if (p[1] - cut) * (q[1] - cut) < 0:
            out.append(p + (cut - p[1]) / (q[1] - p[1]) * (q - p))
    return np.array(out)


def trunk(c, b, low, high=None, fill=None, width=0.9, view="front"):
    """The skin between the heights `low` and `high` in mm, with no line along the cuts."""
    ring = outlines("surface/skin", view)[0][0]
    ring = np.roll(ring, -int(np.argmin(ring[:, 1])), axis=0)
    full = part_above(ring, low)
    if high is not None:
        k = int(np.argmin(full[:, 0]))
        full = np.roll(full, -k, axis=0)
        full = part_above(full * [1, -1], -high) * [1, -1]
    c.shapes([np.array([b.p(*p) for p in full])], fill=fill or TONE["skin"], color=None, spline=False)
    flat = lambda p: abs(p[1] - low) < 1e-6 or (high is not None and abs(p[1] - high) < 1e-6)
    n = len(full)
    start = next((k for k in range(n) if flat(full[k]) and flat(full[k - 1])), 0)
    run = []
    for p in np.vstack([np.roll(full, -start, axis=0), full[start]]):
        run.append(b.p(*p))
        if flat(p):
            if len(run) > 2:
                c.path(run, color="ink", width=width)
            run = [b.p(*p)]


def phone(c, x, y, s=1.0, angle=0.0):
    """A telephone receiver."""
    p = closed([(-0.30, 0.02), (-0.28, 0.14), (-0.12, 0.20), (0.12, 0.20), (0.28, 0.14), (0.30, 0.02), (0.27, -0.05), (0.15, -0.05), (0.13, 0.05), (0.08, 0.09), (-0.08, 0.09), (-0.13, 0.05), (-0.15, -0.05), (-0.27, -0.05)])
    c.polygon(placed(p, x, y, s, angle), fill=GREY, color="ink", width=0.9)


def clipped(c, b, name, low, high, side=None, fill=None, color="ink", width=0.6):
    """A part between two heights in mm. The cut edges have a line too."""
    for shape in outlines(name, b.view, side):
        ring = part_above(shape[0], low)
        if len(ring) > 2:
            ring = part_above(ring * [1, -1], -high) * [1, -1]
        if len(ring) > 2:
            c.shapes([np.array([b.p(*p) for p in ring])], fill=fill, color=color, width=width, spline=False)


def sheet(c, x0, y0, x1, y1, fill="white", color="ink", width=0.9):
    """A plain rectangle that lies under the outlines of the body."""
    c.shapes([np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float)], fill=fill, color=color, width=width, spline=False)


def dome(b, width=1.6, color="accent"):
    """The upper edge of the diaphragm, seen from the front."""
    ring = outlines("chest/diaphragm", "front")[0][0]
    us = np.linspace(-118, 118, 60)
    q = np.roll(ring, -1, axis=0)
    top = []
    for u in us:
        hit = (ring[:, 0] > u) != (q[:, 0] > u)
        a, d = ring[hit], q[hit]
        top.append(b.p(u, (a[:, 1] + (u - a[:, 0]) / (d[:, 0] - a[:, 0]) * (d[:, 1] - a[:, 1])).max()))
    b.c.path(top, color=color, width=width)


def donor_form(c, x, y, s=1.0):
    """A sheet of paper with lines of writing and a signature: a donor who agreed."""
    c.polygon(placed([(-0.30, -0.38), (0.30, -0.38), (0.30, 0.38), (-0.30, 0.38)], x, y, s), fill="white", color="ink", width=1.0)
    for k, end in enumerate((0.20, 0.22, 0.14)):
        c.path(placed([(-0.22, 0.26 - 0.12 * k), (end, 0.26 - 0.12 * k)], x, y, s), color="muted", width=1.2)
    t = np.linspace(0, 1, 60)
    ink = np.stack([-0.16 + 0.32 * t, -0.18 + 0.055 * np.sin(20 * t) * (1 - 0.6 * t)], axis=1)
    c.path(placed(ink, x, y, s), color="accent", width=1.4)
    c.path(placed([(-0.22, -0.27), (0.22, -0.27)], x, y, s), color="ink", width=0.6)


BONES = ("skeleton/skull", "skeleton/spine", "skeleton/ribs", "skeleton/sternum", "skeleton/clavicle", "skeleton/hip-bone", "skeleton/sacrum", "skeleton/humerus", "skeleton/radius", "skeleton/ulna", "skeleton/hand-bones", "skeleton/femur", "skeleton/tibia", "skeleton/fibula", "skeleton/foot-bones")


__all__ = [k for k in dir() if not k.startswith("__")]
