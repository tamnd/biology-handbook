"""Helpers shared by the figures of F5, Chapter 14, "Fitting": the rates of 1913 and their fits, axes on a sheet on
which one unit is one inch of the print, a tube, a crane, and the map of the chapter."""

import csv
import math
import os

from bhb.figlib import physics as ph
from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))      # F5; the word itself would name all of data/F5/
RATES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "M1", "michaelis-menten-1913",
                     "extract")
PAD = 0.12                 # inches, the two margins of the canvas together
SIGMA2 = 0.452             # the variance of one rate of experiment 1, from the text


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


def tubes(experiment=1):
    """The sugar in mmol/L and the rates in millidegrees per minute, from thin to thick."""
    with open(os.path.join(RATES, "rates.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["experiment"] == str(experiment)]
    pts = sorted((1000 * float(r["sucrose_mol_per_l"]), 1000 * float(r["rate_deg_per_min"])) for r in rows)
    return [p[0] for p in pts], [p[1] for p in pts]


def rate(s, top, half):
    return top * s / (half + s)


def best_top(s, v, half):
    """The best top speed for a half point, and the misfit."""
    h = [q / (half + q) for q in s]
    top = sum(a * b for a, b in zip(v, h)) / sum(b * b for b in h)
    return top, sum((a - top * b) ** 2 for a, b in zip(v, h))


def fit(s, v, lo=0.5, hi=500.0, steps=36):
    """The best top speed and half point: a coarse search on a logarithmic scale, then thirds."""
    a, b = math.log(lo), math.log(hi)
    xs = [a + (b - a) * i / steps for i in range(steps + 1)]
    i = min(range(steps + 1), key=lambda j: best_top(s, v, math.exp(xs[j]))[1])
    a, b = xs[max(i - 1, 0)], xs[min(i + 1, steps)]
    for _ in range(26):
        p, q = a + (b - a) / 3, b - (b - a) / 3
        if best_top(s, v, math.exp(p))[1] < best_top(s, v, math.exp(q))[1]:
            b = q
        else:
            a = p
    half = math.exp((a + b) / 2)
    return best_top(s, v, half)[0], half


def turned(s, v):
    """The top speed and the half point from the straight line through 1/v against 1/s."""
    x, y = [1 / q for q in s], [1 / q for q in v]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    m = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    c = my - m * mx
    return 1 / c, m / c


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


def crane(c, x, y, h, width=0.9, fill="white"):
    """A whooping crane that stands at (x, y) and looks to the right; h is its height, from the ground to the crown."""
    def at(pts):
        return [(x + h * a, y + h * b) for a, b in pts]
    # the legs: thigh, ankle and foot
    for dx, lean in ((-0.035, 0.0), (0.045, 0.02)):
        top, ankle, foot = (dx, 0.47), (dx + 0.012 + lean, 0.235), (dx + 0.005 + 2 * lean, 0.0)
        c.path(at([top, ankle, foot]), color="ink", width=2.4 * width)
        c.circle(at([ankle])[0], 0.012 * h, fill="ink", color=None)
        for toe in (0.085, 0.06, -0.04):
            c.path(at([foot, (foot[0] + toe, -0.012 if toe != 0.06 else 0.012)]), color="ink", width=1.5 * width)
    # body, neck and head in one outline
    body = [(0.205, 0.945), (0.17, 0.985), (0.12, 0.985), (0.085, 0.95), (0.083, 0.9), (0.105, 0.84), (0.115, 0.78),
            (0.095, 0.725), (0.04, 0.70), (-0.06, 0.69), (-0.17, 0.645), (-0.26, 0.565), (-0.315, 0.47),
            (-0.31, 0.415), (-0.265, 0.405), (-0.2, 0.43), (-0.12, 0.455), (0.0, 0.445), (0.09, 0.475),
            (0.145, 0.545), (0.165, 0.63), (0.185, 0.72), (0.178, 0.8), (0.15, 0.875), (0.165, 0.92)]
    c.polygon(at(smooth(body)), fill=fill, color="ink", width=width)
    # feathers of the folded wing, and the drooping plumes over the tail
    for line in ([(0.075, 0.64), (-0.04, 0.60), (-0.16, 0.545), (-0.25, 0.47)],
                 [(0.05, 0.575), (-0.05, 0.54), (-0.16, 0.49), (-0.225, 0.45)],
                 [(0.0, 0.51), (-0.09, 0.49), (-0.17, 0.46)],
                 [(0.075, 0.64), (0.09, 0.58), (0.05, 0.52), (0.0, 0.51)]):
        c.path(at(smooth(line, closed=False)), color="muted", width=0.6)
    # the bill, the eye, the red crown and the red cheek
    c.polygon(at([(0.195, 0.962), (0.36, 0.915), (0.198, 0.932)]), fill=tint("ink", 0.35), color="ink", width=0.6)
    c.polygon(at(smooth([(0.198, 0.963), (0.168, 0.985), (0.125, 0.985), (0.13, 0.972), (0.168, 0.966)])), fill="accent",
              color=None)
    c.polygon(at(smooth([(0.198, 0.938), (0.17, 0.925), (0.128, 0.915), (0.14, 0.932), (0.17, 0.942)])), fill="accent",
              color=None)
    c.circle(at([(0.17, 0.955)])[0], 0.0075 * h, fill="ink", color=None)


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
