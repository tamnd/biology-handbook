"""Shared shapes of E4, Chapter 9: stalks, sporangia, spores, trunks and small icons.

Each shape is drawn from the measurements and descriptions named in the programs; no picture was traced."""
import math
import random

from bhb.figlib import tint

GREEN = "plastid"


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def smooth(pts, n=10):
    """A smooth line through pts (Catmull and Rom)."""
    p = [pts[0], *pts, pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                                    + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def outline(line, w0, w1):
    """The outline of a stalk along line with width w0 at the start and w1 at the end."""
    n = len(line)
    left, right = [], []
    for i, (x, y) in enumerate(line):
        a, b = line[max(0, i - 1)], line[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        h = (w0 + (w1 - w0) * i / (n - 1)) / 2
        left.append((x - dy / d * h, y + dx / d * h))
        right.append((x + dy / d * h, y - dx / d * h))
    return left + right[::-1]


def stalk(c, pts, w0, w1, color=GREEN, k=0.55, width=0.7, dash="solid", fill=True):
    ln = smooth(pts)
    c.polygon(outline(ln, w0, w1), fill=tint(color, k) if fill else "white", color=color, width=width, dash=dash)
    return ln


class Stems:
    """Stalks that join without a seam: all edges first, then all fills on top."""

    def __init__(self, c, color=GREEN, k=0.55, width=0.7):
        self.c, self.color, self.k, self.width, self.parts = c, color, k, width, []

    def add(self, pts, w0, w1):
        ln = smooth(pts)
        self.parts.append(outline(ln, w0, w1))
        return ln

    def fork(self, x, y, ang, length, wid, levels, spread=24, rng=None, tip=None, shrink=0.8):
        rng = rng or random.Random(1)
        a = math.radians(ang)
        q = (x + length * math.cos(a), y + length * math.sin(a))
        bend = rng.uniform(-0.05, 0.05) * length
        m = ((x + q[0]) / 2 - bend * math.sin(a), (y + q[1]) / 2 + bend * math.cos(a))
        self.add([(x, y), m, q], wid, wid * 0.9)
        self.c_round(q, wid * 0.45)
        if levels:
            for s in (1, -1):
                self.fork(*q, ang + s * spread + rng.uniform(-5, 5), length * shrink * rng.uniform(0.9, 1.1), wid * 0.9,
                          levels - 1, spread, rng, tip, shrink)
        elif tip:
            tip(q, ang)

    def c_round(self, p, r):
        self.parts.append([(p[0] + r * math.cos(t * math.pi / 12), p[1] + r * math.sin(t * math.pi / 12)) for t in range(24)])

    def draw(self):
        for q in self.parts:
            self.c.polygon(q, fill=self.color, color=self.color, width=self.width * 2)
        for q in self.parts:
            self.c.polygon(q, fill=tint(self.color, self.k), color=None, width=0)
        self.parts = []


def ell(c, p, a, b, ang=0.0, **kw):
    """An ellipse with half axes a (along ang, in degrees) and b."""
    r = math.radians(ang)
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        x, y = a * math.cos(t), b * math.sin(t)
        pts.append((p[0] + x * math.cos(r) - y * math.sin(r), p[1] + x * math.sin(r) + y * math.cos(r)))
    c.polygon(pts, **kw)


def bar(c, x, y, length, label, pos="below"):
    c.segment((x, y), (x + length, y), color="ink", width=1.6)
    c.text((x + length / 2, y), label, pos=pos)


def spore(c, x, y, r, ray=True, color="membrane", k=0.55, width=0.9):
    c.circle((x, y), r, color=color, width=width, fill=tint(color, k))
    if ray:
        for a in (90, 210, 330):
            t = math.radians(a)
            c.segment((x, y), (x + 0.66 * r * math.cos(t), y + 0.66 * r * math.sin(t)), color=color, width=width * 1.3)


def tetrad(c, x, y, r, color="membrane", k=0.55, width=0.9):
    """Four round spores that touch: three below and one on top of them, seen from above."""
    d = r * 2 / math.sqrt(3)
    for a in (90, 210, 330):
        t = math.radians(a)
        c.circle((x + d * math.cos(t), y + d * math.sin(t)), r, color=color, width=width, fill=tint(color, k))
    c.circle((x, y), r, color=color, width=width, fill=tint(color, k - 0.2))


def cooksonia_tip(c, p, ang, s, dash="solid", color=GREEN, k=0.3, width=0.8, fill=True):
    """A lens-shaped sporangium of width s on a stalk that widens below it."""
    r = math.radians(ang - 90)
    loc = [(-0.10, -0.55), (-0.18, -0.25), (-0.42, 0.0), (-0.50, 0.14), (-0.38, 0.30), (0, 0.38), (0.38, 0.30),
           (0.50, 0.14), (0.42, 0.0), (0.18, -0.25), (0.10, -0.55)]
    pts = [(p[0] + s * (a * math.cos(r) - b * math.sin(r)), p[1] + s * (a * math.sin(r) + b * math.cos(r))) for a, b in loc]
    c.spline(pts, color=color, width=width, closed=True, fill=tint(color, k) if fill else "white", dash=dash)


def arbuscule(c, x, y, ang, length, levels, wid, color="rna", rng=None):
    """The small tree of a fungus in a plant cell: a trunk that forks again and again."""
    rng = rng or random.Random(4)
    a = math.radians(ang)
    q = (x + length * math.cos(a), y + length * math.sin(a))
    c.segment((x, y), q, color=color, width=wid)
    if levels:
        for s in (1, -1):
            arbuscule(c, *q, ang + s * rng.uniform(22, 38), length * rng.uniform(0.66, 0.84), levels - 1,
                      max(0.5, wid * 0.72), color, rng)


def frond_tree(c, x, y, h, trunk, fronds=11, reach=0.30, color=GREEN, rng=None, width=0.6, base=1.8, twig=0.055, bark="membrane"):
    """A trunk with a crown of divided branches, as in Calamophyton and Wattieza."""
    rng = rng or random.Random(3)
    top = y + h
    c.polygon([(x - base * trunk / 2, y), (x - trunk * 0.55, y + 0.09 * h), (x - trunk * 0.42, top), (x + trunk * 0.42, top),
               (x + trunk * 0.55, y + 0.09 * h), (x + base * trunk / 2, y)], fill=tint(bark, 0.55), color=bark, width=width)
    for i in range(fronds):
        a = 175 - 170 * i / (fronds - 1) + rng.uniform(-5, 5)
        t = math.radians(a)
        L = reach * h * rng.uniform(0.85, 1.1)
        drop = 0.30 * L * abs(math.cos(t))
        p0 = (x, top - 0.03 * h * rng.random())
        p1 = (x + 0.55 * L * math.cos(t), top + 0.62 * L * math.sin(t))
        p2 = (x + L * math.cos(t), top + 0.80 * L * math.sin(t) - drop)
        ln = smooth([p0, p1, p2], 8)
        c.path(ln, color=color, width=width * 1.3)
        for j in range(5, len(ln), 2):
            for s in (1, -1):
                b = t + s * 0.9
                c.segment(ln[j], (ln[j][0] + twig * h * math.cos(b), ln[j][1] + twig * h * math.sin(b)), color=color, width=width)
