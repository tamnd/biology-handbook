"""Helpers shared by the figures of F5, Chapter 9, "Two species": runs of the equations of hunter and prey, a hare, a
lynx, and axes on a sheet on which one unit is one inch of the print."""

import csv
import math
import os

from bhb.figlib import physics as ph
from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = "F5"
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5")
PAD = 0.12                 # inches, the two margins of the canvas together
A, B, C, D = 0.8, 0.04, 0.5, 0.01      # the numbers of the example: hares, and lynx per 100 square kilometres
PREY, HUNTER = "series1", "series2"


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


def table(name, file):
    """The rows of a data set of this volume."""
    with open(os.path.join(DATA, name, "extract", file), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def furs():
    """Years, and thousands of pelts of hares and of lynx."""
    rows = table("hare-lynx-furs", "furs.csv")
    return ([int(r["year"]) for r in rows], [float(r["hare_thousand_pelts"]) for r in rows],
            [float(r["lynx_thousand_pelts"]) for r in rows])


def solve(rule, start, end, dt=0.01):
    """The states from time 0 to end in steps of dt, with the method of Runge and Kutta."""
    out, s = [tuple(start)], tuple(start)
    for _ in range(round(end / dt)):
        k1 = rule(*s)
        k2 = rule(*(q + dt / 2 * k for q, k in zip(s, k1)))
        k3 = rule(*(q + dt / 2 * k for q, k in zip(s, k2)))
        k4 = rule(*(q + dt * k for q, k in zip(s, k3)))
        s = tuple(q + dt / 6 * (p + 2 * m + 2 * n + r) for q, p, m, n, r in zip(s, k1, k2, k3, k4))
        out.append(s)
    return out


def pair(a=A, b=B, c=C, d=D, full=None, h=0.0):
    """The rates of change of prey and hunters; with full, the prey have a limit, and with h, a meal takes time."""
    def rule(x, y):
        catch = b * x * y / (1 + b * h * x)
        return a * x * (1 - x / full if full else 1.0) - catch, d / b * catch - c * y
    return rule


def heads(c, f, points, at, color="ink", width=1.1):
    """Arrow heads on a run, at the shares `at` of its points."""
    n = len(points)
    for s in at:
        i = int(s * n)
        j = i + 1
        p = f(*points[i])
        while math.dist(p, f(*points[j % n])) < 0.05:
            j += 1
        c.segment(p, f(*points[j % n]), color=color, width=width, arrow="->")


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


def hare(c, x, y, k, color="ink", width=0.9, fill="white"):
    """A snowshoe hare in a leap to the right; k is its length, and (x, y) the point on the snow under its middle."""
    def at(pts):
        return [(x + k * a, y + k * b) for a, b in pts]
    far = tint("ink", 0.85)
    # the legs of the far side
    c.polygon(at(smooth([(-0.24, 0.23), (-0.36, 0.13), (-0.52, 0.055), (-0.55, 0.02), (-0.47, 0.02), (-0.32, 0.085),
                         (-0.19, 0.15)])), fill=far, color=color, width=0.8 * width)
    c.polygon(at(smooth([(0.24, 0.22), (0.36, 0.14), (0.46, 0.07), (0.49, 0.03), (0.45, 0.02), (0.33, 0.09),
                         (0.2, 0.16)])), fill=far, color=color, width=0.8 * width)
    # tail, body and head
    c.circle(at([(-0.375, 0.33)])[0], 0.05 * k, fill=fill, color=color, width=0.8 * width)
    body = [(-0.36, 0.29), (-0.33, 0.39), (-0.22, 0.445), (-0.08, 0.43), (0.06, 0.40), (0.18, 0.405), (0.25, 0.45),
            (0.32, 0.50), (0.41, 0.485), (0.475, 0.42), (0.47, 0.375), (0.41, 0.35), (0.34, 0.33), (0.31, 0.25),
            (0.24, 0.18), (0.1, 0.17), (-0.05, 0.19), (-0.2, 0.17), (-0.31, 0.2)]
    c.polygon(at(smooth(body)), fill=fill, color=color, width=width)
    # ears, laid back
    for ear in ([(0.35, 0.49), (0.27, 0.58), (0.15, 0.65), (0.105, 0.645), (0.13, 0.59), (0.23, 0.50), (0.3, 0.47)],
                [(0.375, 0.495), (0.33, 0.60), (0.235, 0.70), (0.185, 0.71), (0.195, 0.65), (0.27, 0.54),
                 (0.325, 0.48)]):
        c.polygon(at(smooth(ear)), fill=fill, color=color, width=0.9 * width)
    c.path(at([(0.192, 0.69), (0.19, 0.705), (0.205, 0.71), (0.225, 0.70)]), color=color, width=2.2 * width)
    # the legs of the near side: the long hind foot, and a fore leg
    c.polygon(at(smooth([(-0.17, 0.33), (-0.09, 0.25), (-0.13, 0.17), (-0.25, 0.10), (-0.37, 0.035), (-0.42, 0.0),
                         (-0.33, -0.01), (-0.2, 0.03), (-0.3, 0.13), (-0.33, 0.23), (-0.27, 0.32)])), fill=fill,
              color=color, width=width)
    c.polygon(at(smooth([(0.2, 0.25), (0.3, 0.16), (0.37, 0.07), (0.41, 0.0), (0.355, -0.01), (0.27, 0.07),
                         (0.15, 0.17)])), fill=fill, color=color, width=width)
    # eye, nose and whiskers
    c.circle(at([(0.395, 0.435)])[0], 0.016 * k, fill=color, color=None)
    c.circle(at([(0.472, 0.405)])[0], 0.009 * k, fill=color, color=None)


def lynx(c, x, y, k, color="ink", width=0.9, fill="white", spots=True):
    """A Canada lynx in a trot to the right; k is its length, and (x, y) the point on the snow under its middle."""
    def at(pts):
        return [(x + k * a, y + k * b) for a, b in pts]
    far = tint("ink", 0.85)
    # the legs of the far side
    c.polygon(at(smooth([(-0.28, 0.33), (-0.30, 0.2), (-0.25, 0.1), (-0.255, 0.03), (-0.2, 0.0), (-0.14, 0.015),
                         (-0.17, 0.06), (-0.18, 0.15), (-0.14, 0.27)])), fill=far, color=color, width=0.8 * width)
    c.polygon(at(smooth([(0.13, 0.33), (0.1, 0.18), (0.04, 0.09), (0.0, 0.05), (0.03, 0.02), (0.09, 0.035),
                         (0.17, 0.14), (0.23, 0.3)])), fill=far, color=color, width=0.8 * width)
    # the short tail with its black tip
    c.polygon(at(smooth([(-0.36, 0.53), (-0.43, 0.54), (-0.475, 0.51), (-0.46, 0.475), (-0.38, 0.47)])), fill=fill,
              color=color, width=width)
    c.polygon(at(smooth([(-0.44, 0.537), (-0.475, 0.51), (-0.46, 0.475), (-0.43, 0.476)])), fill=color, color=None)
    # body and legs of the near side
    body = [(-0.37, 0.5), (-0.3, 0.575), (-0.18, 0.575), (-0.02, 0.53), (0.12, 0.535), (0.21, 0.565), (0.3, 0.5),
            (0.32, 0.4), (0.3, 0.28), (0.33, 0.16), (0.37, 0.07), (0.42, 0.03), (0.4, 0.0), (0.32, 0.0),
            (0.27, 0.05), (0.22, 0.17), (0.17, 0.3), (0.05, 0.325), (-0.1, 0.335), (-0.17, 0.29), (-0.26, 0.21),
            (-0.32, 0.13), (-0.375, 0.05), (-0.37, 0.0), (-0.46, 0.005), (-0.47, 0.05), (-0.41, 0.14),
            (-0.375, 0.25), (-0.385, 0.38)]
    c.polygon(at(smooth(body)), fill=fill, color=color, width=width)
    # ears with tufts, then the head with its ruff, carried low
    def up(pts):
        return at([(a + 0.02 + 0.06 * (a - 0.35), b - 0.07 + 0.06 * (b - 0.6)) for a, b in pts])

    for ear in ([(0.255, 0.70), (0.245, 0.82), (0.33, 0.755)], [(0.37, 0.765), (0.43, 0.84), (0.44, 0.71)]):
        c.polygon(up(ear), fill=fill, color=color, width=0.9 * width)
    for tuft in ([(0.245, 0.815), (0.225, 0.885)], [(0.43, 0.835), (0.44, 0.905)]):
        c.path(up(tuft), color=color, width=1.9 * width)
    head = [(0.27, 0.73), (0.345, 0.775), (0.425, 0.745), (0.47, 0.68), (0.505, 0.62), (0.49, 0.575), (0.44, 0.555),
            (0.415, 0.52), (0.385, 0.455), (0.345, 0.51), (0.29, 0.475), (0.265, 0.535), (0.215, 0.545),
            (0.235, 0.64)]
    c.polygon(up(smooth(head)), fill=fill, color=color, width=width)
    c.circle(up([(0.415, 0.66)])[0], 0.016 * k, fill=color, color=None)
    c.circle(up([(0.498, 0.605)])[0], 0.013 * k, fill=color, color=None)
    c.path(up([(0.495, 0.585), (0.455, 0.578), (0.43, 0.592)]), color=color, width=0.7 * width)
    if spots:
        for a, b in ((-0.27, 0.48), (-0.17, 0.5), (-0.06, 0.46), (0.05, 0.48), (-0.22, 0.4), (-0.1, 0.4), (0.02, 0.4),
                     (-0.32, 0.41), (0.13, 0.46), (-0.29, 0.31)):
            c.circle(at([(a, b)])[0], 0.009 * k, fill="muted", color=None)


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
