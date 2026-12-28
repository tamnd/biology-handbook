"""Helpers shared by the figures of E1, Chapter 2, "The idea of Darwin and Wallace"."""

import math
import random

from bhb.figlib import physics as ph

CODE = "E1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
RED = "accent"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step, color="mutedtext", size="footnotesize"):
    """Lines of text, one below the other, centred on (x, y)."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos="center", size=size, color=color)


def box(c, x, y, wd, ht, lines, step, color="muted", fill="white", ink="ink", width=1.0):
    """A box centred on (x, y) with lines of text in it."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.12, color=color, fill=fill, width=width)
    words(c, x, y, lines, step, color=ink)


def frame(c, x0, x1, y0, y1, x=None, y=None, drop=0.3, lift=0.13, **kw):
    """The frame of a plot with its names in words: x below the axis, in the middle, and y above the axis. `drop` and
    `lift` are shares of the height of the plot."""
    ph.plot_frame(c, x0, x1, y0, y1, x=None, y=None, **kw)
    if x:
        c.text(((x0 + x1) / 2, y0 - drop * (y1 - y0)), "\\strut " + x, pos="center", size="footnotesize")
    if y:
        c.text((x0, y1 + lift * (y1 - y0)), "\\strut " + y, pos="right", size="footnotesize")


def bar(c, x, y0, y1, width, fill="accent", edge="ink"):
    """A vertical bar from y0 to y1, centred on x."""
    c.polygon([(x - width / 2, y0), (x + width / 2, y0), (x + width / 2, y1), (x - width / 2, y1)],
              fill=fill, color=edge, width=0.8)


class Pen:
    """Draws in the units of one animal: the origin at (x, y) and the scale s."""

    def __init__(self, c, x, y, s):
        self.c, self.x, self.y, self.s = c, x, y, s

    def at(self, p):
        return (self.x + self.s * p[0], self.y + self.s * p[1])

    def shape(self, pts, fill="white", color="ink", width=1.0):
        self.c.spline([self.at(p) for p in pts], color=color, width=width, closed=True, fill=fill)

    def poly(self, pts, fill="white", color="ink", width=0.9):
        self.c.polygon([self.at(p) for p in pts], fill=fill, color=color, width=width)

    def line(self, p, q, color="ink", width=0.9):
        self.c.segment(self.at(p), self.at(q), color=color, width=width)

    def curve(self, pts, color="ink", width=0.9):
        self.c.spline([self.at(p) for p in pts], color=color, width=width)

    def dot(self, p, r, fill="ink", color="ink", width=0.8):
        self.c.circle(self.at(p), r * self.s, color=color, width=width, fill=fill)


BODY = [(-1.0, 0.05), (-0.5, 0.38), (0.05, 0.56), (0.38, 0.8), (0.52, 1.05), (0.72, 1.15), (0.9, 1.04), (0.92, 0.88),
        (0.8, 0.72), (0.8, 0.42), (0.68, 0.08), (0.35, -0.2), (-0.3, -0.2), (-0.8, -0.1)]
WING = [(0.3, 0.42), (-0.1, 0.4), (-0.8, 0.1), (-1.38, -0.2), (-0.7, -0.12), (0.0, -0.08), (0.32, 0.12)]


def legs(p, y0, y1, xs=(0.12, 0.3)):
    for x in xs:
        p.line((x, y0), (x, y1), width=1.2)
        p.line((x - 0.08, y1), (x + 0.16, y1), width=1.2)


def rock_pigeon(c, x, y, s, fill="white", bars=True, carrier=False):
    """A pigeon from the side, facing right. `bars` draws the two dark bars of the wing."""
    p = Pen(c, x, y, s)
    legs(p, -0.18, -0.62)
    p.poly([(-0.85, 0.14), (-1.85, -0.16), (-1.82, -0.42), (-0.8, -0.1)], fill=fill)
    if bars:
        p.poly([(-1.64, -0.1), (-1.85, -0.16), (-1.82, -0.42), (-1.6, -0.34)], fill="ink")
    if carrier:
        p.poly([(0.86, 1.02), (0.86, 0.88), (1.55, 0.86), (1.55, 0.93)], fill="white")
        p.dot((1.0, 1.05), 0.12, fill="light")
        p.dot((1.0, 0.86), 0.09, fill="light")
    else:
        p.poly([(0.87, 1.0), (0.9, 0.87), (1.16, 0.88)], fill="muted")
    p.shape(BODY, fill=fill)
    p.shape(WING, fill="white" if fill == "white" else fill)
    if bars:
        p.curve([(-0.28, 0.32), (-0.3, 0.1), (-0.4, -0.08)], width=2.6)
        p.curve([(-0.56, 0.2), (-0.62, 0.04), (-0.72, -0.1)], width=2.6)
    if carrier:
        p.dot((0.74, 0.98), 0.11, fill="light")
    p.dot((0.74, 0.98), 0.045)


def fantail(c, x, y, s):
    """A fantail: an upright fan of many tail feathers behind a small body with the head drawn back."""
    p = Pen(c, x, y, s)
    legs(p, -0.18, -0.62)
    n, a0, a1, r = 17, 52, 208, 1.35
    ox, oy = -0.45, 0.12
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * (k + 0.5) / n)
        d = math.radians((a1 - a0) / n / 2 * 1.12)
        rim = [(ox + r * f * math.cos(a + e), oy + r * f * math.sin(a + e))
               for e, f in ((-d, 0.95), (-d / 2, 1.0), (0, 1.02), (d / 2, 1.0), (d, 0.95))]
        p.poly([(ox, oy), *rim], width=0.7)
    p.shape([(-0.6, 0.0), (-0.3, 0.42), (0.1, 0.52), (0.16, 0.8), (0.1, 1.02), (0.24, 1.16), (0.42, 1.06),
             (0.46, 0.92), (0.44, 0.8), (0.66, 0.6), (0.74, 0.3), (0.55, -0.05), (0.1, -0.22), (-0.4, -0.18)])
    p.poly([(0.42, 1.04), (0.45, 0.92), (0.68, 0.94)], fill="muted")
    p.curve([(0.32, 0.36), (-0.1, 0.32), (-0.5, 0.02), (-0.1, -0.06), (0.26, 0.06)])
    p.dot((0.28, 1.0), 0.045)


