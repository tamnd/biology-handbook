"""Helpers shared by the figures of A2, Chapter 2, "Staying within limits". One unit of a drawing is one inch on the page.

A person from the side is one unit tall, stands with the feet at y = 0 and looks to the right. A body from the front has y = 0 at the
crotch, 1.0 at the shoulders and 1.52 at the crown. `put` moves, mirrors and scales them. The outlines are simple drawings of nobody.
"""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A2"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline([tuple(p) for p in pts], color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


# ------------------------------------------------------------------------------------------------ graphs
class Plot:
    """A graph in the rectangle x0..x1, y0..y1 (inches) with its axes in the units of the data."""

    def __init__(self, c, box, xr, yr):
        self.c, self.box, self.xr, self.yr = c, box, xr, yr

    def at(self, x, y):
        x0, x1, y0, y1 = self.box
        return (x0 + (x1 - x0) * (x - self.xr[0]) / (self.xr[1] - self.xr[0]),
                y0 + (y1 - y0) * (y - self.yr[0]) / (self.yr[1] - self.yr[0]))

    def frame(self, xticks=(), yticks=(), xname="", yname=(), fx="{:g}", fy="{:g}"):
        """The axes, with the name of the upright axis in one or two lines above it."""
        c, (x0, x1, y0, y1) = self.c, self.box
        c.path([(x0, y0), (x1 + 0.08, y0)], width=0.7)
        c.path([(x0, y0), (x0, y1 + 0.06)], width=0.7)
        for x in xticks:
            p = self.at(x, self.yr[0])
            c.path([p, (p[0], p[1] - 0.04)], width=0.7)
            say(c, p[0], p[1] - 0.13, fx.format(x))
        for y in yticks:
            p = self.at(self.xr[0], y)
            c.path([p, (p[0] - 0.04, p[1])], width=0.7)
            say(c, p[0] - 0.06, p[1], fy.format(y), pos="left", gap=0)
        if xname:
            say(c, (x0 + x1) / 2, y0 - 0.32, xname)
        yname = (yname,) if isinstance(yname, str) else yname
        for i, t in enumerate(yname):
            say(c, x0 - 0.30, y1 + 0.20 + 0.16 * (len(yname) - 1 - i), t, pos="right", gap=0)

    def draw(self, f, a, b, n=160, **kw):
        kw.setdefault("color", "accent")
        kw.setdefault("width", 1.5)
        self.c.path([self.at(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], **kw)

    def level(self, y, a=None, b=None, **kw):
        kw.setdefault("color", "ink")
        kw.setdefault("width", 0.8)
        kw.setdefault("dash", "dashed")
        self.c.path([self.at(self.xr[0] if a is None else a, y), self.at(self.xr[1] if b is None else b, y)], **kw)


def bell(p, mean, sd, a, b, lo, hi, top=1.0):
    """A bell curve on the plot p: pale between lo and hi, the accent in the two tails."""
    f = lambda x: top * math.exp(-0.5 * ((x - mean) / sd) ** 2)  # noqa: E731

    def under(u, v):
        xs = np.linspace(u, v, 60)
        return [p.at(u, 0)] + [p.at(x, f(x)) for x in xs] + [p.at(v, 0)]
    p.c.polygon(under(lo, hi), fill=PALE, color=None)
    p.c.polygon(under(a, lo), fill=RED, color=None)
    p.c.polygon(under(hi, b), fill=RED, color=None)
    for x in (lo, hi):
        p.c.path([p.at(x, 0), p.at(x, f(x))], color="ink", width=0.8)
    p.draw(f, a, b, color="ink", width=1.4)
    return f


# ------------------------------------------------------------------------------------------------ people from the side
def tube(c, q, pts, a, b, fill="white", width=0.9, n=10):
    """An arm or a leg from the thick end a to the thin end b."""
    p = sh.spline(list(pts), n)
    c.polygon(q(sh.tube(p, np.linspace(a, b, len(p)))), fill=fill, color="ink", width=width)


def shoe(c, q, ankle, turn=0.0, k=1.0):
    pts = sh.place(closed((-0.035, 0.02), (-0.03, -0.03), (0.03, -0.035), (0.10, -0.035), (0.10, -0.012), (0.04, 0.015), n=6), ankle, turn, 1.0)
    c.polygon(q(pts), fill="ink", color="ink", width=0.6 * k)


def face(c, q, k=1.0, fill="white"):
    """A head from the side, one unit tall, looking to the left."""
    p = sh.spline([(-0.12, -0.60), (-0.13, -0.45), (-0.30, -0.41), (-0.375, -0.35), (-0.37, -0.255), (-0.355, -0.215), (-0.395, -0.17), (-0.385, -0.125), (-0.475, -0.09),
                   (-0.455, -0.045), (-0.40, 0.06), (-0.405, 0.14), (-0.375, 0.29), (-0.26, 0.44), (-0.04, 0.52), (0.21, 0.48), (0.39, 0.31), (0.445, 0.09), (0.40, -0.12),
                   (0.30, -0.27), (0.265, -0.42), (0.29, -0.60)], 8)
    c.polygon(q(p), fill=fill, color=None)
    c.path(q(p), color="ink", width=1.1 * k)
    line(c, *q([(-0.355, -0.215), (-0.30, -0.225), (-0.26, -0.215)]), width=0.9 * k)
    c.polygon(q(oval(-0.315, 0.048, 0.026, 0.036, n=16)), fill="ink", color=None)


HAIR = closed((-0.39, 0.24), (-0.28, 0.45), (-0.04, 0.56), (0.24, 0.51), (0.43, 0.32), (0.48, 0.08), (0.42, -0.16), (0.28, -0.22), (0.20, -0.04), (0.10, 0.12), (-0.06, 0.24), (-0.26, 0.25), n=6)


def trunk_of(hip, neck):
    a, b = np.array(hip, float), np.array(neck, float)
    h = np.hypot(*(b - a))
    d = (b - a) / h
    m = np.array([d[1], -d[0]])
    at = lambda u, v: tuple(a + d * u * h + m * v)  # noqa: E731
    return at


def person(c, q, hip, neck, front_arm, back_arm, front_leg, back_leg, skull, tilt=0.0, shirt=RED, k=1.0, carry=None, feet=(0.0, 0.0), legs=GREY, sleeve=0.36, over=None):
    """A person from the side. Arms are (elbow, hand), legs (knee, ankle). `over` draws clothes before the front arm."""
    shoulder = (neck[0] - 0.012, neck[1] - 0.045)
    tube(c, q, [shoulder, *back_arm], 0.055, 0.036, "white", 0.8 * k)
    tube(c, q, [hip, *back_leg], 0.105, 0.052, SOFT, 0.8 * k)
    shoe(c, q, back_leg[-1], feet[1], k)
    if carry:
        carry()
    tube(c, q, [hip, *front_leg], 0.110, 0.055, legs, 0.9 * k)
    shoe(c, q, front_leg[-1], feet[0], k)
    h = lambda pts: q(sh.place(pts, skull, tilt, 0.155, True))  # noqa: E731
    face(c, h, 0.75 * k)
    c.polygon(h(HAIR), fill="ink", color="ink", width=0.6 * k)
    at = trunk_of(hip, neck)
    c.polygon(q(closed(at(-0.10, 0.055), at(0.30, 0.058), at(0.72, 0.075), at(0.97, 0.040), at(1.05, 0.0), at(0.96, -0.052), at(0.70, -0.072), at(0.30, -0.058), at(-0.10, -0.060), n=6)), fill=shirt,
              color="ink", width=0.9 * k)
    if over:
        over()
    p = sh.spline([shoulder, *front_arm], 10)
    c.polygon(q(sh.tube(p, np.linspace(0.062, 0.038, len(p)))), fill="white", color="ink", width=0.9 * k)
    cut = max(4, int(sleeve * len(p)))
    c.polygon(q(sh.tube(p[:cut], np.linspace(0.080, 0.066, cut))), fill=shirt, color="ink", width=0.9 * k)


# ------------------------------------------------------------------------------------------------ a body from the front
CHEST = [(-0.085, 1.16), (-0.085, 1.07), (-0.20, 1.015), (-0.335, 0.965), (-0.40, 0.85), (-0.425, 0.66), (-0.435, 0.52)]


def bust(c, q, k=1.0, fill="white"):
    """The outline of a head and a chest from the front, cut at the ribs, with no face."""
    half = sh.spline(CHEST, 8)
    out = np.vstack([half, (half * [-1, 1])[::-1]])
    c.polygon(q(out), fill=fill, color=None)
    for m in (1, -1):
        c.path(q(half * [m, 1]), color="ink", width=1.2 * k)
        line(c, *q([(m * 0.30, 0.78), (m * 0.285, 0.66), (m * 0.29, 0.52)]), width=0.8 * k)
        c.polygon(q(oval(m * 0.165, 1.31, 0.03, 0.05, 20)), fill=fill, color="ink", width=0.9 * k)
    c.polygon(q(closed((0, 1.54), (0.12, 1.49), (0.165, 1.35), (0.145, 1.21), (0.07, 1.115), (0, 1.10), (-0.07, 1.115), (-0.145, 1.21), (-0.165, 1.35), (-0.12, 1.49))), fill=fill, color="ink", width=1.2 * k)


BRAIN = closed((0, 1.485), (0.085, 1.455), (0.122, 1.375), (0.095, 1.315), (0.035, 1.30), (0, 1.265), (-0.035, 1.30), (-0.095, 1.315), (-0.122, 1.375), (-0.085, 1.455))


def snow(c, x, y, r, width=0.8, color="ink"):
    """A flake of snow with six arms."""
    for i in range(6):
        a = math.pi * i / 3 + math.pi / 6
        d = np.array([math.cos(a), math.sin(a)])
        n = np.array([-d[1], d[0]])
        o = np.array([x, y])
        c.path([o, o + r * d], color=color, width=width)
        for s in (1, -1):
            c.path([o + 0.58 * r * d, o + 0.86 * r * d + s * 0.26 * r * n], color=color, width=width)


def dial(c, x, y, r, needle, mark=0.0, gap=False, k=1.0):
    """A round dial. The angles are in degrees from the top, to the right; the mark is the set point."""
    c.circle((x, y), r, fill="white", color="ink", width=1.2 * k)

    def d(a):
        return np.array([math.sin(math.radians(a)), math.cos(math.radians(a))])
    o = np.array([x, y])
    if gap:
        c.polygon([o] + [o + 0.80 * r * d(a) for a in np.linspace(needle, mark, 24)], fill=RED, color=None)
    for a in range(-120, 121, 30):
        c.path([o + 0.84 * r * d(a), o + 0.95 * r * d(a)], color="ink", width=0.7 * k)
    c.polygon([o + 0.98 * r * d(mark), o + 1.28 * r * d(mark - 8), o + 1.28 * r * d(mark + 8)], fill="ink", color="ink", width=0.5)
    c.path([o - 0.14 * r * d(needle), o + 0.78 * r * d(needle)], color="accent", width=2.0 * k)
    c.circle((x, y), 0.07 * r, fill="ink", color=None)


def house_door(c, x, y, s, k=1.0):
    """The sign of a way out: a door that stands open. (x, y) is the middle of its foot, s its height."""
    q = put(x, y, s)
    c.polygon(q([(-0.30, 0), (0.30, 0), (0.30, 1), (-0.30, 1)]), fill="white", color="ink", width=1.0 * k)
    c.polygon(q([(-0.30, 0), (0.12, -0.12), (0.12, 0.90), (-0.30, 1)]), fill=PALE, color="ink", width=1.0 * k)
    c.circle(tuple(q([(0.04, 0.40)])[0]), 0.035 * s, fill="ink", color=None)


def broad(c, pts, wide, fill=RED, width=0.8, tip=1.0):
    """A broad arrow along a smooth line; `wide` is its width in inches and the tip is added at the end."""
    p = sh.spline(list(pts), 14)
    d = p[-1] - p[-2]
    d = d / np.hypot(*d)
    n = np.array([-d[1], d[0]])
    t = sh.tube(p, np.full(len(p), wide))
    c.polygon(t, fill=fill, color="ink", width=width)
    h = max(0.10, 0.62 * wide) * tip
    b = max(0.075, 0.82 * wide)
    c.polygon([p[-1] + b * n, p[-1] + h * d, p[-1] - b * n], fill=fill, color="ink", width=width)
