"""Helpers shared by the figures of F9, Chapter 7, "Peas and chromosomes"."""

import csv
import math
import os

from bhb.figlib import physics as ph

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "mendel-counts", "extract")


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step=0.46, color="mutedtext", size="footnotesize", pos="center"):
    """Lines of text, one below the other. The block is centred on y."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos=pos, size=size, color=color)


def frame(c, x0, x1, y0, y1, x=None, y=None, drop=0.3, lift=0.13, **kw):
    """The frame of a plot with its names in words: x below the axis, in the middle, and y above the axis. `drop` and
    `lift` are shares of the height of the plot."""
    ph.plot_frame(c, x0, x1, y0, y1, x=None, y=None, **kw)
    if x:
        c.text(((x0 + x1) / 2, y0 - drop * (y1 - y0)), "\\strut " + x, pos="center", size="footnotesize")
    if y:
        c.text((x0, y1 + lift * (y1 - y0)), "\\strut " + y, pos="right", size="footnotesize")


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def sheet(c, x, y, wd=0.6, ht=0.8, fill="white", color="ink", lines=3, ink="muted"):
    """A sheet of paper centred on (x, y) with a few lines of print."""
    rect(c, x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, fill=fill, color=color)
    for k in range(lines):
        yy = y + ht / 2 - ht * (k + 1) / (lines + 1)
        c.segment((x - 0.32 * wd, yy), (x + 0.32 * wd, yy), color=ink, width=0.8)


def rod(c, x, y, length, wd=0.13, fill="muted", color="ink", width=0.7):
    """A chromosome as an upright rod with round ends, centred on (x, y)."""
    c.rounded_rect(x - wd / 2, y - length / 2, x + wd / 2, y + length / 2, wd / 2.05, color=color, fill=fill, width=width)


def person(c, x, y, h):
    """A plain standing figure without features, with its feet at (x, y) and the height h."""
    c.circle((x, y + 0.92 * h), 0.075 * h, color="ink", width=0.8, fill="light")
    c.polygon([(x - 0.11 * h, y + 0.8 * h), (x + 0.11 * h, y + 0.8 * h), (x + 0.13 * h, y + 0.3 * h),
               (x - 0.13 * h, y + 0.3 * h)], fill="light", color="ink", width=0.8)
    for s in (-1, 1):
        c.segment((x + s * 0.06 * h, y + 0.3 * h), (x + s * 0.07 * h, y), color="ink", width=1.4)
        c.segment((x + s * 0.11 * h, y + 0.78 * h), (x + s * 0.2 * h, y + 0.45 * h), color="ink", width=1.2)


def pea(c, x, y, h, pods=True, color="ink"):
    """A pea plant that climbs a stick, with its foot at (x, y) and the height h."""
    c.segment((x, y), (x, y + h), color="muted", width=1.1)
    n = 6
    c.spline([(x + 0.045 * h * math.sin(2.1 * k), y + 0.93 * h * k / 12) for k in range(13)], color=color, width=1.0)
    for k in range(n):
        yy = y + h * (0.16 + 0.13 * k)
        s = 1 if k % 2 else -1
        r = 0.07 * h * (1.1 - 0.08 * k)
        for dx, dy in ((0.10, 0.02), (0.17, 0.075)):
            cx, cy = x + s * dx * h, yy + dy * h
            c.spline([(cx - r, cy), (cx, cy + 0.55 * r), (cx + r, cy), (cx, cy - 0.55 * r)], color=color, width=0.7,
                     closed=True, fill="light")
        c.segment((x, yy - 0.01 * h), (x + s * 0.17 * h, yy + 0.07 * h), color=color, width=0.7)
        if pods and k in (1, 2, 3):
            px, py = x + s * 0.07 * h, yy - 0.06 * h
            c.spline([(px, py + 0.05 * h), (px + 0.025 * h, py), (px + 0.01 * h, py - 0.07 * h), (px - 0.02 * h, py)],
                     color=color, width=0.8, closed=True, fill="accent")


def bottle(c, x, y, h, flies=0, seed=1):
    """A milk bottle with a plug, food and a few flies, with its foot at (x, y)."""
    b = 0.24 * h
    c.polygon([(x - b, y), (x + b, y), (x + b, y + 0.58 * h), (x + 0.13 * h, y + 0.78 * h), (x + 0.13 * h, y + 0.95 * h),
               (x - 0.13 * h, y + 0.95 * h), (x - 0.13 * h, y + 0.78 * h), (x - b, y + 0.58 * h)],
              fill="white", color="ink", width=0.9)
    rect(c, x - b, y, x + b, y + 0.14 * h, fill="light", width=0.7)
    rect(c, x - 0.12 * h, y + 0.88 * h, x + 0.12 * h, y + 1.03 * h, fill="muted", width=0.7)
    spots = [(-0.1, 0.3), (0.12, 0.42), (-0.04, 0.55), (0.1, 0.24), (-0.14, 0.45)]
    for dx, dy in spots[:flies]:
        fly(c, x + dx * h, y + dy * h, 0.05 * h)


def fly(c, x, y, s, fill="ink"):
    """A fly from above, tiny: a body and two wings."""
    for k in (-1, 1):
        c.segment((x, y), (x + 1.1 * k * s, y - 1.2 * s), color="muted", width=1.0)
    c.circle((x, y), 0.62 * s, color="ink", width=0.6, fill=fill)


def microscope(c, x, y, s):
    """A microscope from the side, with its foot at (x, y) and the height 2 s."""
    def p(px, py):
        return (x + s * px, y + s * py)
    c.polygon([p(-0.7, 0), p(0.6, 0), p(0.6, 0.14), p(-0.7, 0.14)], fill="muted", color="ink", width=0.8)
    c.spline([p(0.35, 0.14), p(0.62, 0.6), p(0.5, 1.15), p(0.12, 1.36)], color="ink", width=2.6)
    c.polygon([p(-0.72, 0.62), p(0.4, 0.62), p(0.4, 0.72), p(-0.72, 0.72)], fill="light", color="ink", width=0.8)
    c.polygon([p(-0.28, 0.86), p(-0.06, 0.86), p(-0.06, 1.72), p(-0.28, 1.72)], fill="white", color="ink", width=0.9)
    c.polygon([p(-0.34, 1.72), p(0.0, 1.72), p(0.0, 1.9), p(-0.34, 1.9)], fill="muted", color="ink", width=0.8)
    c.segment(p(-0.06, 1.3), p(0.2, 1.3), color="ink", width=2.2)


def tables():
    """The tables of the data set: name -> (group, list of (class, count, chance))."""
    out = {}
    with open(os.path.join(DATA, "mendel-counts.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            a, b = r["chance"].split("/")
            out.setdefault(r["table"], (r["group"], []))[1].append((r["class"], int(r["observed"]), int(a) / int(b)))
    return out


def chi(rows):
    """Chi-square of one table."""
    n = sum(o for _, o, _ in rows)
    return sum((o - n * p) ** 2 / (n * p) for _, o, p in rows)
