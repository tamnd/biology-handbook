"""Helpers shared by the figures of F5, Chapter 15, "Criticism": the measured rods of the data set dividing-rods, the
drawing of a rod in a channel, a residual plot for a rule, and axes on a sheet on which one unit is one inch."""

import csv
import math
import os

from bhb.figlib import physics as ph
from bhb.figlib import tint
from bhb.figlib.tikz import FILL

CODE = "F5"
RODS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F5", "dividing-rods", "extract")
PAD = 0.12                 # inches, the two margins of the canvas together
FACTOR, SHARE, RULER, ADDED = 2.155, 0.464, 4.548, 2.437      # the fitted numbers at 37 degrees Celsius
BIRTH = 2.111              # um, the mean length at birth at 37 degrees Celsius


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


def half(c, height, cols=2):
    """The window of one panel of a figure of full width, with a caption under it: one unit is one inch."""
    c.view(0, (w(1) - 0.2 * (cols - 1)) / cols - PAD, 0, height - 0.24 - PAD)


def rows(name):
    """A table of the data set, with numbers."""
    with open(os.path.join(RODS, name), encoding="utf-8") as f:
        return [{k: float(v) if v else None for k, v in r.items()} for r in csv.DictReader(f)]


def cells(celsius=37):
    return [r for r in rows("cycles.csv") if r["celsius"] == celsius]


def groups(celsius=37):
    return [r for r in rows("ten-groups.csv") if r["celsius"] == celsius]


def rod(c, x, y0, y1, r, pinch=False, fill=None, width=1.0):
    """An upright rod from y0 to y1 with round ends and the half width r, with or without a pinch in the middle."""
    n, m = 16, (y0 + y1) / 2
    pts = [(x + r * math.cos(math.pi * (1 + k / n)), y0 + r + r * math.sin(math.pi * (1 + k / n))) for k in range(n + 1)]
    if pinch:
        side = [(0.62 * r * math.exp(-((k - 8) / 3.2) ** 2), m + (k - 8) * 0.13 * r) for k in range(17)]
        pts += [(x + r - d, y) for d, y in side]
    pts += [(x + r * math.cos(math.pi * k / n), y1 - r + r * math.sin(math.pi * k / n)) for k in range(n + 1)]
    if pinch:
        pts += [(x - r + d, y) for d, y in reversed(side)]
    c.polygon(pts, fill=fill or tint("ink", 0.85), color="ink", width=width)


def channel(c, x, y0, y1, r, wall=0.07):
    """A channel with its closed end below: walls of the thickness `wall` about a space of the half width r."""
    c.polygon([(x - r - wall, y1), (x - r - wall, y0 - wall), (x + r + wall, y0 - wall), (x + r + wall, y1), (x + r, y1),
               (x + r, y0), (x - r, y0), (x - r, y1)], fill=tint("ink", 0.72), color=None)
    c.path([(x - r, y1), (x - r, y0), (x + r, y0), (x + r, y1)], color="muted", width=0.8)


def residuals(c, box, rule):
    """Residuals of a rule at 37 degrees Celsius against the length at birth: one cell in twenty, and ten groups."""
    f = axes(c, (1.2, 3.6), (-1.6, 1.6), box, [(q, str(q)) for q in (1.5, 2.0, 2.5, 3.0, 3.5)],
             [(-1, "$-1$"), (0, "0"), (1, "1")], "length at birth (µm)", "residual (µm)")
    for r in cells()[::20]:
        x, y = r["birth"], r["division"] - rule(r["birth"])
        if 1.2 <= x <= 3.6 and -1.6 <= y <= 1.6:
            c.point(f(x, y), r=0.7, color=tint("ink", 0.55))
    c.segment(f(1.2, 0), f(3.6, 0), color="accent", width=1.0)
    for g in groups():
        c.point(f(g["birth"], g["division"] - rule(g["birth"])), r=2.2)
    return f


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
