"""Shared helpers for the figures of E1, chapter 3, Evidence for common descent. The drawings are our own and schematic.

Each schematic figure is drawn in inches: the window of the canvas has the size of the picture. One colour keeps one
meaning in all figures with bones:
    series1  the bone of the upper arm (humerus)
    series2  the radius
    series3  the ulna
    series4  the bones of the wrist
    series5  the bones of the hand and the fingers
    grey     a bone with no partner in the other limbs, a fin ray, the outline of the skin
"""

import math

import numpy as np

from bhb.figlib import tint

CODE = "E1"

UPPER, RADIUS, ULNA, WRIST, HAND = "series1", "series2", "series3", "series4", "series5"
PALE = {UPPER: 0.45, RADIUS: 0.45, ULNA: 0.45, WRIST: 0.35, HAND: 0.55}


def w(frac):
    """The width in inches of a figure that takes this share of the text block."""
    return round(frac * 5.35 - 0.06, 2)


def fill_of(color):
    return tint(color, PALE.get(color, 0.6))


def bone(c, p, q, end, shaft=None, color=HAND, end2=None, width=0.6, fill=None):
    """A long bone from p to q. end and end2 are the half widths of its two ends, shaft that of its middle."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    end2 = end if end2 is None else end2
    shaft = 0.6 * min(end, end2) if shaft is None else shaft
    d = q - p
    n = float(np.hypot(*d))
    u = d / n
    v = np.array([-u[1], u[0]])
    ts = [0.0, 0.03, 0.10, 0.22, 0.5, 0.78, 0.90, 0.97, 1.0]

    def half(t):
        e = end if t < 0.5 else end2
        s = abs(2 * t - 1)
        base = shaft + (e - shaft) * s ** 3
        return base * (0.62 if t in (0.0, 1.0) else 0.92 if t in (0.03, 0.97) else 1.0)

    left = [p + d * t + v * half(t) for t in ts]
    right = [p + d * t - v * half(t) for t in reversed(ts)]
    c.spline(left + right, color=color, width=width, closed=True, fill=fill or fill_of(color))


def pebble(c, x, y, rx, ry=None, color=WRIST, turn=0.0, width=0.6, fill=None):
    """A short bone, as those of the wrist."""
    ry = rx if ry is None else ry
    a = math.radians(turn)
    pts = []
    for k in range(10):
        t = 2 * math.pi * k / 10
        r = 1 + 0.06 * math.sin(3 * t + x * 7)
        u, v = rx * r * math.cos(t), ry * r * math.sin(t)
        pts.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    c.spline(pts, color=color, width=width, closed=True, fill=fill or fill_of(color))


def chain(c, start, angles, lengths, r, color=HAND, gap=0.012, taper=0.93):
    """Bones in a row, from start. angles in degrees from straight down, positive to the right. Gives the end."""
    p = np.asarray(start, float)
    if not isinstance(angles, (list, tuple)):
        angles = [angles] * len(lengths)
    for a, n in zip(angles, lengths):
        u = np.array([math.sin(math.radians(a)), -math.cos(math.radians(a))])
        q = p + u * n
        bone(c, p, q, r, color=color)
        p = q + u * gap
        r *= taper
    return p


def claw(c, p, angle, n, r, color="muted"):
    """A claw or nail at the end of a digit."""
    a = math.radians(angle)
    u = np.array([math.sin(a), -math.cos(a)])
    v = np.array([-u[1], u[0]])
    p = np.asarray(p, float)
    pts = [p + v * r, p + u * n * 0.55 + v * r * 0.85, p + u * n, p + u * n * 0.5 - v * r * 0.75, p - v * r]
    c.spline(pts, color=color, width=0.6, closed=True, fill="white")


def swatch(c, x, y, color, s=0.055):
    c.rounded_rect(x - s, y - s, x + s, y + s, 0.02, color=color, width=0.7, fill=fill_of(color))


def chromosome(c, x0, x1, y, h, cen=None, color="series1", fill=None, pinch=0.45, width=0.8, k=0.55):
    """A horizontal chromosome from x0 to x1 at the height y, half height h, with a waist at the centromere cen
    (x0, x1 of the waist)."""
    fill = fill or tint(color, k)
    e = min(h * 0.9, 0.03 * abs(x1 - x0)) if cen is None else 0.0
    if cen is None:
        c.rounded_rect(x0, y - h, x1, y + h, h * 0.9, color=color, width=width, fill=fill)
        return e
    a, b = cen
    m = 0.5 * (a + b)
    return a, b, m


class Scaled:
    """A canvas that draws closed curves at the scale k about the point at. For a part that needs another size."""

    def __init__(self, c, at, k):
        self.c, self.at, self.k = c, np.asarray(at, float), k

    def spline(self, pts, **kw):
        self.c.spline([tuple(self.at + self.k * (np.asarray(p, float) - self.at)) for p in pts], **kw)
