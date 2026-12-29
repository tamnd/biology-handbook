"""Helpers shared by the figures of F5, Chapter 3, "Rates of change". Each canvas is measured in inches."""

import math

from bhb.figlib import tint

CODE = "F5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


class Plot:
    """A graph in the rectangle x0..x1, y0..y1 (inches) with its axes in the units of the data. All data go through
    `at`, and nothing is scaled by hand."""

    def __init__(self, c, box, xr, yr, log=False):
        self.c, self.box, self.xr, self.yr, self.log = c, box, xr, yr, log

    def at(self, x, y):
        x0, x1, y0, y1 = self.box
        a, b = self.yr
        v = (math.log(y / a) / math.log(b / a)) if self.log else (y - a) / (b - a)
        return x0 + (x1 - x0) * (x - self.xr[0]) / (self.xr[1] - self.xr[0]), y0 + (y1 - y0) * v

    def frame(self, xticks=(), yticks=(), xname="", yname="", yshift=0.0):
        c, (x0, x1, y0, y1) = self.c, self.box
        c.path([(x0, y0), (x1 + 0.08, y0)], width=0.6, arrow="->")
        c.path([(x0, y0), (x0, y1 + 0.1)], width=0.6, arrow="->")
        for x in xticks:
            p = self.at(x, self.yr[0])
            c.tick(p, (0, 1))
            c.label(p, f"{x:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
        for y in yticks:
            p = self.at(self.xr[0], y)
            c.tick(p, (1, 0))
            c.label(p, f"{y:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
        if xname:
            c.text(((x0 + x1) / 2, y0 - (0.34 if xticks else 0.14)), "\\strut " + xname)
        if yname:
            c.text((x0 - 0.08 + yshift, y1 + 0.24), "\\strut " + yname, pos="right", gap=0)

    def draw(self, f, a, b, n=160, **kw):
        kw.setdefault("color", "ink")
        kw.setdefault("width", 1.3)
        self.c.path([self.at(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)], **kw)

    def level(self, y, a=None, b=None, **kw):
        kw.setdefault("color", "muted")
        kw.setdefault("width", 0.9)
        kw.setdefault("dash", "dashed")
        self.c.path([self.at(self.xr[0] if a is None else a, y), self.at(self.xr[1] if b is None else b, y)], **kw)


def egret(c, x, y, h, face=1, width=0.9):
    """A little egret that stands on (x, y), h inches high, with its bill to the right (face=1) or to the left."""
    def p(a, b):
        return x + face * h * a, y + h * b

    c.path([p(0.02, 0), p(0.035, 0.2), p(0.0, 0.46)], width=width)
    c.path([p(-0.09, 0), p(-0.06, 0.2), p(-0.07, 0.46)], width=width)
    c.polygon([p(0.215, 0.982), p(0.44, 0.93), p(0.215, 0.938)], width=0.5, fill="muted")
    body = [(-0.40, 0.40), (-0.24, 0.54), (-0.06, 0.62), (0.05, 0.665), (0.09, 0.73), (0.065, 0.81), (0.065, 0.90),
            (0.11, 0.97), (0.175, 0.995), (0.23, 0.97), (0.215, 0.935), (0.155, 0.915), (0.135, 0.87), (0.15, 0.80),
            (0.19, 0.72), (0.2, 0.63), (0.165, 0.53), (0.05, 0.45), (-0.14, 0.41)]
    c.spline([p(*q) for q in body], width=width, closed=True, fill="white")
    c.spline([p(-0.34, 0.425), p(-0.16, 0.49), p(0.0, 0.52), p(0.06, 0.58)], width=0.6 * width)
    c.point(p(0.178, 0.962), r=max(0.45, 1.1 * h))


def flow_box(c, x0, y0, x1, y1, name=""):
    """The box of a state variable."""
    c.rounded_rect(x0, y0, x1, y1, 0.09, width=1.1, fill=tint("ink", 0.94))
    if name:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), "\\strut " + name)


def influence(c, p, q, lift, sign="+", side=1):
    """A dashed arrow with its sign: from p up by `lift` and down to q."""
    n = 40
    mx, my = (p[0] + q[0]) / 2, max(p[1], q[1]) + 2 * lift - abs(p[1] - q[1]) / 2
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * mx + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * my + t * t * q[1]) for t in (i / n for i in range(n + 1))]
    c.path(pts, color="muted", width=0.9, dash="dashed", arrow="->")
    top = max(pts, key=lambda z: z[1])
    c.label((top[0], top[1]), sign, pos="above")


def cup(c, x, y, s, steam=True, handle=1):
    """A cup on its saucer; (x, y) is the middle of the foot, s is the width of the rim in inches."""
    def oval(cx, cy, a, b, t0=0, t1=360, n=60):
        return [(cx + a * math.cos(math.radians(t0 + (t1 - t0) * i / n)),
                 cy + b * math.sin(math.radians(t0 + (t1 - t0) * i / n))) for i in range(n + 1)]

    top = y + 0.66 * s
    c.path(oval(x, y + 0.02 * s, 0.82 * s, 0.13 * s), width=0.9, fill=tint("ink", 0.95), closed=True)
    c.path(oval(x, y + 0.04 * s, 0.42 * s, 0.06 * s), color="muted", width=0.5, closed=True)
    c.spline([(x + handle * 0.46 * s, top - 0.1 * s), (x + handle * 0.72 * s, top - 0.12 * s),
              (x + handle * 0.72 * s, top - 0.36 * s), (x + handle * 0.36 * s, top - 0.46 * s)], width=2.6)
    c.spline([(x + handle * 0.46 * s, top - 0.1 * s), (x + handle * 0.72 * s, top - 0.12 * s),
              (x + handle * 0.72 * s, top - 0.36 * s), (x + handle * 0.36 * s, top - 0.46 * s)], color="white", width=1.1)
    drop = top - y - 0.05 * s
    side = [(x - s * (0.22 + 0.28 * (1 - (i / 14) ** 2.4) ** 0.8), top - drop * i / 14) for i in range(15)]
    foot = oval(x, y + 0.05 * s, 0.22 * s, 0.035 * s, 180, 360, 12)
    other = [(2 * x - a, b) for a, b in reversed(side)]
    c.path(side + foot + other, width=1.0, fill="white", closed=True)
    c.path(oval(x, top, 0.5 * s, 0.1 * s), width=1.0, fill="white", closed=True)
    c.path(oval(x, top - 0.025 * s, 0.42 * s, 0.065 * s), width=0.5, fill=tint("ink", 0.35), closed=True)
    if steam:
        for d in (-0.2, 0.05, 0.28):
            c.spline([(x + d * s, top + 0.17 * s), (x + (d + 0.07) * s, top + 0.29 * s), (x + (d - 0.03) * s, top + 0.42 * s),
                      (x + (d + 0.05) * s, top + 0.54 * s)], color="muted", width=0.7)
