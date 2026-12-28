"""Helpers shared by the figures of E1, Chapter 8, "Adaptation and how to test it".

Every canvas of the chapter is drawn in inches, so a length in a program is a length on paper. A shape is written once
in its own units and placed with `at(points, x, y, s)`."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

EGG = "membrane"           # the brown family of the biology kit: eggs, sand, dry grass
LINE = 0.165               # the distance of two lines of a label, in inches


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def at(pts, x, y, s=1.0, mirror=False, angle=0.0):
    """The points of a shape in its own units, put at (x, y) with the scale s."""
    return sh.place(pts, (x, y), angle, s, mirror)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """One bar of a chart round x, from y0 to y1."""
    a, b = x - width / 2, x + width / 2
    c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=fill, color=edge, width=0.8)


def bars(c, box, top, step, entries, name, width=0.42):
    """A bar chart in the box (x0, y0, x1, y1) with a scale from 0 to top. An entry is (words under the bar as a list of
    lines, value, words over the bar, fill)."""
    x0, y0, x1, y1 = box
    k = (y1 - y0) / top
    for v in range(0, top + 1, step):
        c.segment((x0, y0 + k * v), (x1, y0 + k * v), color="light", width=0.5)
        c.text((x0, y0 + k * v), str(v), pos="left", size="footnotesize", tick=True)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.7)
    gap = (x1 - x0) / len(entries)
    for i, (words, v, over, fill) in enumerate(entries):
        x = x0 + gap * (i + 0.5)
        bar(c, x, y0, y0 + k * v, width, fill=fill)
        c.text((x, y0 + k * v), over, pos="above", halo=True)
        lines(c, x, y0 - 0.14, words)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.7)
    c.text((x0 - 0.28, y1 + 0.17), name, pos="right")


# ------------------------------------------------------------------------------------------------ the gull
def egg_line(n=40):
    """The outline of an egg, one unit long, with the blunt end on the left."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    x = 0.5 * np.cos(t)
    return np.stack([x, 0.36 * np.sin(t) * (1 - 0.22 * x)], axis=1)


SPOTS = [(-0.3, 0.1), (-0.2, -0.14), (-0.08, 0.18), (0.02, 0.0), (0.12, -0.17), (0.18, 0.14), (0.32, 0.02), (-0.34, -0.06),
         (0.27, -0.1), (-0.16, 0.03)]


def egg(c, x, y, s, angle=0.0, spots=True, fill=None):
    """A spotted egg of the length s."""
    c.polygon(at(egg_line(), x, y, s, angle=angle), fill=fill or tint(EGG, 0.55), color="ink", width=0.7)
    if spots:
        for p in at(np.array(SPOTS), x, y, s, angle=angle):
            c.circle(p, 0.035 * s, color=None, fill=tint("ink", 0.25), n=10)


def shell(c, x, y, s, angle=0.0, mirror=False):
    """Half of an empty eggshell: spotted outside, white inside. The open side shows on the left."""
    t = np.linspace(-np.pi / 2, np.pi / 2, 24)
    dome = np.stack([0.62 * np.cos(t), 0.42 * np.sin(t)], axis=1)
    c.polygon(at(dome, x, y, s, mirror, angle), fill=tint(EGG, 0.45), color="ink", width=0.7)
    for p in at(np.array([(0.25, 0.2), (0.3, -0.12), (0.45, 0.05), (0.2, 0.02), (0.2, -0.28)]), x, y, s, mirror, angle):
        c.circle(p, 0.035 * s, color=None, fill=tint("ink", 0.25), n=10)
    u = np.linspace(0, 2 * np.pi, 30, endpoint=False)
    rim = np.stack([0.14 * np.cos(u), 0.42 * np.sin(u)], axis=1)
    c.polygon(at(rim, x, y, s, mirror, angle), fill="white", color="ink", width=0.7)


BODY = [(1.02, 1.80), (0.72, 1.50), (0.1, 1.33), (-0.7, 1.12), (-1.3, 0.98), (-1.85, 0.86), (-1.8, 0.72), (-1.1, 0.62),
        (-0.4, 0.5), (0.3, 0.48), (0.9, 0.68), (1.25, 1.02), (1.42, 1.42), (1.46, 1.72)]
HOOD = [(1.0, 1.72), (1.02, 1.95), (1.18, 2.14), (1.42, 2.12), (1.58, 1.95), (1.56, 1.8), (1.44, 1.66), (1.2, 1.6)]
WING = [(0.78, 1.28), (0.1, 1.27), (-0.7, 1.08), (-1.5, 0.93), (-2.05, 0.82), (-1.2, 0.78), (-0.4, 0.74), (0.35, 0.78),
        (0.8, 1.0)]
WINGTIP = [(-1.45, 0.94), (-2.3, 0.78), (-1.3, 0.78)]
BILL = [(1.55, 1.93), (1.8, 1.89), (2.0, 1.78), (1.78, 1.79), (1.55, 1.81)]


