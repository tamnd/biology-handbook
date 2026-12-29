"""Helpers shared by the figures of A2, Chapter 5, "Muscles". One unit of a drawing is one inch on the page.

The bones of the arm come from the shared outlines of the body (side view), turned about the hinge of the elbow. The skin and the two muscles are drawn by hand around them, for the shape of a muscle changes when the joint turns.
"""

import math

import numpy as np

from _a2_body import outlines
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
MID = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
WORK = tint("accent", 0.22)      # a muscle that pulls
REST = tint("accent", 0.80)      # a muscle that lets go
SKIN = tint("membrane", 0.90)
BONE = "white"
HINGE = np.array([-8.0, 1114.0])       # the hinge of the elbow in the side view, mirrored so that the face looks to the right
LIE = math.degrees(math.atan2(-226, 46))      # the direction of the forearm in the outlines


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def curve(pts, n=80):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(pts, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def tube(pts, wide, n=80):
    """A closed outline around a smooth line, with the widths at equal steps along it."""
    p = curve(pts, n)
    return sh.tube(p, np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(wide)), wide))


def spindle(pts, wide, ends=0.16, tendon=0.07, n=100, lift=0.0):
    """A muscle with its two tendons along a smooth line: wide is the width of the belly, ends the part of the length that is tendon at each end."""
    p = curve(pts, n)
    t = np.linspace(0, 1, n)
    b = np.clip((t - ends) / (1 - 2 * ends), 0, 1)
    v = tendon * wide + (1 - tendon) * wide * np.sin(math.pi * b) ** 0.75
    if lift:
        p = p + sh.normals(p) * (lift * v / 2)[:, None]
    return sh.tube(p, v), sh.tube(p, np.full(n, tendon * wide))


class Arm:
    """An arm from the side, with the face to the right. The hinge of the elbow lies at E, one mm is s units; up is the direction from the elbow to the shoulder and fore the direction from the elbow to the hand, in degrees."""

    def __init__(self, c, E, s, up=90.0, fore=0.0):
        self.c, self.E, self.s, self.upa, self.fora = c, np.asarray(E, float), s, up, fore

    def _at(self, deg, side, u, v):
        a = math.radians(deg)
        d = np.array([math.cos(a), math.sin(a)])
        return self.E + self.s * (u * d + v * side * np.array([-d[1], d[0]]))

    def u(self, u, v=0.0):
        """A point of the upper arm: u mm from the hinge towards the shoulder, v mm to the front."""
        return self._at(self.upa, -1, u, v)

    def f(self, u, v=0.0):
        """A point of the forearm: u mm from the hinge towards the hand, v mm to the front (the side of the biceps)."""
        return self._at(self.fora, 1, u, v)

    def bone(self, name, turn, fill=BONE, width=0.7):
        a = math.radians(turn)
        m = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        for shape in outlines(name, "side", "left"):
            q = (shape[0] * [-1, 1] - HINGE) @ m.T
            self.c.polygon(self.E + self.s * q, fill=fill, color="ink", width=width)

    def skin(self, more=(), upper=300.0, wide=(100, 104, 100, 92, 78), low=(78, 86, 76, 58, 44), wrist=235.0, fill=SKIN, width=1.1, edge="ink"):
        s = self.s
        parts = [tube([self.u(upper), self.u(upper / 2), self.u(0, -2)], np.array(wide) * s), tube([self.f(0, -2), self.f(wrist / 2), self.f(wrist)], np.array(low) * s), oval(*self.f(0, -3), 41 * s), *more]
        self.c.polygon(sh.union(parts, grain=2.5 * s, blend=2.0), fill=fill, color=edge, width=width)

    def bones(self, hand=False, scapula=False, width=0.7):
        if scapula:
            self.bone("skeleton/scapula", self.upa - 90, width=width)
        self.bone("skeleton/humerus", self.upa - 90, width=width)
        self.bone("skeleton/radius", self.fora - LIE, width=width)
        self.bone("skeleton/ulna", self.fora - LIE, width=width)
        if hand:
            self.bone("skeleton/hand-bones", self.fora - LIE, width=width)

    def biceps(self, wide=48.0, fill=WORK, ends=0.16, bow=12.0, width=0.9, lift=0.0):
        """The muscle on the front, from the shoulder to the forearm 47 mm from the hinge."""
        pts = [self.u(288, 14), self.u(170, 16 + bow), self.f(47, 8)]
        return self._muscle(pts, wide, fill, ends, width, lift)

    def triceps(self, wide=36.0, fill=REST, ends=0.14, bow=8.0, width=0.9, lift=0.0):
        """The muscle on the back, from high on the bone of the upper arm to the point of the elbow."""
        pts = [self.u(255, -10), self.u(140, -22 - bow), self.f(-13, -19)]
        return self._muscle(pts, wide, fill, ends, width, lift)

    def _muscle(self, pts, wide, fill, ends, width, lift):
        belly, cord = spindle(pts, wide * self.s, ends, 0.13, lift=lift)
        self.c.polygon(belly, fill=fill, color="ink", width=width)
        return pts

    def cut(self, u=316.0, half=78.0, more=130.0):
        """End the arm at the shoulder with an open edge."""
        self.c.polygon([self.u(u, -half), self.u(u, half), self.u(u + more, half), self.u(u + more, -half)], fill="white", color=None)

    def fist(self):
        """The outline of a closed hand, for the skin."""
        a = math.radians(self.fora)
        m = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
        return self.f(275, 2) + (sh.blob(46, 41, rough=0, power=2.9) @ m) * self.s

    def fingers(self, width=0.8):
        """The lines of a closed hand: the thumb and the fingers behind it."""
        self.c.spline([self.f(243, -12), self.f(262, -4), self.f(280, 8), self.f(283, 20), self.f(274, 24), self.f(258, 14), self.f(246, 12)], color="ink", width=width)
        for v in (27, 13, -2):
            self.c.spline([self.f(300, v), self.f(311, v + 0.5), self.f(319 - abs(v - 5) * 0.12, v)], color="ink", width=width)

    def hinge(self, r=6.0):
        self.c.circle(self.E, r * self.s, fill="ink", color="white", width=0.8)


