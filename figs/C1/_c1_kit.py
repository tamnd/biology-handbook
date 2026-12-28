"""Helpers that all chapters of C1 share: a canvas in inches, words on several lines, a part of a canvas with its own
scale, a slipper-shaped ciliate, and small drawings that return in more than one chapter."""

import math

import numpy as np

from bhb.figlib import Canvas, tint


def inches(c, wide: float, high: float):
    """The window of a figure of size=(wide, high) in inches, so that one unit is one inch in print. The canvas keeps
    0.06 in on each side."""
    c.view(0, wide - 0.12, 0, high - 0.12)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate\\\\\\\\law". A sidecar has the same key, with the two
    backslashes, and its translation may have another number of lines."""
    rows = words.split("\\\\")
    wide = max(len(r) for r in rows) * 0.155 + 0.1
    high = len(rows) * 0.388 + 0.05
    kw.setdefault("math", False)
    c.label(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


class Part(Canvas):
    """A part of a canvas with its own origin and scale: the point (x, y) of the part lies at at + s (x, y) of the
    canvas."""

    def __init__(self, c, at=(0.0, 0.0), s=1.0, flip=False):
        super().__init__()
        self.base, self.at, self.s = c, np.asarray(at, float), s
        self.m = np.array([-s if flip else s, s])
        self.items = c.items

    def P(self, p):
        return self.base.P(self.at + np.asarray(p, dtype=float) * self.m)

    def circle(self, c, r, **kw):
        return self.base.circle(tuple(self.at + np.asarray(c, float) * self.m), r * self.s, **kw)


def slipper(c, cx, cy, long, wide, angle=0.0, hair=6.0, **kw):
    """A ciliate like a slipper: a long body, a little wider behind, with short hairs all round."""
    a = math.radians(angle)

    def at(t, out=0.0):
        x = (long / 2 + out) * math.cos(t)
        y = (wide / 2 * (1 + 0.16 * math.cos(t)) + out) * math.sin(t)
        return cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)

    for k in range(0, 360, 10):
        t = math.radians(k)
        c.segment(at(t), at(t, hair), color="muted", width=0.5)
    kw.setdefault("fill", tint("ink", 0.94))
    c.spline([at(math.radians(k)) for k in range(0, 360, 15)], color="ink", width=1.1, closed=True, **kw)


def elephant(c, at, wide, fill=None):
    """An elephant from the side, with the head at the right. It stands at `at` (the middle of its feet) and is
    `wide` from the tail to the trunk."""
    x, y = at
    s = wide / 116

    def q(pts):
        return [(x + (a - 12) * s, y + b * s) for a, b in pts]
    skin = fill or tint("ink", 0.78)
    c.spline(q([(-40, 24), (-42, 42), (-34, 58), (-14, 65), (8, 62), (22, 60), (32, 66), (44, 66), (54, 58), (60, 44),
                (64, 28), (65, 12), (70, 7), (68, 2), (60, 3), (57, 14), (55, 26), (49, 32), (40, 30), (34, 24),
                (33, 12), (33, 1), (26, 0), (19, 1), (18, 12), (16, 20), (2, 17), (-12, 19), (-15, 12), (-15, 1),
                (-22, 0), (-30, 1), (-32, 12)]), color="ink", width=0.8, closed=True, fill=skin)
    c.spline(q([(40, 58), (28, 60), (18, 50), (19, 36), (27, 28), (34, 36), (40, 44)]), color="ink", width=0.7,
             closed=True, fill=tint("ink", 0.66))
    c.spline(q([(51, 34), (58, 27), (64, 27)]), color="white", width=1.8)
    c.point(q([(48, 52)])[0], color="ink", r=0.7)
    c.spline(q([(-41, 46), (-47, 34), (-46, 22)]), color="ink", width=0.9)


def plot_in(c, wide, high, xr, yr, x="", y="", left=0.32, foot=0.42, right=0.25, top=0.32, **kw):
    """The axes of a plot in a figure of size=(wide, high) in inches. The name of the x axis stands below its right
    end, the name of the y axis above its top, so both keep their place in every language. Gives the Frame."""
    from bhb.figlib import physics as ph
    inches(c, wide, high)
    f = ph.Frame(c, xr, yr, box=(left, foot, wide - 0.12 - right, high - 0.12 - top))
    f.axes(x="", y="", over=0.14, **kw)
    if x:
        c.label((wide - 0.12 - right + 0.15, 0.0), x, pos="above left", gap=0, math="$" in x)
    if y:
        c.label((left + 0.06, high - 0.12 - top + 0.12), y, pos="right", gap=1.5, math="$" in y)
    return f