def pouter(c, x, y, s):
    """A pouter: a tall upright bird with a large round crop."""
    p = Pen(c, x, y, s)
    legs(p, -0.18, -0.9, xs=(0.02, 0.2))
    p.poly([(-0.48, 0.1), (-1.1, -0.62), (-0.86, -0.74), (-0.28, -0.12)])
    p.shape([(-0.55, 0.05), (-0.3, 0.6), (-0.05, 1.05), (0.02, 1.45), (0.2, 1.66), (0.4, 1.6), (0.46, 1.44),
             (0.72, 1.34), (0.95, 1.05), (0.88, 0.68), (0.56, 0.4), (0.42, 0.1), (0.2, -0.2), (-0.25, -0.2)])
    p.curve([(0.18, 1.28), (0.16, 1.0), (0.26, 0.7), (0.5, 0.45)], color="muted")
    p.shape([(0.05, 0.62), (-0.2, 0.55), (-0.62, -0.1), (-0.78, -0.45), (-0.3, -0.12), (0.1, 0.15)])
    p.poly([(0.42, 1.6), (0.46, 1.48), (0.7, 1.52)], fill="muted")
    p.dot((0.27, 1.51), 0.045)


def tumbler(c, x, y, s):
    """A short-faced tumbler: small and round, with a high round head and a tiny beak."""
    p = Pen(c, x, y, s)
    legs(p, -0.16, -0.42)
    p.poly([(-0.55, 0.12), (-1.2, -0.12), (-1.16, -0.32), (-0.5, -0.08)])
    p.shape([(-0.62, 0.05), (-0.25, 0.4), (0.08, 0.6), (0.14, 0.88), (0.36, 1.08), (0.6, 0.98), (0.66, 0.78),
             (0.6, 0.6), (0.7, 0.34), (0.55, 0.0), (0.2, -0.2), (-0.35, -0.16)])
    p.poly([(0.64, 0.84), (0.65, 0.75), (0.76, 0.78)], fill="muted")
    p.shape([(0.28, 0.36), (0.0, 0.36), (-0.5, 0.06), (-0.9, -0.12), (-0.4, -0.1), (0.05, -0.04), (0.28, 0.12)])
    p.dot((0.46, 0.84), 0.05)


def giraffe(c, x, y, s, neck=1.0, fill="white"):
    """A plain giraffe from the side, facing right, with its feet at (x, y). `neck` is the length of the neck."""
    p = Pen(c, x, y, s)
    for lx in (-0.36, -0.24, 0.2, 0.32):
        p.line((lx, 0), (lx, 0.75), width=1.3)
    p.line((-0.44, 1.0), (-0.54, 0.62), width=0.9)
    dx, dy = 0.34 * neck, 0.94 * neck
    p.poly([(-0.44, 0.72), (0.4, 0.7), (0.46, 1.0), (0.42 + dx, 1.1 + dy), (0.26 + dx, 1.14 + dy), (0.12, 1.16),
            (-0.44, 1.05)], fill=fill, width=1.0)
    hx, hy = 0.32 + dx, 1.12 + dy
    p.poly([(hx - 0.1, hy + 0.1), (hx + 0.12, hy + 0.12), (hx + 0.42, hy - 0.08), (hx + 0.36, hy - 0.2),
            (hx - 0.02, hy - 0.12)], fill=fill, width=1.0)
    p.line((hx, hy + 0.1), (hx - 0.03, hy + 0.27), width=1.0)


def maize(c, x, y, s, shade="white"):
    """An ear of maize, upright, with its middle at (x, y)."""
    p = Pen(c, x, y, s)
    p.shape([(0, 0.62), (0.2, 0.35), (0.24, -0.1), (0.16, -0.5), (-0.16, -0.5), (-0.24, -0.1), (-0.2, 0.35)], fill=shade)
    for k in range(5):
        yy = -0.36 + 0.18 * k
        for xx in (-0.09, 0.0, 0.09):
            p.dot((xx, yy), 0.028)
    p.line((-0.12, -0.48), (-0.34, -0.2), color="muted")
    p.line((0.12, -0.48), (0.34, -0.2), color="muted")


def play(version, seed, rounds=10):
    """The game of lab:e1-02-paper-slips. Returns the mean of the bag after each round, the start included.

    A: all rules. B: no variation. C: no inheritance. D: no link between the number and survival."""
    r = random.Random(seed)
    bag = [5] * 20 if version == "B" else [k for k in (3, 4, 5, 6, 7) for _ in range(4)]
    means = [sum(bag) / 20]
    for _ in range(rounds):
        r.shuffle(bag)
        new = []
        for i in range(0, 20, 2):
            a, b = bag[i], bag[i + 1]
            parent = r.choice((a, b)) if version == "D" or a == b else max(a, b)
            for _ in range(2):
                if version == "B":
                    new.append(parent)
                elif version == "C":
                    die = 6
                    while die == 6:
                        die = r.randint(1, 6)
                    new.append(die + 2)
                else:
                    die = r.randint(1, 6)
                    new.append(parent - 1 if die == 1 else parent + 1 if die == 6 else parent)
        bag = new
        means.append(sum(bag) / 20)
    return means