def mug(c, x, y, wide, tall, handle=-1, fill="white", drink=None):
    """A mug with its middle at (x, y). The handle is on the left (-1) or the right (1)."""
    a, b = wide / 2, tall / 2
    c.spline([(x + handle * a * 0.95, y + b * 0.6), (x + handle * (a + 0.30 * wide), y + b * 0.45), (x + handle * (a + 0.30 * wide), y - b * 0.45), (x + handle * a * 0.95, y - b * 0.6)], color="ink", width=3.4)
    c.spline([(x + handle * a * 0.95, y + b * 0.6), (x + handle * (a + 0.30 * wide), y + b * 0.45), (x + handle * (a + 0.30 * wide), y - b * 0.45), (x + handle * a * 0.95, y - b * 0.6)], color="white", width=1.4)
    c.rounded_rect(x - a, y - b, x + a, y + b, 0.12 * wide, fill=fill, color="ink", width=1.1)
    if drink:
        c.polygon([(x - a * 0.86, y + b * 0.62), (x + a * 0.86, y + b * 0.62), (x + a * 0.86, y + b * 0.78), (x - a * 0.86, y + b * 0.78)], fill=drink, color=None)


THICK, THIN = 1.5, 1.0      # micrometres, as in the text (muscle of a frog, rounded)


def sarcomere(c, x, y, k, long, tall, rows=4, thin=THIN, band=True, end=1.8, width=1.0):
    """One sarcomere with its middle at (x, y). k is the scale in inches for one micrometre and tall its height in inches. The thick filaments lie in the middle, the thin ones come from the two ends."""
    z, d = k * long / 2, tall / rows
    m = k * THICK / 2
    if band:
        c.polygon([(x - m, y - tall / 2), (x + m, y - tall / 2), (x + m, y + tall / 2), (x - m, y + tall / 2)], fill=tint("accent", 0.80), color=None)
    for i in range(rows + 1):
        v = y + (i - rows / 2) * d * 0.90
        g = 0.10 * d if 2 * thin > long else 0.0
        for s in (-1, 1):
            c.segment((x + s * z, v + s * g), (x + s * (z - k * thin), v + s * g), color="ink", width=width)
    for i in range(rows):
        v = y + (i - (rows - 1) / 2) * d * 0.90
        c.segment((x - m, v), (x + m, v), color="accent", width=2.6 * width)
    for s in (-1, 1):
        c.segment((x + s * z, y - tall / 2), (x + s * z, y + tall / 2), color="ink", width=end)


def hexes(rows, d):
    """Places of round fibres in a close pattern, with their middle at (0, 0)."""
    pts = []
    for j in range(-rows, rows + 1):
        n = 2 * rows + 1 - abs(j)
        pts += [((i - (n - 1) / 2) * d, j * d * 0.866) for i in range(n)]
    return np.array(pts)


def cell(c, x, y, r, fill, color="ink", width=0.9):
    """A nerve cell with a few short branches."""
    for k, a in enumerate((70, 125, 180, 235, 290)):
        t = math.radians(a)
        e = np.array([x + 1.9 * r * math.cos(t), y + 1.9 * r * math.sin(t)])
        c.path([(x, y), e], color=color, width=1.6)
        for d in (-25, 25):
            u = math.radians(a + d)
            c.path([e, e + 0.6 * r * np.array([math.cos(u), math.sin(u)])], color=color, width=0.8)
    c.circle((x, y), r, fill=fill, color=color, width=width)
    c.circle((x, y), 0.32 * r, fill="white", color=color, width=0.6)


def small_arm(c, x, y, s, up=92, fore=38, front=WORK, back=REST, bones=True):
    """A small arm with its two muscles, for the map and the summary."""
    a = Arm(c, (x, y), s, up=up, fore=fore)
    a.skin([a.fist()], upper=280, wide=(124, 118, 122, 104, 80), width=0.9)
    if bones:
        a.bones(width=0.4)
    a.triceps(32, back, width=0.6, bow=6)
    a.biceps(54, front, ends=0.19, bow=16, width=0.6)
    a.cut(250)
    return a
