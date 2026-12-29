"""Helpers shared by the figures of F9, Chapter 4, "Names". Lengths are in inches."""

import math

from bhb.figlib import tint

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step=0.15, color="mutedtext", pos="center"):
    """Lines of text, one below the other, with their middle at the height y."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos=pos, size="footnotesize", color=color)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def box(c, x, y, wd, ht, lines, step=0.15, color="muted", fill="white", ink="ink", width=0.8):
    """A box centred on (x, y) with lines of text in it."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.04, color=color, fill=fill, width=width)
    words(c, x, y, lines, step, color=ink)


def bars(c, x0, x1, y, n, step=0.07, width=2.2, color="light", last=0.6):
    """n grey bars that stand for lines of text, the last one shorter. y is the height of the first."""
    for k in range(n):
        end = x1 if k < n - 1 else x0 + last * (x1 - x0)
        c.segment((x0, y - k * step), (end, y - k * step), color=color, width=width)


def turn(pts, x, y, s=1.0, deg=0.0):
    """Points moved to (x, y), scaled by s and turned by deg."""
    a = math.radians(deg)
    return [(x + s * (p * math.cos(a) - q * math.sin(a)), y + s * (p * math.sin(a) + q * math.cos(a))) for p, q in pts]


def small_shrub(c, x, y, s=1.0, leaf="ink", flower="accent"):
    """A small flowering shrub with its foot at (x, y), about s inches high."""
    c.spline([(x, y), (x + 0.02 * s, y + 0.4 * s), (x - 0.03 * s, y + 0.92 * s)], color=leaf, width=1.0)
    for side, h, ln in ((-1, 0.22, 0.36), (1, 0.34, 0.36), (-1, 0.5, 0.3)):
        x0, y0 = x + 0.01 * s, y + h * s
        tip = (x0 + side * ln * s, y0 + 0.12 * s)
        c.segment((x0, y0), tip, color=leaf, width=0.8)
        for k in range(1, 5):
            t = k / 4.4
            px, py = x0 + t * (tip[0] - x0), y0 + t * (tip[1] - y0)
            for up in (1, -1):
                c.spline(turn([(0, 0), (0.045, 0.02), (0.09, 0), (0.045, -0.02)], px, py, s, up * 75), color=leaf,
                         width=0.4, closed=True, fill=tint(leaf, 0.7))
    for dx, dy in ((0.12, 0.68), (-0.13, 0.8), (0.08, 0.87)):
        fx, fy = x + dx * s, y + dy * s
        c.segment((x - 0.02 * s, fy - 0.08 * s), (fx, fy), color=leaf, width=0.7)
        c.circle((fx, fy), 0.045 * s, color=flower, width=0.8, fill=tint(flower, 0.5))
    c.circle((x - 0.03 * s, y + 0.95 * s), 0.022 * s, color=flower, width=0.7, fill=tint(flower, 0.5))
