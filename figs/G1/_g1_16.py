"""Helpers shared by the figures of G1, Chapter 16, "Genetics misused"."""

import math

from _g1_01 import tag, w  # noqa: F401
from bhb.figlib import tint  # noqa: F401

CODE = "G1"


def person(c, x, y, s=0.3, fill=None, outline="ink"):
    """A small standing person, a head over a trapezoid body, centred so that (x, y) is the middle of the body."""
    c.circle((x, y + 0.95 * s), 0.34 * s, color=outline, width=1.0, fill=fill)
    c.polygon([(x - 0.42 * s, y - 0.9 * s), (x + 0.42 * s, y - 0.9 * s),
               (x + 0.26 * s, y + 0.55 * s), (x - 0.26 * s, y + 0.55 * s)],
              color=outline, width=1.0, fill=fill)


def gene_token(c, x, y, s=0.14, colour="ink"):
    """One unit of heredity, drawn as the small luggage tag of Chapter 1."""
    tag(c, x, y, s=s, colour=colour)


def cross_mark(c, x, y, s=0.2, color="ink"):
    """A cross, the mark of the wrong idea."""
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    """A tick, the mark of the right idea."""
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


def bell(c, x0, x1, ybase, height, color="ink", width=1.2, n=48, fill=None):
    """A smooth bell-shaped curve from x0 to x1, standing on the line y = ybase, with the given peak height."""
    mid, sd = (x0 + x1) / 2, (x1 - x0) / 6
    pts = [(x0, ybase)]
    pts += [(x0 + (x1 - x0) * i / n, ybase + height * math.exp(-0.5 * ((x0 + (x1 - x0) * i / n - mid) / sd) ** 2))
            for i in range(n + 1)]
    pts += [(x1, ybase)]
    c.spline(pts, color=color, width=width, fill=fill)


def two_classes(c, x, ybase, h, gap=0.34, wdt=0.26, color="ink"):
    """A trait drawn as two clean classes: a tall bar (present) and a short bar (absent), side by side."""
    c.polygon([(x - gap - wdt / 2, ybase), (x - gap + wdt / 2, ybase),
               (x - gap + wdt / 2, ybase + h), (x - gap - wdt / 2, ybase + h)],
              color=color, width=0.9, fill=tint("ink", 0.5))
    c.polygon([(x + gap - wdt / 2, ybase), (x + gap + wdt / 2, ybase),
               (x + gap + wdt / 2, ybase + 0.22 * h), (x + gap - wdt / 2, ybase + 0.22 * h)],
              color=color, width=0.9, fill=tint("ink", 0.5))


def dot_grid(c, cx, cy, n=5, cell=0.26, ring=(2, 2), shaded=None, color="ink"):
    """A small square grid of n by n dots centred on (cx, cy). The dot at `ring` is ringed (the affected person);
    the dots in `shaded` are drawn darker (the hidden carriers)."""
    shaded = set(shaded or [])
    x0, y0 = cx - (n - 1) * cell / 2, cy - (n - 1) * cell / 2
    for i in range(n):
        for j in range(n):
            x, y = x0 + i * cell, y0 + j * cell
            if (i, j) == ring:
                c.point((x, y), color=color, r=2.2)
                c.circle((x, y), 0.4 * cell, color=color, width=0.9)
            elif (i, j) in shaded:
                c.point((x, y), color=tint("accent", 0.2), r=1.7)
            else:
                c.point((x, y), color=tint("ink", 0.55), r=1.2)


def gavel(c, x, y, s=1.0, color="ink"):
    """A gavel over its sound block: a head across the end of a handle. (x, y) is the middle; s is the width."""
    a = math.radians(-22)
    d = (math.cos(a), math.sin(a))
    n = (-d[1], d[0])
    hx, hy = x - 0.22 * s, y + 0.16 * s

    def at(u, v):
        return (hx + u * s * d[0] + v * s * n[0], hy + u * s * d[1] + v * s * n[1])

    c.segment(at(0.0, 0.0), at(0.75, 0.0), color=color, width=2.0)
    c.polygon([at(-0.14, -0.27), at(0.14, -0.27), at(0.14, 0.27), at(-0.14, 0.27)],
              color=color, width=1.0, fill=tint("ink", 0.5))
    c.polygon([(x - 0.62 * s, y - 0.34 * s), (x + 0.0 * s, y - 0.34 * s),
               (x + 0.0 * s, y - 0.2 * s), (x - 0.62 * s, y - 0.2 * s)],
              color=color, width=1.0, fill=tint("ink", 0.5))


def cloud(c, cx, cy, rx, ry, color="muted", width=0.9):
    """A cloud, the conditions of life: an oval with a scalloped edge."""
    pts = []
    for i in range(96):
        t = 2 * math.pi * i / 96
        k = 1 + 0.07 * abs(math.sin(4.5 * t)) if ry > 0.3 else 1
        pts.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
    c.spline(pts, color=color, width=width, closed=True, fill=tint("ink", 0.85))