def gull(c, x, y, s, mirror=False, with_shell=True):
    """A black-headed gull in summer, that walks to the right with half a shell in its bill. The feet are at y."""
    for leg in ([(0.2, 0.5), (0.3, 0.24), (0.22, 0.02), (0.5, 0.02)], [(-0.12, 0.5), (-0.26, 0.26), (-0.5, 0.1), (-0.3, 0.02)]):
        c.path(at(leg, x, y, s, mirror), color="accent", width=1.4)
    c.spline(at(BODY, x, y, s, mirror), closed=True, fill="white", color="ink", width=0.9)
    c.polygon(at(WINGTIP, x, y, s, mirror), fill="ink", color="ink", width=0.5)
    c.spline(at(WING, x, y, s, mirror), closed=True, fill=tint("ink", 0.78), color="ink", width=0.7)
    if with_shell:
        px, py = at(np.array([(2.03, 1.64)]), x, y, s, mirror)[0]
        shell(c, px, py, 0.62 * s, angle=-20, mirror=mirror)
    c.polygon(at(BILL, x, y, s, mirror), fill="accent", color="accent", width=0.6)
    c.spline(at(HOOD, x, y, s, mirror), closed=True, fill=tint("ink", 0.2), color="ink", width=0.7)
    c.circle(at(np.array([(1.4, 1.95)]), x, y, s, mirror)[0], 0.045 * s, color=None, fill="white", n=14)


# ------------------------------------------------------------------------------------------------ small pictures
def feather(c, x, y, s, left=0.16, right=0.16, colour="ink", fill=None):
    """A feather with a vane, s high, with its foot at (x, y). left and right are the widths of the two sides."""
    up = np.linspace(0.22, 1.0, 14)
    bulge = np.sin(np.pi * ((up - 0.22) / 0.78) ** 0.75) ** 0.6
    a = np.stack([-left * bulge, up], axis=1)
    b = np.stack([right * bulge, up], axis=1)
    c.polygon(at(np.vstack([a, b[::-1]]), x, y, s), fill=fill or tint(colour, 0.85), color=colour, width=0.7)
    for k in range(1, 12):
        for q in (a, b):
            tip = q[k]
            c.path(at([(0, tip[1] - 0.09), (tip[0] * 0.97, tip[1])], x, y, s), color=colour, width=0.35)
    c.path(at([(0, 0), (0, 0.99)], x, y, s), color=colour, width=1.1)


def small_tree(c, x, y, s, marks=(), colour="ink"):
    """A small tree of four species, s wide, with its root at (x, y). marks are tips (0 to 3) that carry a dot."""
    t = [-0.5, -0.17, 0.17, 0.5]
    top = 0.8
    for i, j in ((0, 1), (2, 3)):
        m = (t[i] + t[j]) / 2
        c.path(at([(t[i], top), (t[i], 0.45), (t[j], 0.45), (t[j], top)], x, y, s), color=colour, width=1.0)
        c.path(at([(m, 0.45), (m, 0.18), (0, 0.18)], x, y, s), color=colour, width=1.0)
    c.path(at([(0, 0.18), (0, 0)], x, y, s), color=colour, width=1.0)
    for i in range(4):
        c.point(at(np.array([(t[i], top)]), x, y, s)[0], r=2.2, color="accent" if i in marks else colour, hollow=i not in marks)


def low_curve(c, x, y, s, colour="accent"):
    """Two axes and a curve with a lowest point, s wide, with the corner of the axes at (x, y)."""
    c.path(at([(0, 0.8), (0, 0), (1, 0)], x, y, s), color="ink", width=0.8)
    u = np.linspace(0.12, 0.98, 40)
    c.path(at(np.stack([u, 0.045 / u ** 1.2 + 0.42 * u - 0.02], axis=1), x, y, s), color=colour, width=1.3)
    c.point(at(np.array([(0.35, 0.285)]), x, y, s)[0], r=1.8, color="ink")


def fly_mark(c, x, y, s):
    """A fly from the side, s long."""
    u = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    c.polygon(at(np.stack([0.42 * np.cos(u), 0.17 * np.sin(u)], axis=1), x, y, s, angle=15), fill="ink", color="ink", width=0.4)
    c.circle(at(np.array([(0.5, 0.15)]), x, y, s)[0], 0.13 * s, fill="ink", color="ink", width=0.4, n=16)
    c.polygon(at(np.stack([0.42 * np.cos(u) - 0.3, 0.12 * np.sin(u)], axis=1), x, y + 0.24 * s, s, angle=-25), fill="white",
              color="ink", width=0.6)
    for d in (-0.12, 0.06, 0.24):
        c.path(at([(d, -0.1), (d + 0.08, -0.26), (d, -0.4)], x, y, s), color="ink", width=0.6)
