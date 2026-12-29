"""Helpers shared by the figures of F5, Chapter 7, "Switches".

The model of the chapter: dx/dt = s + k x^2/(100^2 + x^2) - 0.5 x, with x in copies in the cell, t in hours and s in
copies per hour. The numbers are made up. The unit of each canvas is one inch: `Plot` maps the units of the data to it.
"""

import math

from bhb.figlib import tint

CODE = "F5"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
HALF, G = 100.0, 0.5       # the half point in copies, the loss for each copy per hour
STRONG, WEAK = 125.0, 95.0  # the ceilings of the two loops, copies per hour


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def making(x: float, k: float) -> float:
    return k * x * x / (HALF * HALF + x * x)


def signal(x: float, k: float) -> float:
    """The signal at which the cell rests at x copies."""
    return G * x - making(x, k)


def turns(k: float) -> tuple[float, float]:
    """The copies at the two turns of the folded curve: the largest signal below x = 60 and the smallest above it."""
    xs = [i / 100 for i in range(20001)]
    up = max((x for x in xs if x <= 57), key=lambda x: signal(x, k))
    down = min((x for x in xs if x >= 57), key=lambda x: signal(x, k))
    return up, down


def rests(s: float, k: float) -> list[float]:
    """The copies at which the cell rests with the signal s, from small to large."""
    out, a = [], 0.0
    while a < 400:
        b = a + 0.05
        fa, fb = signal(a, k) - s, signal(b, k) - s
        if fa == 0 or fa * fb < 0:
            out.append(a + 0.05 * abs(fa) / (abs(fa) + abs(fb)))
        a = b
    return out


class Plot:
    """A plot with its lower left corner at (px, py) inches and the size (wd, ht) inches, for the data x0..x1, y0..y1."""

    def __init__(self, c, px, py, wd, ht, x0, x1, y0, y1, log=False):
        self.c, self.px, self.py, self.wd, self.ht = c, px, py, wd, ht
        self.x0, self.x1, self.y0, self.y1, self.log = x0, x1, y0, y1, log

    def x(self, v):
        if self.log:
            return self.px + self.wd * math.log(v / self.x0) / math.log(self.x1 / self.x0)
        return self.px + self.wd * (v - self.x0) / (self.x1 - self.x0)

    def y(self, v):
        return self.py + self.ht * (v - self.y0) / (self.y1 - self.y0)

    def p(self, a, b):
        return (self.x(a), self.y(b))

    def line(self, pts, **kw):
        return self.c.path([self.p(a, b) for a, b in pts], **kw)

    def axes(self, xticks=(), yticks=(), xlabel="", ylabel="", xfmt=str, yfmt=str, xgap=0.36, at=None):
        """The two axes from the lower left corner. xlabel stands under the axis, ylabel over it."""
        c, e = self.c, 0.1
        c.segment((self.px, self.py), (self.px + self.wd + e, self.py), color="ink", width=0.5, arrow="->")
        ax = self.px if at is None else self.x(at)
        c.segment((ax, self.py), (ax, self.py + self.ht + e), color="ink", width=0.5, arrow="->")
        for v in xticks:
            c.tick((self.x(v), self.py), (0, 1))
            c.text((self.x(v), self.py - 0.13), "\\strut " + xfmt(v), pos="center", tick=True)
        for v in yticks:
            c.tick((ax, self.y(v)), (1, 0))
            c.text((ax - 0.06, self.y(v)), "\\strut " + yfmt(v), pos="left", tick=True, gap=0)
        if xlabel:
            c.text((self.px + self.wd / 2, self.py - xgap), "\\strut " + xlabel, pos="center")
        if ylabel:
            c.text((self.px - 0.02, self.py + self.ht + 0.24), "\\strut " + ylabel, pos="right", gap=0)


def folded(pl, k, top=160.0, **kw):
    """The states of rest against the signal: the two stable branches solid, the part between them dashed."""
    up, down = turns(k)
    color = kw.get("color", "accent")
    width = kw.get("width", 1.2)

    def part(a, b, **q):
        pts = [(signal(a + (b - a) * i / 120, k), a + (b - a) * i / 120) for i in range(121)]
        pts = [p for p in pts if pl.x0 <= p[0] <= pl.x1]
        pl.line(pts, color=color, width=width, **q)

    part(0, up)
    part(up, down, dash="dashed")
    part(down, top)
    return up, down


def rod(c, x, y, full, l=0.24, h=0.12):
    """A bacterium from the side: a capsule, filled when it is on."""
    c.rounded_rect(x - l / 2, y - h / 2, x + l / 2, y + h / 2, h / 2, color="accent" if full else "ink", width=0.8,
                   fill=tint("accent", 0.25) if full else "white")


def box(c, x, y, wd, ht, words):
    """A state variable: a rounded box with its name in one or two lines."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.08, color="ink", width=0.9, fill="white")
    lines(c, x, y, words)


def lines(c, x, y, words, color="ink", step=0.16, pos="center"):
    for i, t in enumerate(words):
        c.text((x, y + step * ((len(words) - 1) / 2 - i)), "\\strut " + t, pos=pos, color=color,
               **({"gap": 0} if pos != "center" else {}))


def influence(c, p, q, sign, off, color="ink"):
    """An influence: a dashed arrow with its sign beside the middle, `off` inches from it."""
    c.segment(p, q, color=color, width=0.9, dash="dashed", arrow="->")
    c.label(((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1]), sign, pos="center")


def egg(c, x, y, r, ripe):
    """The egg of the clawed frog from the side: the dark half above and the pale half below; ripe: a pale spot."""
    c.circle((x, y), r, fill=tint("ink", 0.92), color="ink", width=0.7)
    a = [math.radians(t) for t in range(0, 181, 6)]
    c.path([(x + r * math.cos(t), y + r * math.sin(t)) for t in a], closed=True, color="ink", width=0.5,
           fill=tint("ink", 0.35))
    if ripe:
        c.circle((x, y + 0.72 * r), 0.2 * r, fill="white", color="ink", width=0.4)
