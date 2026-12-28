"""Helpers shared by the figures of L5, Chapter 1, "Going out".

Every canvas is drawn in inches, so a length in a program is a length on paper. A living thing is drawn once in its own units,
about one unit long, and placed with a `Pen`. Several animals come from the helpers of A1, Chapter 16, and the sparrow from
those of L5, Chapter 2."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches

BROWN = "membrane"         # bark, soil, brown animals
GREEN = "plastid"          # leaves
BLUE = "water"             # sky, water, clear wings
RED = "rna"                # red and soft parts
PLUM = "signal"            # flowers
TILE = "rna"
SKIN = tint("membrane", 0.62)
PAPER = tint("membrane", 0.93)

def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)

def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        if one:
            c.text((x, y - LINE * k), "\\strut " + one, **kw)

def ellipse(a, b, n=30, x=0.0, y=0.0):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)

def both(half):
    """A closed outline from its upper half, mirrored at the x axis."""
    return list(half) + [(p, -q) for p, q in reversed(half) if abs(q) > 1e-9]

class Pen:
    """A pen for one thing: it puts points in the units of the thing onto the canvas."""

    def __init__(self, c, x, y, s, angle=0.0, mirror=False):
        self.c, self.x, self.y, self.s, self.angle, self.mirror = c, x, y, s, angle, mirror

    def put(self, pts):
        return sh.place(np.asarray(pts, dtype=float), (self.x, self.y), self.angle, self.s, self.mirror)

    def poly(self, pts, fill=None, color="ink", width=0.6):
        self.c.polygon(self.put(pts), fill=fill, color=color, width=width)

    def blob(self, pts, fill=None, color="ink", width=0.6):
        self.c.spline(self.put(pts), closed=True, fill=fill, color=color, width=width)

    def line(self, pts, color="ink", width=0.6):
        self.c.path(self.put(pts), color=color, width=width)

    def disc(self, x, y, r, fill="ink", color=None, width=0.5, n=14):
        self.c.polygon(self.put(ellipse(r, r, n=n, x=x, y=y)), fill=fill, color=color, width=width)

    def legs(self, xs, reach=0.34, back=0.1, start=0.05, width=0.6):
        for q in xs:
            for m in (-1, 1):
                lean = back if q < 0 else -back
                self.line([(q, m * start), (q - lean * 0.6, m * reach * 0.62), (q - lean * 1.6, m * reach)], width=width)

def moth(c, x, y, s, angle=0.0, colour=BROWN, light=0.35):
    """A small moth at rest with narrow folded wings."""
    p = Pen(c, x, y, s, angle)
    for m in (-1, 1):
        p.line([(0.4, 0.04 * m), (0.3, 0.16 * m), (0.05, 0.27 * m)], width=0.5)
    p.blob(both([(0.42, 0.0), (0.34, 0.1), (0.1, 0.16), (-0.25, 0.17), (-0.5, 0.12), (-0.56, 0.0)]), fill=tint(colour, light))
    p.line([(0.24, 0), (-0.55, 0)], width=0.5)
    for q, v in ((0.02, 0.08), (-0.25, 0.09)):
        for m in (-1, 1):
            p.disc(q, m * v, 0.028, n=8)
    p.blob(both([(0.44, 0.0), (0.38, 0.08), (0.27, 0.07), (0.24, 0.0)]), fill=tint(colour, 0.7), width=0.5)

def spread(c, x, y, s, angle=0.0, colour=BROWN, light=0.45, tails=False, feather=True, spots=True):
    """A moth or a butterfly with open wings, head up."""
    p = Pen(c, x, y, s, angle)
    for m in (-1, 1):
        hind = [(0, 0.0), (0.4, -0.02), (0.42, -0.24), (0.2, -0.38), (0.04, -0.2)]
        if tails:
            hind = [(0, 0.0), (0.36, 0.0), (0.36, -0.2), (0.24, -0.3), (0.26, -0.55), (0.18, -0.56), (0.1, -0.3), (0.03, -0.18)]
        p.poly([(m * a, b) for a, b in hind], fill=tint(colour, min(light + 0.2, 0.9)), width=0.6)
        p.poly([(m * a, b) for a, b in [(0, 0.14), (0.3, 0.34), (0.58, 0.42), (0.6, 0.3), (0.42, 0.0), (0, -0.04)]], fill=tint(colour, light), width=0.6)
        if spots:
            p.disc(m * 0.36, 0.2, 0.045, fill="white", color="ink")
        p.line([(m * 0.02, 0.2), (m * 0.09, 0.34), (m * 0.17, 0.42)], width=0.5)
        if feather:
            for u in (0.3, 0.6, 0.9):
                a, b = 0.02 + 0.15 * u, 0.2 + 0.22 * u
                p.line([(m * a, b), (m * (a + 0.05), b - 0.02)], width=0.4)
    body = "ink" if colour != BROWN else tint(colour, 0.0)
    p.poly(ellipse(0.055, 0.24, x=0, y=-0.05), fill=body, color=None)
    p.disc(0, 0.19, 0.055, fill=body)

def bug(c, x, y, s, angle=0.0, colour=GREEN):
    """A shield bug from above."""
    p = Pen(c, x, y, s, angle)
    p.legs((-0.12, 0.05, 0.2), reach=0.42, start=0.12)
    p.poly(both([(0.42, 0.0), (0.4, 0.07), (0.26, 0.12), (0.18, 0.3), (0.05, 0.27), (-0.25, 0.22), (-0.42, 0.0)]), fill=tint(colour, 0.55), width=0.8)
    p.poly([(0.1, 0.2), (0.1, -0.2), (-0.2, 0.0)], fill=tint(colour, 0.25), width=0.6)
    for m in (-1, 1):
        p.line([(0.4, 0.05 * m), (0.52, 0.15 * m), (0.66, 0.16 * m)], width=0.5)

def spider(c, x, y, s, angle=0.0, width=0.6):
    """A spider from above: eight legs and two parts."""
    p = Pen(c, x, y, s, angle)
    for a, r in ((28, 0.55), (65, 0.45), (108, 0.45), (148, 0.58)):
        for m in (-1, 1):
            t = np.radians(a * m)
            p.line([(0.1, 0), (0.1 + 0.55 * r * np.cos(t) + 0.02, 0.75 * r * np.sin(t)), (0.1 + r * np.cos(t), r * np.sin(t))], width=width)
    p.poly(ellipse(0.24, 0.19, x=-0.2), fill=tint(BROWN, 0.2), width=width)
    p.poly(ellipse(0.13, 0.11, x=0.13), fill=tint(BROWN, 0.0), width=width)

def snail(c, x, y, s, width=0.6):
    p = Pen(c, x, y, s)
    p.blob([(0.5, -0.05), (0.42, -0.2), (-0.1, -0.26), (-0.52, -0.26), (-0.1, -0.14), (0.3, -0.02), (0.38, 0.06)], fill=tint(RED, 0.6), width=width)
    p.line([(0.42, 0.02), (0.5, 0.2)], width=width)
    p.disc(-0.05, 0.05, 0.26, fill=tint(RED, 0.3), color="ink", width=width, n=24)
    t = np.linspace(0, 4 * np.pi, 40)
    r = 0.25 * (1 - t / (4.3 * np.pi))
    p.line(np.stack([-0.05 + r * np.cos(t), 0.05 + r * np.sin(t)], axis=1), width=width)

def sparrow(c, x, y, s, mirror=False, plain=False):
    """A tree sparrow on a perch at (x, y): brown cap, pale cheek with a black spot, short thick bill."""
    p = Pen(c, x, y, s, mirror=mirror)
    p.line([(-0.02, 0.16), (-0.02, 0.0)], width=0.7)
    p.line([(0.08, 0.16), (0.08, 0.0)], width=0.7)
    p.poly([(-0.26, 0.3), (-0.62, 0.12), (-0.58, 0.03), (-0.2, 0.18)], fill=tint(BROWN, 0.25))
    p.blob([(-0.3, 0.24), (-0.2, 0.42), (0.02, 0.58), (0.2, 0.62), (0.3, 0.44), (0.24, 0.22), (0.05, 0.12), (-0.18, 0.14)],
           fill=tint(BROWN, 0.82))
    p.blob([(-0.42, 0.18), (-0.24, 0.44), (0.02, 0.54), (0.12, 0.42), (-0.04, 0.26), (-0.26, 0.18)], fill=tint(BROWN, 0.35))
    p.line([(-0.3, 0.26), (0.0, 0.38)], width=0.5)
    p.line([(-0.24, 0.35), (0.02, 0.46)], width=0.5)
    p.blob(ellipse(0.17, 0.155, n=14, x=0.22, y=0.68), fill="white" if not plain else tint(BROWN, 0.6))
    if not plain:
        p.poly([(0.06, 0.72), (0.09, 0.79), (0.17, 0.835), (0.27, 0.835), (0.35, 0.78), (0.38, 0.72), (0.24, 0.735)], fill=tint(BROWN, 0.05))
        p.disc(0.17, 0.645, 0.042)
        p.poly([(0.38, 0.67), (0.3, 0.63), (0.28, 0.54), (0.36, 0.58)], fill="ink", width=0.4)
    p.disc(0.29, 0.715, 0.02)
    p.poly([(0.38, 0.73), (0.5, 0.68), (0.38, 0.64)], fill=tint("ink", 0.25), width=0.5)

def pencil(c, x, y, s, angle):
    p = Pen(c, x, y, s, angle)
    p.poly([(-0.5, -0.035), (0.36, -0.035), (0.36, 0.035), (-0.5, 0.035)], fill=tint(TILE, 0.35))
    p.poly([(0.36, -0.035), (0.5, 0.0), (0.36, 0.035)], fill=tint(BROWN, 0.7))
    p.poly([(0.46, -0.01), (0.5, 0.0), (0.46, 0.01)], fill="ink", width=0.3)
    p.poly([(-0.58, -0.035), (-0.5, -0.035), (-0.5, 0.035), (-0.58, 0.035)], fill=tint("ink", 0.6))

def scrawl(c, x0, x1, y, rows, step=0.07, color="muted", width=0.7, last=0.6):
    """Rows of small waves that stand for writing on a small drawn page."""
    for k in range(rows):
        end = x0 + (x1 - x0) * (last if k == rows - 1 else 1)
        t = np.linspace(x0, end, 26)
        c.path(np.stack([t, y - step * k + 0.008 * np.sin((t - x0) * 95 + k)], axis=1), color=color, width=width)

def smooth(pts, times=2, closed=True):
    """The corners of an outline cut off twice, so that it bends."""
    q = np.asarray(pts, dtype=float)
    for _ in range(times):
        n = np.roll(q, -1, axis=0)
        q = np.stack([0.75 * q + 0.25 * n, 0.25 * q + 0.75 * n], axis=1).reshape(-1, 2)
        if not closed:
            q = q[:-2]
    return q


def number(c, x, y, k, r=0.088):
    """The number of a kind on the plate: a small white disc."""
    c.circle((x, y), r, color="ink", width=0.5, fill="white", n=26)
    c.text((x, y), str(k), color="ink")


# --- soil -------------------------------------------------------------------------------------------------------------

def grass(c, x, y, s):
    p = Pen(c, x, y, s)
    for a, h, lean in ((-0.22, 0.7, -0.25), (-0.12, 0.95, -0.12), (0.0, 1.05, 0.06), (0.1, 0.85, 0.2), (0.2, 0.65, 0.34)):
        p.poly([(a - 0.035, 0), (a + lean * 0.45, h * 0.6), (a + lean, h), (a + lean * 0.45 + 0.05, h * 0.55), (a + 0.035, 0)], fill=tint(GREEN, 0.25), width=0.4)


def mushroom(c, x, y, s):
    p = Pen(c, x, y, s)
    for a, k in ((0.0, 1.0), (0.42, 0.6)):
        p.poly([(a - 0.07 * k, 0), (a + 0.07 * k, 0), (a + 0.05 * k, 0.55 * k), (a - 0.05 * k, 0.55 * k)], fill="white", width=0.6)
        p.blob([(a - 0.36 * k, 0.48 * k), (a - 0.26 * k, 0.74 * k), (a, 0.88 * k), (a + 0.26 * k, 0.74 * k), (a + 0.36 * k, 0.48 * k), (a, 0.54 * k)],
               fill=tint(BROWN, 0.35))


def earthworm(c, x, y, s):
    t = np.linspace(-0.6, 0.6, 40)
    pts = Pen(c, x, y, s).put(np.stack([t, 0.17 * np.sin(2 * np.pi * t / 0.8)], axis=1))
    c.path(pts, color="ink", width=5.4)
    c.path(pts, color=tint(RED, 0.55), width=4.2)
    c.path(pts[24:29], color=tint(RED, 0.25), width=4.2)


def woodlouse(c, x, y, s, angle=0.0):
    """From above: fourteen legs, seven on each side."""
    p = Pen(c, x, y, s, angle)
    for k in range(7):
        q = -0.24 + 0.085 * k
        for m in (-1, 1):
            p.line([(q, 0.2 * m), (q + 0.02 * (k - 3), 0.36 * m)], width=0.6)
    for m in (-1, 1):
        p.line([(0.42, 0.07 * m), (0.54, 0.2 * m), (0.66, 0.2 * m)], width=0.6)
        p.line([(-0.45, 0.05 * m), (-0.56, 0.09 * m)], width=0.8)
    p.blob(ellipse(0.46, 0.25, n=18), fill=tint("ink", 0.5), width=0.7)
    for k in range(8):
        q = -0.32 + 0.085 * k
        h = 0.235 * np.sqrt(max(0.0, 1 - (q / 0.46) ** 2))
        p.line([(q, h), (q - 0.03, 0), (q, -h)], width=0.4)


def many_legs(c, x, y, s, n, reach, colour, width, bend=0.16, thick=0.08, leg=0.5):
    """A long animal of n rings on a wave, with legs at each ring."""
    p = Pen(c, x, y, s)
    t = np.linspace(-0.7, 0.7, 60)
    mid = lambda q: np.array([q, bend * np.sin(2.2 * np.pi * q / 1.4)])  # noqa: E731
    for k in range(n):
        q = -0.62 + 1.24 * k / (n - 1)
        a, b = mid(q), mid(q + 0.01)
        d = (b - a) / np.linalg.norm(b - a)
        side = np.array([-d[1], d[0]])
        for m in (-1, 1):
            p.line([a + side * m * thick * 0.8, a + side * m * reach - d * 0.05], width=leg)
    up = np.array([mid(q) + np.array([0, thick]) for q in t])
    down = np.array([mid(q) - np.array([0, thick]) for q in t[::-1]])
    p.blob(np.concatenate([up[::6], [mid(0.76)], down[::6], [mid(-0.75)]]), fill=colour, width=width)
    for k in range(n):
        a = mid(-0.6 + 1.24 * k / (n - 1))
        p.line([a + (0, thick * 0.85), a - (0, thick * 0.85)], width=0.35)
    h = mid(0.74)
    for m in (-1, 1):
        p.line([h, h + (0.1, 0.07 * m), h + (0.22, 0.12 * m)], width=0.5)


def millipede(c, x, y, s):
    many_legs(c, x, y, s, 22, 0.17, tint(BROWN, 0.1), 0.6, thick=0.085, leg=0.45)


def centipede(c, x, y, s):
    many_legs(c, x, y, s, 15, 0.21, tint(RED, 0.3), 0.6, bend=0.1, thick=0.07, leg=0.8)


def grub(c, x, y, s):
    """A beetle grub, bent like a C, with six legs behind the brown head."""
    p = Pen(c, x, y, s)
    t = np.radians(np.linspace(-20, 215, 18))
    out = np.stack([0.46 * np.cos(t), 0.42 * np.sin(t)], axis=1)
    inn = np.stack([0.17 * np.cos(t), 0.13 * np.sin(t)], axis=1)
    tail = [(-0.4, -0.36), (-0.24, -0.4), (-0.12, -0.24)]
    for a, b in ((0.24, -0.12), (0.16, -0.06), (0.1, 0.03)):
        p.line([(a, b), (a - 0.12, b - 0.1), (a - 0.1, b - 0.2)], width=0.7)
    p.blob(np.concatenate([out[::3], tail, inn[::-4]]), fill=tint(BROWN, 0.93), width=0.8)
    for k in range(3, 17, 2):
        p.line([out[k] * 0.98, inn[k] + 0.4 * (out[k] - inn[k])], width=0.4)
    p.disc(0.34, -0.22, 0.13, fill=tint(BROWN, 0.1), color="ink", width=0.6)


def springtail(c, x, y, s):
    """From the side, with the fork under the tail that throws it into the air."""
    p = Pen(c, x, y, s)
    for q in (0.24, 0.12, 0.0):
        p.line([(q, -0.06), (q + 0.04, -0.2), (q + 0.02, -0.32)], width=0.7)
    p.line([(-0.36, -0.06), (-0.2, -0.22), (0.02, -0.3)], width=1.0)
    p.line([(0.42, 0.06), (0.6, 0.18), (0.74, 0.12)], width=0.8)
    p.blob([(0.3, 0.1), (0.0, 0.15), (-0.3, 0.12), (-0.5, -0.02), (-0.3, -0.1), (0.0, -0.1), (0.3, -0.06)], fill=tint("water", 0.35), width=0.7)
    p.disc(0.37, 0.02, 0.13, fill=tint("water", 0.35), color="ink", width=0.7)
    p.disc(0.42, 0.06, 0.03)


# --- trunk ------------------------------------------------------------------------------------------------------------

def moss(c, x, y, s):
    p = Pen(c, x, y, s)
    for a, h in ((-0.28, 0.4), (-0.05, 0.52), (0.18, 0.46), (0.34, 0.36)):
        p.line([(a, 0.1), (a + 0.03, h), (a + 0.09, h - 0.03)], color=tint(BROWN, 0.0), width=0.7)
        p.disc(a + 0.1, h - 0.05, 0.04, fill=tint(BROWN, 0.1))
    p.blob([(-0.55, 0.0), (-0.45, 0.17), (-0.28, 0.16), (-0.12, 0.27), (0.08, 0.2), (0.26, 0.24), (0.45, 0.14), (0.55, 0.0), (0.2, -0.07), (-0.2, -0.07)],
           fill=tint(GREEN, 0.05), width=0.6)


def crusty(c, x, y, s):
    """A crusty lichen: a flat pale spot with an edge and small dark cups."""
    p = Pen(c, x, y, s)
    t = np.linspace(0, 2 * np.pi, 22, endpoint=False)
    r = 0.42 * (1 + 0.1 * np.sin(5 * t) + 0.06 * np.cos(9 * t))
    p.blob(np.stack([1.15 * r * np.cos(t), 0.85 * r * np.sin(t)], axis=1), fill=tint("ink", 0.88), width=0.7)
    for a, b in ((-0.24, 0.1), (-0.05, 0.18), (0.18, 0.1), (0.28, -0.08), (0.05, -0.02), (-0.16, -0.12), (0.1, -0.2)):
        p.disc(a, b, 0.05)


def leafy(c, x, y, s):
    """A leafy lichen: a rosette of lobes."""
    p = Pen(c, x, y, s)
    t = np.linspace(0, 2 * np.pi, 90, endpoint=False)
    for q, light in ((0.48, 0.62), (0.3, 0.75)):
        r = q * (1 + 0.17 * np.cos(9 * t))
        p.poly(np.stack([r * np.cos(t), 0.92 * r * np.sin(t)], axis=1), fill=tint(GREEN, light), width=0.6)
    p.disc(0, 0, 0.09, fill=tint(GREEN, 0.88), color="ink")


def algae(c, x, y, s):
    """A green film of algae."""
    p = Pen(c, x, y, s)
    p.blob([(-0.5, -0.1), (-0.32, 0.2), (0.0, 0.14), (0.3, 0.26), (0.5, 0.0), (0.22, -0.16), (-0.1, -0.24)], fill=tint(GREEN, 0.5), color=None)
    rng = np.random.default_rng(3)
    for a, b in rng.uniform((-0.36, -0.12), (0.36, 0.15), (16, 2)):
        p.disc(a, b, 0.032, fill=tint(GREEN, 0.0), n=8)


def ant(c, x, y, s, angle=0.0):
    p = Pen(c, x, y, s, angle)
    for q, e in ((0.14, 0.3), (0.05, -0.02), (-0.03, -0.3)):
        for m in (-1, 1):
            p.line([(q, 0.04 * m), (q + e * 0.45, 0.24 * m), (q + e, 0.36 * m)], width=0.7)
    for m in (-1, 1):
        p.line([(0.42, 0.05 * m), (0.52, 0.18 * m), (0.7, 0.16 * m)], width=0.6)
    p.poly(ellipse(0.21, 0.14, x=-0.32), fill="ink", color=None)
    p.poly(ellipse(0.16, 0.075, x=0.05), fill="ink", color=None)
    p.disc(-0.12, 0, 0.045)
    p.poly(ellipse(0.12, 0.11, x=0.33), fill="ink", color=None)


def gecko(c, x, y, s, angle=90.0):
    """A house gecko from above, with wide toes."""
    p = Pen(c, x, y, s, angle)
    for q, e in ((0.2, 0.18), (-0.16, -0.14)):
        for m in (-1, 1):
            knee, foot = (q + e * 0.3, 0.19 * m), (q + e * 1.1, 0.25 * m)
            p.line([(q, 0.05 * m), knee, foot], color=tint(BROWN, 0.1), width=1.8)
            for g in (-0.06, -0.02, 0.02, 0.06):
                p.line([foot, (foot[0] + (0.06 if e > 0 else -0.03) , foot[1] + g + 0.03 * m)], width=0.5)
    p.blob([(0.5, 0.0), (0.44, 0.08), (0.34, 0.1), (0.26, 0.06), (0.1, 0.1), (-0.1, 0.1), (-0.22, 0.06), (-0.42, 0.06), (-0.62, 0.03), (-0.78, -0.05),
            (-0.6, -0.02), (-0.42, -0.03), (-0.22, -0.06), (-0.1, -0.1), (0.1, -0.1), (0.26, -0.06), (0.34, -0.1), (0.44, -0.08)],
           fill=tint(BROWN, 0.55), width=0.6)
    for m in (-1, 1):
        p.disc(0.4, 0.06 * m, 0.022)
    for q in (0.12, 0.0, -0.12):
        p.line([(q, 0.06), (q - 0.03, 0), (q, -0.06)], width=0.5)


def jumper(c, x, y, s, angle=0.0):
    """A jumping spider from above: short, with two large eyes in front."""
    p = Pen(c, x, y, s, angle)
    for a, r in ((35, 0.4), (70, 0.34), (110, 0.34), (145, 0.42)):
        for m in (-1, 1):
            t = np.radians(a * m)
            p.line([(0.12, 0), (0.12 + 0.6 * r * np.cos(t), 0.9 * r * np.sin(t)), (0.12 + r * 1.1 * np.cos(t), 1.15 * r * np.sin(t))], width=1.3)
    p.blob(ellipse(0.23, 0.17, n=14, x=-0.24), fill=tint("ink", 0.35), width=0.7)
    p.poly([(-0.22, 0.08), (-0.14, 0.0), (-0.22, -0.08), (-0.3, 0.0)], fill="white", width=0.4)
    p.blob([(0.36, 0.13), (0.36, -0.13), (0.1, -0.18), (-0.04, 0.0), (0.1, 0.18)], fill=tint("ink", 0.2), width=0.7)
    for m in (-1, 1):
        p.disc(0.34, 0.065 * m, 0.055, fill="white", color="ink")
        p.disc(0.35, 0.065 * m, 0.025)


def cicada(c, x, y, s, angle=90.0):
    p = Pen(c, x, y, s, angle)
    p.blob(both([(0.42, 0.0), (0.4, 0.14), (0.28, 0.19), (0.0, 0.17), (-0.25, 0.11), (-0.42, 0.0)]), fill=tint(BROWN, 0.15), width=0.7)
    for m in (-1, 1):
        p.poly([(0.22, 0.12 * m), (0.05, 0.27 * m), (-0.35, 0.29 * m), (-0.72, 0.14 * m), (-0.6, 0.05 * m), (0.1, 0.05 * m)], fill=tint(BLUE, 0.85), width=0.6)
        p.line([(0.15, 0.12 * m), (-0.25, 0.17 * m), (-0.62, 0.12 * m)], width=0.4)
        p.line([(-0.05, 0.14 * m), (-0.25, 0.26 * m)], width=0.4)
        p.line([(-0.25, 0.17 * m), (-0.45, 0.25 * m)], width=0.4)
        p.disc(0.36, 0.16 * m, 0.055, fill=tint(RED, 0.1), color="ink")


def bracket(c, x, y, s):
    """Three shelves of a bracket fungus."""
    p = Pen(c, x, y, s)
    for b, k in ((0.26, 0.7), (0.0, 1.0), (-0.24, 0.8)):
        p.blob([(-0.42 * k, b), (-0.3 * k, b + 0.12), (0.0, b + 0.17), (0.3 * k, b + 0.12), (0.42 * k, b), (0.0, b - 0.06)], fill=tint(BROWN, 0.3), width=0.7)
        p.line([(-0.34 * k, b + 0.005), (0.0, b - 0.02), (0.34 * k, b + 0.005)], color="white", width=1.2)


# --- branches ---------------------------------------------------------------------------------------------------------

def fern(c, x, y, s):
    """A nest of fern fronds, its foot at (x, y)."""
    for a in (-66, -40, -13, 13, 40, 66):
        p = Pen(c, x, y, s, 90 - a)
        t = np.linspace(0, 1, 11)
        bend = -0.2 * np.sign(a) * t ** 2
        mid = np.stack([0.95 * t, bend], axis=1)
        for k in range(2, 11):
            h = 0.17 * np.sin(np.pi * (k / 11) ** 0.8) + 0.02
            for m in (-1, 1):
                q = mid[k]
                p.poly([q - (0.035, 0), (q[0] + 0.03, q[1] + m * h), q + (0.035, 0)], fill=tint(GREEN, 0.15), color=None)
        p.line(mid, color="ink", width=0.5)


def orchid(c, x, y, s):
    """An orchid with roots that hang in the air and a spray of flowers; its foot at (x, y)."""
    p = Pen(c, x, y, s)
    for a, b in ((-0.2, -0.5), (-0.07, -0.62), (0.08, -0.55), (0.2, -0.4)):
        p.line([(a * 0.3, 0), (a * 0.8, b * 0.5), (a * 1.1, b)], color="ink", width=1.6)
        p.line([(a * 0.3, 0), (a * 0.8, b * 0.5), (a * 1.1, b)], color="white", width=0.9)
    for m in (-1, 1):
        for q, h in ((0.5, 0.16), (0.42, 0.36)):
            p.blob([(0, 0.0), (m * q * 0.5, h + 0.06), (m * q, h), (m * q * 0.5, h - 0.1)], fill=tint(GREEN, 0.25), width=0.6)
    p.line([(0.0, 0.05), (0.08, 0.5), (0.35, 0.8), (0.7, 0.78)], width=0.7)
    for a, b in ((0.22, 0.7), (0.46, 0.86), (0.72, 0.74)):
        for k in range(5):
            t = np.radians(90 + 72 * k)
            p.disc(a + 0.085 * np.cos(t), b + 0.085 * np.sin(t), 0.062, fill=tint(PLUM, 0.45), color="ink", width=0.4, n=10)
        p.disc(a, b, 0.04, fill="white", color="ink", width=0.4)


def mistletoe(c, x, y, s):
    """A bush that forks in twos, with white berries; its foot at (x, y)."""
    p = Pen(c, x, y, s)

    def fork(q, a, long, depth):
        e = q + long * np.array([np.cos(a), np.sin(a)])
        p.line([q, e], color=tint(GREEN, 0.0), width=1.0)
        if depth == 0:
            for d in (-0.5, 0.5):
                g = np.array([np.cos(a + d), np.sin(a + d)])
                n = np.array([-g[1], g[0]])
                p.poly([e, e + 0.1 * g + 0.035 * n, e + 0.2 * g, e + 0.1 * g - 0.035 * n], fill=tint(GREEN, 0.35), width=0.4)
            p.disc(*e, 0.035, fill="white", color="ink", width=0.4, n=10)
            return
        for d in (-0.42, 0.42):
            fork(e, a + d, long * 0.8, depth - 1)

    for a in (40, 90, 140):
        fork(np.array([0.0, 0.0]), np.radians(a), 0.27, 2)


def web(c, x, y, s):
    """An orb web with its spider."""
    p = Pen(c, x, y, s)
    n = 12
    t = np.linspace(0, 2 * np.pi, n, endpoint=False) + 0.1
    r = 0.55 * (1 + 0.08 * np.cos(3 * t))
    for a, q in zip(t, r):
        p.line([(0, 0), (q * np.cos(a), q * np.sin(a))], color="mutedtext", width=0.5)
    for k in np.linspace(0.25, 0.95, 6):
        ring = np.stack([k * r * np.cos(t), k * r * np.sin(t)], axis=1)
        p.poly(ring, color="mutedtext", width=0.5)
    spider(c, x, y, s * 0.6, 270)


def paper_wasp(c, x, y, s):
    """A small open comb on a stalk, with a wasp on it; the stalk hangs from (x, y)."""
    p = Pen(c, x, y, s)
    p.line([(0, 0), (0, -0.16)], width=1.4)
    p.blob([(-0.42, -0.3), (-0.2, -0.16), (0.2, -0.16), (0.42, -0.3), (0.36, -0.46), (-0.36, -0.46)], fill=tint("ink", 0.72), width=0.7)
    for k in range(6):
        p.poly(ellipse(0.055, 0.06, n=6, x=-0.3 + 0.12 * k, y=-0.45), fill="white", width=0.5)
    q = Pen(c, *p.put([(0.02, -0.27)])[0], s * 0.62, 200)
    q.legs((0.05, 0.14, 0.22), reach=0.3)
    q.blob(both([(-0.04, 0.0), (-0.14, 0.1), (-0.32, 0.12), (-0.5, 0.06), (-0.6, 0.0)]), fill=tint(BROWN, 0.35))
    for g, v in ((-0.18, 0.1), (-0.32, 0.11), (-0.44, 0.07)):
        q.line([(g, v), (g, -v)], width=1.2)
    q.poly(ellipse(0.15, 0.1, x=0.13), fill="ink", color=None)
    q.disc(0.35, 0, 0.09)
    for m in (-1, 1):
        q.poly([(0.16, 0.08 * m), (-0.2, 0.32 * m), (-0.46, 0.34 * m), (-0.36, 0.24 * m), (0.04, 0.08 * m)], fill=tint(BLUE, 0.8), width=0.5)


def bulbul(c, x, y, s, mirror=False):
    """A bulbul on a perch at (x, y): a pointed black crest, a long tail, red under the tail."""
    p = Pen(c, x, y, s, mirror=mirror)
    p.line([(-0.02, 0.18), (-0.02, 0.0)], width=0.7)
    p.line([(0.08, 0.18), (0.08, 0.0)], width=0.7)
    p.poly([(-0.24, 0.26), (-0.74, -0.06), (-0.66, -0.13), (-0.16, 0.15)], fill=tint(BROWN, 0.05))
    p.blob([(-0.28, 0.22), (-0.2, 0.42), (0.02, 0.58), (0.2, 0.62), (0.3, 0.46), (0.22, 0.22), (0.05, 0.13), (-0.18, 0.13)], fill=tint("ink", 0.92))
    p.blob([(-0.42, 0.12), (-0.24, 0.42), (0.02, 0.54), (0.1, 0.4), (-0.06, 0.25), (-0.26, 0.15)], fill=tint(BROWN, 0.2))
    p.blob([(-0.3, 0.12), (-0.16, 0.2), (-0.06, 0.14), (-0.2, 0.07)], fill=tint(RED, 0.0), width=0.4)
    p.blob([(0.08, 0.62), (0.1, 0.8), (0.24, 0.84), (0.38, 0.76), (0.38, 0.64), (0.24, 0.58)], fill="ink", width=0.4)
    p.poly([(0.08, 0.7), (0.08, 1.06), (0.28, 0.82)], fill="ink", width=0.4)
    p.blob([(0.12, 0.6), (0.18, 0.7), (0.3, 0.66), (0.24, 0.56)], fill="white", width=0.4)
    p.disc(0.29, 0.74, 0.025, fill="white")
    p.poly([(0.38, 0.74), (0.52, 0.68), (0.38, 0.66)], fill="ink", width=0.4)


def squirrel(c, x, y, s, mirror=False):
    p = Pen(c, x, y, s, mirror=mirror)
    p.blob([(-0.24, 0.05), (-0.5, 0.1), (-0.62, 0.42), (-0.5, 0.78), (-0.24, 0.92), (-0.12, 0.8), (-0.3, 0.66), (-0.36, 0.42), (-0.26, 0.22)],
           fill=tint(BROWN, 0.45), width=0.7)
    p.blob([(-0.26, 0.02), (-0.28, 0.26), (-0.1, 0.46), (0.1, 0.56), (0.2, 0.42), (0.16, 0.2), (0.14, 0.02)], fill=tint(BROWN, 0.3), width=0.7)
    p.blob([(0.08, 0.5), (0.1, 0.7), (0.26, 0.76), (0.42, 0.62), (0.36, 0.5), (0.2, 0.46)], fill=tint(BROWN, 0.3), width=0.7)
    p.poly([(0.12, 0.7), (0.12, 0.86), (0.22, 0.74)], fill=tint(BROWN, 0.3), width=0.6)
    p.line([(0.14, 0.36), (0.32, 0.38), (0.36, 0.46)], width=1.2)
    p.line([(-0.1, 0.04), (0.24, 0.02)], width=1.8)
    p.disc(0.27, 0.65, 0.028)
    p.disc(0.4, 0.46, 0.055, fill=tint(BROWN, 0.7), color="ink")


# --- leaves and flowers -----------------------------------------------------------------------------------------------

def leaf(c, x, y, s, angle=0.0, light=0.3):
    """A leaf with its stalk to the left; its middle at (x, y)."""
    p = Pen(c, x, y, s, angle)
    p.line([(-0.7, 0), (-0.5, 0)], width=0.8)
    p.blob(both([(0.62, 0.0), (0.38, 0.17), (0.0, 0.27), (-0.34, 0.2), (-0.52, 0.0)]), fill=tint(GREEN, light), width=0.6)
    p.line([(-0.5, 0), (0.55, 0)], width=0.5)
    return p


def twig(c, x, y, s, angle=0.0):
    p = Pen(c, x, y, s, angle)
    p.poly([(-0.62, -0.06), (0.62, -0.03), (0.62, 0.03), (-0.62, 0.06)], fill=tint(BROWN, 0.45), width=0.6)
    return p


def caterpillar(c, x, y, s):
    leaf(c, x, y - 0.12 * s, s * 0.9, -8)
    p = Pen(c, x, y, s * 0.8, 6)
    for q in (0.3, 0.22, 0.14, -0.06, -0.14, -0.22, -0.4):
        p.line([(q, -0.06), (q, -0.16)], width=0.8)
    p.blob([(0.42, 0.02), (0.36, 0.13), (0.1, 0.12), (-0.02, 0.17), (-0.2, 0.11), (-0.4, 0.13), (-0.5, 0.0), (-0.38, -0.09), (0.0, -0.08), (0.38, -0.09)],
           fill=tint(BROWN, 0.75), width=0.7)
    for q in (-0.36, -0.22, -0.08, 0.06, 0.2):
        p.line([(q, 0.1), (q, -0.06)], width=1.2)
    p.disc(0.44, 0.01, 0.1, fill=tint(RED, 0.2), color="ink")


def aphids(c, x, y, s):
    twig(c, x, y - 0.1 * s, s, 12)
    p = Pen(c, x, y, s, 12)
    for a, k in ((-0.42, 1.0), (-0.16, 0.8), (0.08, 1.0), (0.34, 0.75)):
        q = Pen(c, *p.put([(a, 0.04 * k)])[0], s * 0.55 * k, 192)
        for g in (-0.12, 0.0, 0.12):
            q.line([(g, 0.1), (g, 0.3)], width=0.5)
        q.line([(0.22, -0.05), (0.4, -0.2)], width=0.5)
        q.line([(-0.16, -0.12), (-0.22, -0.28)], width=0.7)
        q.blob([(0.26, 0.0), (0.12, 0.14), (-0.14, 0.18), (-0.3, 0.02), (-0.16, -0.16), (0.1, -0.12)], fill=tint(GREEN, 0.5), width=0.6)
        q.disc(0.16, -0.02, 0.025)


def ladybird(c, x, y, s, angle=60.0):
    p = Pen(c, x, y, s, angle)
    p.legs((-0.16, 0.02, 0.2), reach=0.42, start=0.2, width=0.7)
    p.disc(0.33, 0, 0.13, fill="ink")
    p.disc(0, 0, 0.35, fill=tint(RED, 0.05), color="ink", width=0.7, n=26)
    p.line([(0.34, 0), (-0.35, 0)], width=0.8)
    p.disc(0.24, 0, 0.055)
    for m in (-1, 1):
        for a, b in ((0.1, 0.16), (-0.08, 0.23), (-0.18, 0.1)):
            p.disc(a, m * b, 0.055)


def miner(c, x, y, s, angle=20.0):
    """A leaf with the winding mine of a small larva."""
    p = leaf(c, x, y, s, angle, light=0.2)
    t = np.linspace(0, 1, 60)
    pts = np.stack([-0.36 + 0.72 * t, 0.13 * np.sin(5.2 * np.pi * t) * (0.5 + 0.5 * np.sin(np.pi * t))], axis=1)
    c.path(p.put(pts[:30]), color="white", width=1.3)
    c.path(p.put(pts[29:]), color="white", width=2.2)
    p.disc(*pts[-1], 0.045, fill=tint(BROWN, 0.6), color="ink", width=0.4)


def galls(c, x, y, s, angle=-15.0):
    """A leaf with the small red galls in which mites live."""
    p = leaf(c, x, y, s, angle, light=0.35)
    for a, b in ((-0.3, 0.09), (-0.16, -0.12), (-0.05, 0.15), (0.1, -0.1), (0.2, 0.09), (0.34, -0.05), (0.02, 0.05)):
        p.disc(a, b, 0.052, fill=tint(RED, 0.15), color="ink", width=0.5)


def scales(c, x, y, s, angle=-10.0):
    """Scale insects: small domes that sit still on a twig."""
    p = twig(c, x, y, s, angle)
    for a in (-0.44, -0.25, -0.06, 0.14, 0.36):
        p.blob([(a - 0.09, 0.03), (a - 0.06, 0.13), (a, 0.17), (a + 0.06, 0.13), (a + 0.09, 0.03)], fill=tint(BROWN, 0.05), width=0.5)
        p.line([(a - 0.04, 0.12), (a + 0.02, 0.14)], color="white", width=0.5)


def cricket(c, x, y, s, mirror=False):
    """A bush cricket from the side: feelers longer than the body."""
    p = Pen(c, x, y, s, mirror=mirror)
    for q, e in ((0.22, 0.34), (0.08, 0.02)):
        p.line([(q, -0.06), ((q + e) / 2 + 0.06, -0.12), (e, -0.3)], width=0.8)
    t = np.linspace(0, 1, 20)
    for k in (0.42, 0.28):
        p.line(np.stack([0.38 + 0.1 * t - 0.95 * t ** 2, 0.1 + k * np.sin(np.pi * 0.72 * t)], axis=1), width=0.5)
    p.blob([(0.3, 0.1), (0.0, 0.17), (-0.4, 0.12), (-0.66, 0.02), (-0.4, -0.03), (0.0, -0.1), (0.26, -0.08)], fill=tint(GREEN, 0.25), width=0.7)
    p.blob([(0.44, 0.04), (0.38, 0.13), (0.24, 0.12), (0.22, -0.08), (0.38, -0.08)], fill=tint(GREEN, 0.4), width=0.7)
    p.disc(0.38, 0.06, 0.028)
    p.poly([(0.0, -0.04), (-0.36, 0.34), (-0.4, 0.31), (-0.12, -0.08)], fill=tint(GREEN, 0.1), width=0.7)
    p.line([(-0.38, 0.33), (-0.5, -0.3), (-0.58, -0.32)], width=0.9)


def mantis(c, x, y, s, mirror=False):
    """A mantis from the side, with its grasping front legs folded."""
    p = Pen(c, x, y, s, mirror=mirror)
    for q, e in ((-0.02, 0.1), (-0.1, -0.1), (-0.2, -0.42)):
        p.line([(q, 0.02), ((q + e) / 2 - 0.03, 0.12), (e, -0.32)], width=0.8)
    p.blob([(-0.04, 0.12), (-0.3, 0.12), (-0.66, -0.04), (-0.4, -0.05), (-0.06, 0.0)], fill=tint(GREEN, 0.3), width=0.7)
    p.poly([(-0.08, 0.02), (0.2, 0.44), (0.27, 0.41), (0.02, 0.0)], fill=tint(GREEN, 0.2), width=0.7)
    p.poly([(0.16, 0.36), (0.42, 0.18), (0.45, 0.22), (0.2, 0.42)], fill=tint(GREEN, 0.3), width=0.6)
    p.poly([(0.42, 0.18), (0.38, 0.44), (0.42, 0.45), (0.46, 0.21)], fill=tint(GREEN, 0.3), width=0.6)
    p.poly([(0.17, 0.5), (0.36, 0.52), (0.28, 0.38)], fill=tint(GREEN, 0.35), width=0.7)
    for a, b in ((0.2, 0.5), (0.33, 0.51)):
        p.disc(a, b, 0.03)
    p.line([(0.25, 0.52), (0.3, 0.7), (0.4, 0.78)], width=0.5)
    p.line([(0.28, 0.52), (0.4, 0.64), (0.52, 0.68)], width=0.5)


def flower(c, x, y, s):
    p = Pen(c, x, y, s)
    for k in range(6):
        t = np.radians(60 * k + 20)
        p.poly(ellipse(0.17, 0.17, n=14, x=0.24 * np.cos(t), y=0.24 * np.sin(t)), fill=tint(PLUM, 0.6), width=0.5)
    p.disc(0, 0, 0.13, fill=tint(BROWN, 0.5), color="ink")


def bee(c, x, y, s, angle=30.0, hover=False):
    """A honey bee, or a hoverfly with one pair of wings and large eyes, from above."""
    p = Pen(c, x, y, s, angle)
    p.legs((0.02, 0.12, 0.22), reach=0.32 if not hover else 0.26, width=0.6)
    for m in (-1, 1):
        p.poly([(0.16, 0.08 * m), (0.0, 0.42 * m), (-0.2, 0.48 * m), (-0.26, 0.34 * m), (0.04, 0.06 * m)], fill=tint(BLUE, 0.85), width=0.6)
        if not hover:
            p.poly([(0.05, 0.08 * m), (-0.2, 0.28 * m), (-0.34, 0.26 * m), (-0.28, 0.16 * m)], fill=tint(BLUE, 0.85), width=0.5)
            p.line([(0.42, 0.05 * m), (0.5, 0.14 * m), (0.6, 0.13 * m)], width=0.6)
    fat = 0.1 if hover else 0.16
    p.blob(both([(0.02, 0.0), (-0.04, fat * 0.8), (-0.22, fat), (-0.42, fat * 0.7), (-0.54, 0.0)]), fill=tint("signal" if hover else BROWN, 0.55 if hover else 0.45))
    for q, v in ((-0.12, 0.95), (-0.24, 0.98), (-0.36, 0.8)):
        p.line([(q, v * fat), (q, -v * fat)], width=1.5 if hover else 1.9)
    p.blob(ellipse(0.15, 0.13, n=14, x=0.14), fill=tint("ink", 0.3) if hover else tint(BROWN, 0.15))
    if hover:
        for m in (-1, 1):
            p.disc(0.34, 0.06 * m, 0.08, fill=tint(RED, 0.15), color="ink")
    else:
        p.disc(0.35, 0, 0.095, fill="ink")


# --- things and people ------------------------------------------------------------------------------------------------

def tree(c, x, y, s, bare=False):
    """A small tree, its foot at (x, y); without leaves if `bare`."""
    p = Pen(c, x, y, s)
    if bare:
        for pts in ([(0, 0.4), (-0.16, 0.66), (-0.2, 0.9)], [(0, 0.46), (0.17, 0.7), (0.19, 0.93)], [(0, 0.4), (0.01, 0.98)], [(-0.1, 0.56), (-0.28, 0.7)],
                    [(0.1, 0.6), (0.29, 0.73)], [(0.0, 0.7), (-0.08, 0.88)], [(0.0, 0.66), (0.09, 0.84)]):
            p.line(pts, color=tint(BROWN, 0.0), width=1.2)
        p.poly([(-0.04, 0), (0.04, 0), (0.02, 0.45), (-0.02, 0.45)], fill=tint(BROWN, 0.2), width=0.5)
        return
    p.poly([(-0.05, 0), (0.05, 0), (0.03, 0.5), (-0.03, 0.5)], fill=tint(BROWN, 0.35), width=0.7)
    t = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    r = 1 + 0.06 * np.cos(9 * t)
    p.blob(np.stack([0.33 * r * np.cos(t), 0.7 + 0.27 * r * np.sin(t)], axis=1), fill=tint(GREEN, 0.45), width=0.7)


def dragonfly(c, x, y, s, angle=0.0):
    p = Pen(c, x, y, s, angle)
    for m in (-1, 1):
        for a, b in ((0.16, 0.24), (0.04, -0.06)):
            p.blob([(a, 0.03 * m), (b + 0.04, 0.32 * m), (b, 0.52 * m), (b - 0.07, 0.4 * m), (a - 0.06, 0.05 * m)], fill=tint(BLUE, 0.85), width=0.5)
    p.line([(0.05, 0), (-0.6, 0)], color=tint(BLUE, 0.0), width=1.8)
    p.blob(ellipse(0.14, 0.07, n=12, x=0.12), fill=tint(BLUE, 0.2), width=0.5)
    p.disc(0.31, 0, 0.075, fill=tint(GREEN, 0.0), color="ink")


def notebook(c, x, y, s, angle=0.0):
    p = Pen(c, x, y, s, angle)
    p.poly([(-0.32, -0.42), (0.34, -0.42), (0.34, 0.42), (-0.32, 0.42)], fill=tint(RED, 0.3), width=0.8)
    p.poly([(-0.2, -0.42), (0.34, -0.42), (0.34, 0.42), (-0.2, 0.42)], fill=PAPER, width=0.7)
    for k in range(6):
        p.disc(-0.26, -0.34 + 0.136 * k, 0.026, fill="white", color="ink", width=0.4)
    for k in range(5):
        p.line([(-0.1, 0.28 - 0.13 * k), (0.24 if k < 4 else 0.08, 0.28 - 0.13 * k)], color="muted", width=0.8)


def bottle(c, x, y, s):
    p = Pen(c, x, y, s)
    p.blob([(-0.19, -0.48), (0.19, -0.48), (0.21, 0.0), (0.18, 0.2), (0.08, 0.3), (-0.08, 0.3), (-0.18, 0.2), (-0.21, 0.0)], fill=tint(BLUE, 0.85), width=0.8)
    p.blob([(-0.17, -0.45), (0.17, -0.45), (0.19, 0.0), (0.0, 0.03), (-0.19, 0.0)], fill=tint(BLUE, 0.45), color=None)
    p.poly([(-0.08, 0.29), (0.08, 0.29), (0.08, 0.46), (-0.08, 0.46)], fill=tint("ink", 0.4), width=0.7)


def sunhat(c, x, y, s, colour=None):
    p = Pen(c, x, y, s)
    fill = colour or tint(BROWN, 0.72)
    p.blob([(-0.52, -0.06), (-0.3, 0.02), (0.3, 0.02), (0.52, -0.06), (0.3, -0.15), (-0.3, -0.15)], fill=fill, width=0.8)
    p.blob([(-0.27, -0.02), (-0.23, 0.2), (0.0, 0.28), (0.23, 0.2), (0.27, -0.02), (0.0, -0.07)], fill=fill, width=0.8)
    p.line([(-0.265, 0.03), (0.0, -0.02), (0.265, 0.03)], color=tint(RED, 0.1), width=1.8)


def lens(c, x, y, s):
    p = Pen(c, x, y, s, -40)
    p.poly([(0.22, -0.055), (0.62, -0.075), (0.62, 0.075), (0.22, 0.055)], fill=tint(BROWN, 0.3), width=0.8)
    p.disc(0, 0, 0.27, fill=tint(BLUE, 0.85), color="ink", width=1.6, n=36)
    p.line([(-0.13, 0.08), (-0.05, 0.16), (0.05, 0.17)], color="white", width=1.4)


def rubbish(c, x, y, s):
    p = Pen(c, x, y, s)
    p.blob([(-0.3, -0.45), (-0.38, -0.1), (-0.26, 0.16), (-0.08, 0.26), (0.08, 0.26), (0.26, 0.16), (0.38, -0.1), (0.3, -0.45)], fill=tint("ink", 0.55), width=0.8)
    p.poly([(-0.08, 0.25), (-0.2, 0.46), (-0.02, 0.36), (0.18, 0.48), (0.08, 0.25)], fill=tint("ink", 0.55), width=0.7)
    p.line([(-0.1, 0.25), (0.1, 0.25)], color=tint(RED, 0.0), width=1.8)
    p.line([(-0.18, 0.02), (-0.24, -0.25)], width=0.5)
    p.line([(0.16, 0.05), (0.2, -0.2)], width=0.5)


def phone(c, x, y, s):
    p = Pen(c, x, y, s)
    p.poly([(-0.24, -0.46), (0.24, -0.46), (0.24, 0.46), (-0.24, 0.46)], fill=tint("ink", 0.15), width=0.8)
    p.poly([(-0.2, -0.36), (0.2, -0.36), (0.2, 0.38), (-0.2, 0.38)], fill=tint(BLUE, 0.8), width=0.4)
    p.disc(0, -0.41, 0.03, fill="white")
    p.line([(-0.07, 0.42), (0.07, 0.42)], color="white", width=0.8)


def firstaid(c, x, y, s):
    """A small box with a plaster on its lid."""
    p = Pen(c, x, y, s)
    p.poly([(-0.46, -0.36), (0.46, -0.36), (0.46, 0.24), (-0.46, 0.24)], fill="white", width=0.9)
    p.line([(-0.14, 0.24), (-0.14, 0.36), (0.14, 0.36), (0.14, 0.24)], width=1.0)
    q = Pen(c, x, y - 0.06 * s, s, 28)
    q.blob([(-0.3, -0.1), (0.3, -0.1), (0.35, 0.0), (0.3, 0.1), (-0.3, 0.1), (-0.35, 0.0)], fill=tint(RED, 0.65), width=0.6)
    q.poly([(-0.1, -0.1), (0.1, -0.1), (0.1, 0.1), (-0.1, 0.1)], fill="white", width=0.5)


def clothbag(c, x, y, s):
    """A cloth bag that stands, its foot at (x, y)."""
    p = Pen(c, x, y, s)
    for m in (-1, 1):
        p.line([(0.18 * m, 0.85), (0.15 * m, 1.18), (0.0, 1.27)], width=2.6, color=tint(BROWN, 0.2))
    p.blob([(-0.42, 0.02), (-0.46, 0.4), (-0.4, 0.86), (0.4, 0.86), (0.46, 0.4), (0.42, 0.02)], fill=tint(BROWN, 0.6), width=1.0)
    p.poly([(-0.25, 0.14), (0.25, 0.14), (0.25, 0.48), (-0.25, 0.48)], fill=tint(BROWN, 0.72), width=0.7)
    p.line([(-0.25, 0.4), (0.25, 0.4)], width=0.6)


def clock(c, x, y, r, hour=11):
    c.circle((x, y), r, color="ink", fill="white", width=1.0, n=40)
    for k in range(12):
        t = np.radians(30 * k)
        c.segment((x + 0.82 * r * np.cos(t), y + 0.82 * r * np.sin(t)), (x + 0.94 * r * np.cos(t), y + 0.94 * r * np.sin(t)), color="ink", width=0.5)
    t = np.radians(90 - 30 * hour)
    c.segment((x, y), (x + 0.5 * r * np.cos(t), y + 0.5 * r * np.sin(t)), color="accent", width=1.6)
    c.segment((x, y), (x, y + 0.76 * r), color="ink", width=1.0)


def person(c, x, y, s, hat="wide", top=None, legs=None, feet="shoes", jacket=False, mirror=False, book=True):
    """A person in front view, one unit tall, the feet at (x, y). `hat` is wide, cone, cap or none; `feet` is shoes, boots or
    socks (trousers tucked in)."""
    p = Pen(c, x, y, s, mirror=mirror)
    top = top or tint(BLUE, 0.6)
    legs = legs or tint(BROWN, 0.55)
    for m in (-1, 1):
        p.poly([(0.012 * m, 0.48), (0.125 * m, 0.48), (0.105 * m, 0.05), (0.03 * m, 0.05)], fill=legs, width=0.7)
        if feet == "boots":
            p.poly([(0.022 * m, 0.24), (0.122 * m, 0.24), (0.115 * m, 0.05), (0.16 * m, 0.0), (0.02 * m, 0.0)], fill=tint(GREEN, 0.0), width=0.7)
        else:
            if feet == "socks":
                p.poly([(0.024 * m, 0.19), (0.12 * m, 0.19), (0.105 * m, 0.04), (0.03 * m, 0.04)], fill=tint(RED, 0.55), width=0.7)
                for h in (0.09, 0.13, 0.17):
                    p.line([(0.028 * m, h), (0.112 * m, h)], width=0.5)
            p.poly([(0.022 * m, 0.055), (0.11 * m, 0.055), (0.16 * m, 0.02), (0.16 * m, 0.0), (0.022 * m, 0.0)], fill=tint("ink", 0.25), width=0.6)
    # the arm that hangs, then the body
    p.poly([(-0.12, 0.79), (-0.17, 0.76), (-0.215, 0.5), (-0.155, 0.49), (-0.115, 0.66)], fill=top, width=0.7)
    p.disc(-0.187, 0.475, 0.03, fill=SKIN, color="ink")
    p.blob([(-0.13, 0.47), (-0.14, 0.64), (-0.145, 0.78), (-0.06, 0.815), (0.06, 0.815), (0.145, 0.78), (0.14, 0.64), (0.13, 0.47)], fill=top, width=0.8)
    if jacket:
        p.line([(0, 0.81), (0, 0.46)], width=0.8)
        for m in (-1, 1):
            p.line([(0.05 * m, 0.56), (0.11 * m, 0.57)], width=0.7)
            p.line([(0, 0.76), (0.05 * m, 0.815)], width=0.7)
    if book:
        p.poly([(0.0, 0.58), (0.13, 0.6), (0.11, 0.73), (-0.02, 0.71)], fill="white", width=0.7)
        p.poly([(0.12, 0.79), (0.17, 0.76), (0.215, 0.6), (0.11, 0.6), (0.11, 0.65), (0.14, 0.66)], fill=top, width=0.7)
        p.disc(0.1, 0.625, 0.03, fill=SKIN, color="ink")
    else:
        p.poly([(0.12, 0.79), (0.17, 0.76), (0.215, 0.5), (0.155, 0.49), (0.115, 0.66)], fill=top, width=0.7)
        p.disc(0.187, 0.475, 0.03, fill=SKIN, color="ink")
    p.poly([(-0.03, 0.79), (0.03, 0.79), (0.03, 0.85), (-0.03, 0.85)], fill=SKIN, width=0.6)
    p.blob([(-0.075, 0.93), (-0.06, 0.86), (0.0, 0.83), (0.06, 0.86), (0.075, 0.93), (0.05, 0.995), (0.0, 1.01), (-0.05, 0.995)], fill=SKIN, width=0.8)
    for m in (-1, 1):
        p.disc(0.028 * m, 0.92, 0.009, n=8)
    p.line([(-0.022, 0.875), (0.0, 0.868), (0.022, 0.875)], width=0.6)
    if hat == "wide":
        p.blob([(-0.17, 0.945), (-0.08, 0.98), (0.08, 0.98), (0.17, 0.945), (0.08, 0.945), (-0.08, 0.945)], fill=tint(BROWN, 0.7), width=0.7)
        p.blob([(-0.075, 0.97), (-0.06, 1.04), (0.0, 1.06), (0.06, 1.04), (0.075, 0.97), (0.0, 0.96)], fill=tint(BROWN, 0.7), width=0.7)
    elif hat == "cone":
        p.poly([(-0.2, 0.93), (0.0, 1.1), (0.2, 0.93), (0.08, 0.955), (-0.08, 0.955)], fill=tint(BROWN, 0.75), width=0.8)
        for a in (-0.1, 0.0, 0.1):
            p.line([(0.0, 1.09), (a, 0.96)], width=0.4)
    elif hat == "cap":
        p.blob([(-0.08, 0.955), (-0.07, 1.02), (0.0, 1.05), (0.07, 1.02), (0.08, 0.955)], fill=tint(RED, 0.2), width=0.7)
        p.poly([(-0.02, 0.965), (0.14, 0.965), (0.14, 0.945), (0.02, 0.94)], fill=tint(RED, 0.1), width=0.6)
    else:
        p.blob([(-0.082, 0.93), (-0.08, 1.0), (0.0, 1.04), (0.08, 1.0), (0.082, 0.93), (0.05, 0.985), (-0.03, 0.985)], fill="ink", width=0.5)


def cloud(c, x, y, s, fill=None):
    p = Pen(c, x, y, s)
    p.blob([(-0.5, -0.14), (-0.54, 0.04), (-0.36, 0.12), (-0.26, 0.28), (0.0, 0.3), (0.14, 0.2), (0.36, 0.22), (0.52, 0.04), (0.46, -0.14), (0.0, -0.17)],
           fill=fill or tint("ink", 0.7), width=0.8)


def bolt(c, x, y, s):
    Pen(c, x, y, s).poly([(0.06, 0.5), (-0.16, 0.0), (0.0, 0.03), (-0.1, -0.46), (0.2, 0.14), (0.04, 0.1), (0.18, 0.5)], fill=tint(RED, 0.25), width=0.7)


def sun(c, x, y, r):
    for k in range(10):
        t = np.radians(36 * k)
        c.segment((x + 1.25 * r * np.cos(t), y + 1.25 * r * np.sin(t)), (x + 1.65 * r * np.cos(t), y + 1.65 * r * np.sin(t)), color="ink", width=0.8)
    c.circle((x, y), r, color="ink", fill=tint(RED, 0.55), width=0.8, n=30)


def boxed(c, x0, y0, x1, y1, fill="white", width=0.8, color="ink"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)
