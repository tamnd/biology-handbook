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
