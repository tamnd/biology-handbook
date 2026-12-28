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


def roadmap(c, boxes, links, main=""):
    """The map of a chapter, in inches. boxes: key -> (x, y, wide, words, number), with the words on one to three
    lines; links: (from, to) or (from, to, "dashed"), a straight arrow from the middle of one side to the middle of the
    other. `main` is the box in the accent."""
    def high(k):
        return 0.46 if boxes[k][3].count("\\\\") < 2 else 0.62

    def side(k, to):
        (x, y, wide), (u, v, other) = boxes[k][:3], boxes[to][:3]
        if abs(u - x) > (wide + other) / 2:
            return x + np.sign(u - x) * wide / 2, y
        return max(x - wide / 2, u - other / 2) / 2 + min(x + wide / 2, u + other / 2) / 2, y + np.sign(v - y) * high(k) / 2

    for k, (x, y, wide, words, number) in boxes.items():
        col, h = "accent" if k == main else "ink", high(k)
        c.rounded_rect(x - wide / 2, y - h / 2, x + wide / 2, y + h / 2, 0.07, color=col,
                       width=1.3 if k == main else 0.9)
        lines(c, (x, y), words, color=col)
        c.text((x - wide / 2 + 0.02, y + h / 2), str(number), pos="above right", color="accent", gap=1.5,
               size="footnotesize")
    for a, b, *dash in links:
        kw = dict(color="muted", dash=dash[0]) if dash else {}
        c.arrow(side(a, b), side(b, a), **kw)


def rod(c, at, high, wide, waist, bands=(), color="dna", width=0.7, fill=None):
    """A chromosome as an upright rod with round ends and a waist at the height share `waist` (from the top). bands:
    pairs (top, bottom) in shares of the height, drawn darker."""
    x, y = at
    ys = np.linspace(0, 1, 90)
    r = wide / 2
    d = np.minimum(ys, 1 - ys) * high
    w = np.where(d < r, np.sqrt(np.maximum(r ** 2 - (r - d) ** 2, 0)), r)
    w = w * (1 - 0.42 * np.exp(-((ys - waist) * high / (0.42 * wide)) ** 2))
    top = y + high / 2
    side = np.stack([w, top - ys * high], axis=1)
    c.polygon(np.vstack([side * [1, 1] + [x, 0], (side * [-1, 1] + [x, 0])[::-1]]), fill=fill or tint(color, 0.7),
              color=None)
    for a, b in bands:
        m = (ys >= a) & (ys <= b)
        if m.sum() > 1:
            c.polygon(np.vstack([side[m] + [x, 0], (side[m] * [-1, 1] + [x, 0])[::-1]]), fill=tint(color, 0.15),
                      color=None)
    c.polygon(np.vstack([side + [x, 0], (side * [-1, 1] + [x, 0])[::-1]]), fill=None, color=color, width=width)


# The lengths of the human chromosomes in million base pairs, and the place of the waist from the short arm
# (GRCh38, rounded).
KARYOTYPE = {"1": (248, 123), "2": (242, 94), "3": (198, 91), "4": (190, 50), "5": (182, 48), "6": (171, 60),
             "7": (159, 60), "8": (145, 45), "9": (138, 43), "10": (134, 40), "11": (135, 53), "12": (133, 36),
             "13": (114, 18), "14": (107, 17), "15": (102, 19), "16": (90, 37), "17": (83, 25), "18": (80, 18),
             "19": (59, 26), "20": (64, 28), "21": (47, 12), "22": (51, 15), "X": (156, 61), "Y": (57, 10)}
