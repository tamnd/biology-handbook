"""Helpers shared by the figures of F5, Chapter 8, "Rhythms": the delay equations and the ring of three genes, solved
with the Runge-Kutta step, the counts of the blowflies, a fly, a tube, and axes on a sheet on which one unit is one
inch of the print."""

import csv
import math
import os

from bhb.figlib import physics as ph
from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = "F5"
FLIES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "blowflies", "extract")
PAD = 0.12                 # inches, the two margins of the canvas together


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the window of a canvas with aspect="equal", so that one unit is one inch."""
    c.view(0, width - PAD, 0, height - PAD)


def words(c, x, y, text, pos="center", color="ink"):
    """One line of words; the strut keeps the lines of both languages at one height."""
    c.text((x, y), "\\strut " + text, pos=pos, color=color, gap=0)


def axes(c, xr, yr, box, xticks, yticks, xname="", yname="", over=0.1, drop=0.3, fx=None, fy=None):
    """The axes of a graph whose data range fills the box (x0, y0, x1, y1) of the sheet. A tick is a pair (value,
    words). The name of the level axis stands under it, and that of the upright axis over its arrow. fx and fy bend
    the scale, as for a logarithm."""
    fx, fy = fx or (lambda q: q), fy or (lambda q: q)
    f = ph.Frame(c, [fx(q) for q in xr], [fy(q) for q in yr], box=box)
    x0, y0, x1, y1 = box
    c.segment((x0, y0), (x1 + over, y0), width=0.6, arrow="->")
    c.segment((x0, y0), (x0, y1 + over), width=0.6, arrow="->")
    for t, text in xticks:
        p = f(fx(t), fy(yr[0]))
        c.tick(p, (0, 1))
        c.text(p, text, pos="below", size="footnotesize", gap=2.6, tick=True)
    for t, text in yticks:
        p = f(fx(xr[0]), fy(t))
        c.tick(p, (1, 0))
        c.text(p, text, pos="left", size="footnotesize", gap=2.6, tick=True)
    if xname:
        words(c, (x0 + x1) / 2, y0 - drop, xname)
    if yname:
        words(c, x0 - 0.1, y1 + over + 0.1, yname, pos="right")
    return lambda x, y: tuple(float(q) for q in f(fx(x), fy(y)))


def flies():
    """The days and the counts of the cage, day 0 to day 358."""
    with open(os.path.join(FLIES, "adults.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [int(r["day"]) for r in rows], [int(r["adults"]) for r in rows]


def late(rate, start, delay, until, m=100):
    """dx/dt = rate(x now, x one delay ago), from a constant past. Gives the times and the values."""
    h = delay / m
    x = [float(start)] * (m + 1)
    for j in range(m, m + round(until / h)):
        a, b = x[j - m], x[j - m + 1]
        y, half = x[j], (a + b) / 2
        k1 = rate(y, a)
        k2 = rate(y + h / 2 * k1, half)
        k3 = rate(y + h / 2 * k2, half)
        k4 = rate(y + h * k3, b)
        x.append(y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
    return [h * i for i in range(len(x) - m)], x[m:]


def late_logistic(r, until, start=0.1):
    """dN/dt = r N (1 - N(one delay ago)), with N in units of K and the time in delays."""
    return late(lambda y, z: r * y * (1 - z), start, 1.0, until)


def fly_model(until, start=948.0):
    """The equation of the blowflies with the fitted numbers of the program pomp: flies against days."""
    return late(lambda y, z: 3.2838 * z * math.exp(-z / 679.94) - 0.16073 * y, start, 14.0, until, 140)


def ring(until, n=3, alpha=20.0, start=(1.0, 1.5, 2.0), h=0.02):
    """Three repressors in a ring, dp_i/dt = alpha / (1 + p_before^n) - p_i, with the time in lifetimes."""
    def rate(p):
        return [alpha / (1 + p[i - 1] ** n) - p[i] for i in range(3)]
    p, out = list(start), [list(start)]
    for _ in range(round(until / h)):
        k1 = rate(p)
        k2 = rate([a + h / 2 * b for a, b in zip(p, k1)])
        k3 = rate([a + h / 2 * b for a, b in zip(p, k2)])
        k4 = rate([a + h * b for a, b in zip(p, k3)])
        p = [a + h / 6 * (q + 2 * r + 2 * s + t) for a, q, r, s, t in zip(p, k1, k2, k3, k4)]
        out.append(p)
    return [h * i for i in range(len(out))], out


def smooth(points, n=8, closed=True):
    """Points on a smooth line through the points."""
    out, m = [], len(points)
    for i in range(m if closed else m - 1):
        def at(k, i=i):
            return points[(i + k) % m] if closed else points[min(max(i + k, 0), m - 1)]
        p0, p1, p2, p3 = (at(k) for k in (-1, 0, 1, 2))
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[d] + (p2[d] - p0[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t
                             + (3 * p1[d] - p0[d] - 3 * p2[d] + p3[d]) * t ** 3) for d in (0, 1)))
    return out if closed else out + [points[-1]]


def turned(pts, x, y, k, angle=0.0):
    """Points of a drawing about (0, 0), made k times as large, turned by the angle in degrees and moved to (x, y)."""
    s, q = math.sin(math.radians(angle)), math.cos(math.radians(angle))
    return [(x + k * (a * q - b * s), y + k * (a * s + b * q)) for a, b in pts]


def blowfly(c, x, y, k, angle=0.0, width=0.7, legs=True):
    """A blowfly from above with its head to the right; k is the length of head and body together."""
    def at(pts):
        return turned(pts, x, y, k, angle)

    def oval(cx, cy, a, b):
        return at([(cx + a * math.cos(t * math.pi / 18), cy + b * math.sin(t * math.pi / 18)) for t in range(36)])
    if legs:
        for side in (1, -1):
            for leg in (((0.18, 0.1), (0.26, 0.3), (0.42, 0.36)), ((0.1, 0.12), (0.08, 0.36), (0.12, 0.52)),
                        ((0.02, 0.1), (-0.12, 0.34), (-0.26, 0.5))):
                c.path(at([(a, side * b) for a, b in leg]), color="ink", width=width)
    c.polygon(oval(-0.24, 0, 0.26, 0.17), fill=tint("ink", 0.45), color="ink", width=width)
    c.polygon(oval(0.12, 0, 0.17, 0.155), fill=tint("ink", 0.6), color="ink", width=width)
    c.polygon(oval(0.36, 0, 0.09, 0.14), fill=tint("ink", 0.75), color="ink", width=width)
    for side in (1, -1):
        c.polygon(oval(0.385, side * 0.085, 0.055, 0.06), fill=tint("ink", 0.25), color="ink", width=0.6 * width)
        wing = [(0.12, 0.1), (0.0, 0.24), (-0.22, 0.36), (-0.46, 0.37), (-0.55, 0.28), (-0.4, 0.17), (-0.14, 0.09)]
        c.polygon(at(smooth([(a, side * b) for a, b in wing], 6)), fill="white", color="ink", width=width)
        c.path(at([(0.08, side * 0.12), (-0.16, side * 0.25), (-0.44, side * 0.31)]), color="muted", width=0.5 * width)


def tube(c, x, y, h, level=0.5, width=1.0):
    """A small plastic tube with a pointed end and a closed lid; (x, y) is its tip and h its height."""
    r, top = 0.16 * h, y + level * h
    low = [(x - r, y + 0.4 * h), (x - 0.35 * r, y + 0.03 * h), (x, y), (x + 0.35 * r, y + 0.03 * h), (x + r, y + 0.4 * h)]
    c.polygon([(x - r, top), *low, (x + r, top)], fill=tint("ink", 0.88), color=None)
    c.path([(x - r, top), (x + r, top)], color="muted", width=0.6 * width)
    c.path([(x - r, y + 0.86 * h), *low, (x + r, y + 0.86 * h)], color="ink", width=width)
    for half, a, b in ((1.25, 0.86, 0.91), (1.05, 0.91, 0.97)):
        c.polygon([(x - half * r, y + a * h), (x + half * r, y + a * h), (x + half * r, y + b * h),
                   (x - half * r, y + b * h)], color="ink", width=width, fill="white")


def state(c, x, y, text, wide=0.8, high=0.32, fill="white"):
    """A state variable: a box with round corners about (x, y)."""
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.07, color="ink", width=1.0, fill=fill)
    words(c, x, y, text)


def six(c, x, y, r, width=0.9, dots=0):
    """KaiC from above: a ring of six parts, of which `dots` carry a phosphate."""
    for k in range(6):
        a = math.radians(60 * k + 30)
        p = (x + r * math.cos(a), y + r * math.sin(a))
        c.circle(p, 0.5 * r, color="ink", width=width, fill=tint("ink", 0.85))
        if k < dots:
            c.point(p, r=1.7, color="accent")


# ------------------------------------------------------------------------------------------ the map of the chapter
RADIUS = 0.27              # the circle of a stop, in inches
WIDTH = 4.72               # the length of the path of one row, in inches
ROW = 1.24                 # from one row to the next
FIT = 0.33                 # an icon draws in a circle of this radius


class Zoom:
    """A canvas on which an icon draws about (0, 0): lengths are multiplied by k and moved to (x, y)."""

    def __init__(self, c, x, y, k):
        self.c, self.x, self.y, self.k = c, x, y, k

    def at(self, p):
        return self.x + self.k * float(p[0]), self.y + self.k * float(p[1])

    def dot(self, p, **kw):
        self.c.point(self.at(p), **kw)

    def text(self, p, *a, **kw):
        self.c.text(self.at(p), *a, **kw)

    def path(self, pts, **kw):
        self.c.path([self.at(p) for p in pts], **kw)

    def polygon(self, pts, **kw):
        self.c.polygon([self.at(p) for p in pts], **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self.at(p), self.k * r, **kw)


def path_map(c, stops):
    """The map of a chapter: a path in two rows. A stop is (icon, lines of the title)."""
    n = (len(stops) + 1) // 2
    for row in range(2):
        y = -ROW * row
        c.path([(0, y), (WIDTH, y)], color="muted", width=1.2, arrow="->")
        part = stops[:n] if row == 0 else stops[n:]
        for k, (icon, title) in enumerate(part):
            x = (WIDTH - 0.1) * (k + 0.5) / len(part)
            c.point((x, y), color="ink", r=2.2)
            c.circle((x, y + 0.5), RADIUS, color="muted", width=0.8, fill=tint("ink", 0.95), layer=FILL)
            icon(Zoom(c, x, y + 0.5, RADIUS / FIT))
            c.text((x, y + 0.03), str(row * n + k + 1), pos="above", size="footnotesize", color="mutedtext", gap=1.6)
            for i, line in enumerate(title):
                c.text((x, y - 0.15 - 0.16 * i), "\\strut " + line)
