"""Helpers of the figures of F7, Chapter 5, "Spinning". One unit of a drawing is one inch on the page.

Water is pale blue, muddy or sugar water is brown, a pellet is dark brown. A blue particle and an orange one differ in density."""

import math

import numpy as np
from bhb.figlib import BACK, Canvas, tint  # noqa: F401

CODE = "F7"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.62)
WATER = "#DDEEF8"
MUD = "#8A6138"
SILT = "#A98255"
SAND = "#DCC28E"
TEA = "#D9B98F"
GLASS = "#5E6B7A"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law"."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def scatter(rng, n, inside, gap, box, tries=9000):
    """n points of a box that lie inside a region and keep a distance from each other."""
    got = []
    for _ in range(tries):
        p = (rng.uniform(box[0], box[1]), rng.uniform(box[2], box[3]))
        if inside(*p) and all(math.hypot(p[0] - q[0], p[1] - q[1]) > gap for q in got):
            got.append(p)
            if len(got) == n:
                break
    return got


class Tube:
    """A tube with a pointed end that stands upright; (x, y) is the point, w its width and h its height."""

    def __init__(self, x, y, w, h, cone=0.36, round_=False):
        self.x, self.y, self.w, self.h, self.round_ = x, y, w, h, round_
        self.cone = w / 2 if round_ else cone * h

    def half(self, v):
        """Half of the width at the height v above the end."""
        if v >= self.cone:
            return self.w / 2
        if self.round_:
            return math.sqrt(max(self.w**2 / 4 - (self.w / 2 - v) ** 2, 0))
        return self.w / 2 * (0.16 + 0.84 * v / self.cone)

    def side(self, a, b, sign):
        vs = np.concatenate([np.linspace(a, min(max(self.cone, a), b), 14), [b]])
        return [(self.x + sign * self.half(v), self.y + v) for v in vs]

    def fill(self, c, a, b, color):
        """Colour the liquid between two heights."""
        c.polygon(self.side(a, b, -1) + self.side(a, b, 1)[::-1], fill=color, color=None, width=0)

    def holds(self, px, py, rim=0.03):
        v = py - self.y
        return v > rim and abs(px - self.x) < self.half(v) - rim

    def draw(self, c, width=1.1, color=GLASS, lid=False):
        c.polyline(self.side(0, self.h, -1)[::-1] + self.side(0, self.h, 1), color=color, width=width)
        if lid:
            c.rounded_rect(self.x - self.w / 2 - 0.04, self.y + self.h - 0.02, self.x + self.w / 2 + 0.04, self.y + self.h + 0.12, 0.03, fill=SHADE, color=color, width=width)
        else:
            c.segment((self.x - self.w / 2 - 0.03, self.y + self.h), (self.x + self.w / 2 + 0.03, self.y + self.h), color=color, width=width + 0.5)


def spun(c, x, y, w, h, pellet, liquid=WATER, lump=MUD, level=0.86, **kw):
    """A tube after a spin: a lump up to the share `pellet` of its height, and clear liquid above it."""
    t = Tube(x, y, w, h, **kw)
    t.fill(c, 0, level * h, liquid)
    if pellet:
        t.fill(c, 0, pellet * h, lump)
    t.draw(c)
    return t


def lump(rng, x, y, r, n=9, rough=0.22):
    """The outline of a grain of sand."""
    a = np.linspace(0, 2 * math.pi, n, endpoint=False) + rng.uniform(0, 1)
    rr = r * (1 + rng.uniform(-rough, rough, n))
    return np.stack([x + rr * np.cos(a), y + rr * np.sin(a)], axis=1)


def bean(x, y, long, wide, turn, n=20):
    """The outline of a mitochondrion: a rod with round ends."""
    a = math.radians(turn)
    pts = []
    for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
        u, v = (long - wide) / 2 * np.sign(math.cos(t)) + wide / 2 * math.cos(t), wide / 2 * math.sin(t)
        pts.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    return pts
