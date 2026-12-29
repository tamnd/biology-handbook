"""Helpers shared by the figures of F9, Chapter 6, "Cells and germs"."""

import math
import random

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
GLASS = "ink"
BROTH = tint("ink", 0.9)
CLOUD = tint("ink", 0.55)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step=0.5, color="mutedtext", size="footnotesize", pos="center"):
    """Lines of text, one below the other, centred on (x, y)."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos=pos, size=size, color=color)


def frame(c, x0, x1, y0, y1, x=None, y=None, drop=0.3, lift=0.13, **kw):
    """The frame of a plot with its names in words: x below the axis, in the middle, and y above the axis."""
    ph.plot_frame(c, x0, x1, y0, y1, x=None, y=None, **kw)
    if x:
        c.text(((x0 + x1) / 2, y0 - drop * (y1 - y0)), "\\strut " + x, pos="center", size="footnotesize")
    if y:
        c.text((x0, y1 + lift * (y1 - y0)), "\\strut " + y, pos="right", size="footnotesize")


def smooth(pts, n=14):
    """Points on a smooth curve through `pts` (Catmull and Rom)."""
    p = [pts[0], *pts, pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        a, b, d, e = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[j] + (d[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * d[j] - e[j]) * t * t
                                    + (3 * b[j] - a[j] - 3 * d[j] + e[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def tube(c, pts, r, width=1.2):
    """An open glass tube of half width r along the smooth curve through `pts`."""
    line = smooth(pts)
    left, right = [], []
    for i, (x, y) in enumerate(line):
        (xa, ya), (xb, yb) = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
        d = math.hypot(xb - xa, yb - ya) or 1
        nx, ny = -(yb - ya) / d, (xb - xa) / d
        left.append((x + r * nx, y + r * ny))
        right.append((x - r * nx, y - r * ny))
    c.polygon(left + right[::-1], fill="white", color="white", width=0.1)
    c.path(left, color=GLASS, width=width)
    c.path(right, color=GLASS, width=width)


def bulb(c, x, y, r, level=0.0, fill=BROTH, width=1.2):
    """The round body of a flask with a liquid up to `level` (a share of r above the middle)."""
    c.circle((x, y), r, color=GLASS, width=width, fill="white")
    a = math.asin(level)
    arc = [(x + 0.96 * r * math.cos(t), y + 0.96 * r * math.sin(t))
           for t in (math.pi - a + k * (math.pi + 2 * a) / 40 for k in range(41))]
    c.polygon(arc, fill=fill, color=fill, width=0.2)
    c.segment(arc[0], arc[-1], color="ink", width=0.8)


def specks(c, x0, x1, y0, y1, n, seed, r=0.05, color="ink"):
    """n specks at random places of a box, none too near another."""
    rnd = random.Random(seed)
    got = []
    while len(got) < n:
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 3.2 * r for q in got):
            got.append(p)
            c.circle(p, r, color=color, width=0.3, fill=color)
    return got


def life(c, x, y, r, level, n, seed, color="ink"):
    """n small rods inside the liquid of a flask."""
    rnd = random.Random(seed)
    k = 0
    while k < n:
        px, py = rnd.uniform(-r, r), rnd.uniform(-r, r * level)
        if math.hypot(px, py) > 0.84 * r or py > r * level - 0.12 * r:
            continue
        a = rnd.uniform(0, math.pi)
        d = 0.055 * r
        c.segment((x + px - d * math.cos(a), y + py - d * math.sin(a)),
                  (x + px + d * math.cos(a), y + py + d * math.sin(a)), color=color, width=1.3)
        k += 1


def blob(c, x, y, wd, ht, fill="accent"):
    """A flame or a drop: round below and pointed above, with its foot at (x, y)."""
    half = [(0.0, 1.0), (0.1, 0.78), (0.3, 0.52), (0.48, 0.3), (0.45, 0.1), (0.25, 0.0)]
    pts = [(x + wd * a, y + ht * b) for a, b in half]
    c.polygon(smooth(pts) + smooth([(2 * x - p, q) for p, q in pts[::-1]]), fill=fill, color=fill, width=0.4)


def fly(c, x, y, s=1.0, turn=1):
    """A fly from the side, about 0.5 s long, facing right (turn = 1) or left (turn = -1)."""
    def at(px, py):
        return (x + turn * s * px, y + s * py)
    for lx in (-0.1, 0.02, 0.12):
        c.segment(at(lx, -0.02), at(lx + 0.02, -0.17), color="ink", width=0.6)
    c.polygon([at(0.08, 0.06), at(-0.12, 0.27), at(-0.33, 0.24), at(-0.12, 0.08)], fill="white", color="ink", width=0.6)
    c.polygon([at(0.15, 0.03), at(0.05, 0.1), at(-0.14, 0.09), at(-0.3, 0.0), at(-0.14, -0.07), at(0.05, -0.06)],
              fill="ink", color="ink", width=0.5)
    c.circle(at(0.2, 0.05), 0.08 * s, color="ink", width=0.5, fill="ink")


def worm(c, x, y, s=1.0, color="accent"):
    """A small maggot, about 0.4 s long."""
    c.path(smooth([(x - 0.2 * s, y), (x - 0.07 * s, y + 0.08 * s), (x + 0.07 * s, y - 0.02 * s), (x + 0.2 * s, y + 0.06 * s)]),
           color=color, width=2.0)


def meat(c, x, y, s=1.0):
    """A slice of meat with a bone, centred on (x, y), about 1.6 s wide."""
    shape = [(-0.8, -0.1), (-0.6, 0.28), (-0.1, 0.36), (0.45, 0.32), (0.8, 0.05), (0.6, -0.28), (0.0, -0.34), (-0.6, -0.32)]
    c.spline([(x + s * a, y + s * b) for a, b in shape], closed=True, fill=tint("accent", 0.7), color="ink", width=0.9)
    c.circle((x + 0.35 * s, y), 0.13 * s, color="ink", width=0.8, fill="white")


def jar(c, x, y, wd=2.4, ht=3.0, width=1.2):
    """A wide open jar with its foot at (x, y)."""
    a, b = wd / 2, wd / 2 * 0.82
    c.path([(x - b, y + ht), (x - b, y + 0.86 * ht), (x - a, y + 0.74 * ht), (x - a, y + 0.1), (x - a + 0.15, y),
            (x + a - 0.15, y), (x + a, y + 0.1), (x + a, y + 0.74 * ht), (x + b, y + 0.86 * ht), (x + b, y + ht)],
           color=GLASS, width=width)


def cell(c, x, y, rx, ry=None, nuc=0.32, fill="white", width=1.2, nucleus="accent"):
    """A round cell with a nucleus."""
    ry = ry or rx
    c.polygon([(x + rx * math.cos(2 * math.pi * k / 60), y + ry * math.sin(2 * math.pi * k / 60)) for k in range(60)],
              fill=fill, color="ink", width=width)
    if nuc:
        c.circle((x, y), nuc * min(rx, ry), color="ink", width=0.8, fill=nucleus)


def dish(c, x, y, r, spots, width=1.2):
    """A round dish from above, with spots (dx, dy, radius, colour) in units of r."""
    c.circle((x, y), r, color="ink", width=width, fill="white")
    c.circle((x, y), 0.92 * r, color="muted", width=0.6, fill=tint("ink", 0.95))
    for dx, dy, s, col in spots:
        c.circle((x + dx * r, y + dy * r), s * r, color="ink", width=0.7, fill=col)


SPOTS = [(-0.5, 0.35, 0.12, "accent"), (0.1, 0.6, 0.1, "ink"), (0.52, 0.3, 0.13, "white"), (-0.1, 0.05, 0.11, "white"),
         (-0.55, -0.25, 0.1, "ink"), (0.0, -0.5, 0.13, "accent"), (0.48, -0.25, 0.11, "ink"), (0.35, -0.62, 0.08, "white"),
         (-0.38, -0.62, 0.08, "white")]
