"""Helpers shared by the figures of F9, Chapter 3, "Small things"."""

import math
import random

from bhb.figlib import tint

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step=0.5, color="mutedtext", size="footnotesize"):
    """Lines of text, one below the other, centred on (x, y)."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos="center", size=size, color=color)


def box(c, x, y, wd, ht, lines, step=0.5, color="muted", fill="white", ink="ink", width=1.0):
    """A box centred on (x, y) with lines of text in it."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.12, color=color, fill=fill, width=width)
    words(c, x, y, lines, step, color=ink)


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=1.0):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def turned(pts, x, y, ang, s=1.0):
    """The points turned by `ang` degrees, scaled by s and moved to (x, y)."""
    a = math.radians(ang)
    return [(x + s * (px * math.cos(a) - py * math.sin(a)), y + s * (px * math.sin(a) + py * math.cos(a))) for px, py in pts]


def animal(c, x, y, ang, r=0.16, fill="accent", tail=True, color=None, width=0.8):
    """A small oval body, larger at the front, as the minutes of 1677 say. The tail stands for its way of moving."""
    body = [(1.35, 0), (0.9, 0.72), (0, 0.78), (-0.85, 0.45), (-1.15, 0), (-0.85, -0.45), (0, -0.78), (0.9, -0.72)]
    if tail:
        c.spline(turned([(-1.15, 0), (-1.8, 0.32), (-2.4, -0.28), (-3.0, 0.1)], x, y, ang, r), color=color or fill,
                 width=width)
    c.spline(turned(body, x, y, ang, r), closed=True, fill=fill, color=color or fill, width=width)


def scatter(n, inside, apart, seed, box_):
    """n points at least `apart` from each other, for which inside(x, y) is true. The same seed, the same points."""
    rng = random.Random(seed)
    out, tries = [], 0
    while len(out) < n:
        tries += 1
        if tries > 60000:
            raise ValueError(f"only {len(out)} of {n} points fit")
        x, y = rng.uniform(box_[0], box_[1]), rng.uniform(box_[2], box_[3])
        if inside(x, y) and all(math.hypot(x - a, y - b) >= apart for a, b in out):
            out.append((x, y))
    return out


def grain(c, x, y, r, ang=0, fill=None):
    """A piece of pounded pepper: a small body with corners."""
    pts = [(1, 0.1), (0.35, 0.85), (-0.6, 0.7), (-1, -0.15), (-0.3, -0.8), (0.65, -0.65)]
    c.polygon(turned(pts, x, y, ang, r), fill=fill or tint("ink", 0.45), color="ink", width=0.7)


def cup(c, x, y, s=1.0, corns=True, water=True):
    """A cup without a handle, its foot at (x, y), about 1.6 s wide and 1 s high, with peppercorns at the bottom."""
    if water:
        c.spline([(x - 0.72 * s, y + 0.8 * s), (x + 0.72 * s, y + 0.8 * s), (x + 0.6 * s, y + 0.36 * s), (x + 0.32 * s, y + 0.1 * s),
                  (x - 0.32 * s, y + 0.1 * s), (x - 0.6 * s, y + 0.36 * s)], closed=True, fill=tint("ink", 0.86), color="white", width=0.2)
        c.segment((x - 0.73 * s, y + 0.8 * s), (x + 0.73 * s, y + 0.8 * s), color="muted", width=0.9)
    if corns:
        for dx, dy in ((-0.3, 0.2), (0.0, 0.17), (0.3, 0.2), (-0.15, 0.38), (0.16, 0.39)):
            c.circle((x + dx * s, y + dy * s), 0.115 * s, color="ink", width=0.5, fill=tint("ink", 0.25))
    c.spline([(x - 0.8 * s, y + 1.05 * s), (x - 0.7 * s, y + 0.5 * s), (x - 0.35 * s, y + 0.06 * s), (x, y),
              (x + 0.35 * s, y + 0.06 * s), (x + 0.7 * s, y + 0.5 * s), (x + 0.8 * s, y + 1.05 * s)], color="ink", width=1.2)
    c.segment((x - 0.35 * s, y - 0.04 * s), (x + 0.35 * s, y - 0.04 * s), color="ink", width=1.6)


def lens_plate(c, x, y, s=1.0):
    """The single lens of Leeuwenhoek: a plate with a small lens near the top, a pin in front of it and a long screw."""
    c.rounded_rect(x - 0.36 * s, y - 0.35 * s, x + 0.36 * s, y + 0.75 * s, 0.16 * s, color="ink", fill=tint("ink", 0.85), width=1.0)
    c.circle((x, y + 0.38 * s), 0.13 * s, color="ink", width=1.0, fill="white")
    c.segment((x, y - 0.75 * s), (x, y + 0.02 * s), color="ink", width=1.4)
    c.path([(x, y + 0.02 * s), (x + 0.09 * s, y + 0.12 * s), (x, y + 0.27 * s)], color="ink", width=1.0)
    c.segment((x - 0.14 * s, y - 0.75 * s), (x + 0.14 * s, y - 0.75 * s), color="ink", width=1.6)


def sheet(c, x, y, wd, ht, lines=4, sign="ink", skew=0.0):
    """A sheet with lines of writing and a signature."""
    c.polygon([(x - wd / 2 + skew, y - ht / 2), (x + wd / 2 + skew, y - ht / 2), (x + wd / 2, y + ht / 2), (x - wd / 2, y + ht / 2)],
              fill="white", color="ink", width=1.0)
    for k in range(lines):
        yy = y + ht / 2 - ht * (k + 1) / (lines + 2.2)
        c.segment((x - 0.36 * wd, yy), (x + (0.36 if k < lines - 1 else 0.1) * wd, yy), color="muted", width=0.8)
    yy = y - ht * 0.34
    c.spline([(x - 0.08 * wd, yy), (x + 0.02 * wd, yy + 0.09 * ht), (x + 0.08 * wd, yy - 0.05 * ht), (x + 0.17 * wd, yy + 0.07 * ht),
              (x + 0.22 * wd, yy - 0.03 * ht), (x + 0.36 * wd, yy + 0.02 * ht)], color=sign, width=1.1)


def chair(c, x, y, s=1.0):
    """An empty chair seen from the side and a little from the front."""
    c.polygon([(x - 0.42 * s, y), (x + 0.3 * s, y), (x + 0.48 * s, y + 0.2 * s), (x - 0.24 * s, y + 0.2 * s)],
              fill=tint("ink", 0.8), color="ink", width=1.0)
    for px, py in ((-0.42, 0), (0.3, 0), (0.48, 0.2)):
        c.segment((x + px * s, y + py * s), (x + px * s, y + (py - 0.72) * s), color="ink", width=1.2)
    c.segment((x - 0.24 * s, y), (x - 0.24 * s, y - 0.5 * s), color="muted", width=0.9)
    c.segment((x - 0.42 * s, y), (x - 0.5 * s, y + 0.95 * s), color="ink", width=1.3)
    c.segment((x - 0.24 * s, y + 0.2 * s), (x - 0.32 * s, y + 1.12 * s), color="ink", width=1.3)
    for t in (0.45, 0.7, 0.95):
        c.segment((x + (-0.42 - 0.08 * t) * s, y + 0.95 * t * s), (x + (-0.24 - 0.08 * t) * s, y + (0.2 + 0.92 * t) * s), color="ink",
                  width=1.1)


def bee(c, x, y, s=1.0, long=1.0):
    """A bee from above, its head to the right; `long` stretches the hind part."""
    for sy in (1, -1):
        c.spline(turned([(0.05, 0.1 * sy), (-0.2, 0.55 * sy), (-0.62, 0.68 * sy), (-0.68, 0.45 * sy), (-0.3, 0.18 * sy)], x, y, 0, s),
                 closed=True, fill="white", color="muted", width=0.9)
        for px in (0.08, 0.2, 0.32):
            c.path(turned([(px, 0.16 * sy), (px + 0.06, 0.36 * sy), (px + 0.0, 0.5 * sy)], x, y, 0, s), color="ink", width=0.8)
        c.path(turned([(0.62, 0.05 * sy), (0.8, 0.14 * sy), (0.92, 0.1 * sy)], x, y, 0, s), color="ink", width=0.8)
    a = 0.75 * long
    c.spline(turned([(0.02, 0), (-0.08, 0.17), (-0.5 * a, 0.23), (-0.95 * a, 0.1), (-1.15 * a, 0), (-0.95 * a, -0.1), (-0.5 * a, -0.23),
                     (-0.08, -0.17)], x, y, 0, s), closed=True, fill=tint("ink", 0.72), color="ink", width=1.0)
    for t in (0.25, 0.45, 0.65, 0.85):
        h = 0.22 if t < 0.6 else 0.17 if t < 0.8 else 0.11
        c.segment((x - t * a * s, y - h * s), (x - t * a * s, y + h * s), color="ink", width=1.0)
    c.circle((x + 0.2 * s, y), 0.21 * s, color="ink", width=1.0, fill=tint("ink", 0.45))
    c.circle((x + 0.52 * s, y), 0.14 * s, color="ink", width=1.0, fill=tint("ink", 0.25))


def flea(c, x, y, s=1.0):
    """The outline of a flea from the side, head to the left."""
    c.spline(turned([(-0.75, 0.0), (-0.55, 0.28), (0.0, 0.42), (0.5, 0.36), (0.75, 0.08), (0.62, -0.2), (0.1, -0.34), (-0.45, -0.22)],
                    x, y, 0, s), closed=True, fill=tint("ink", 0.72), color="ink", width=1.0)
    for px, hi, lo in ((-0.42, 0.33, -0.23), (-0.12, 0.4, -0.31), (0.18, 0.42, -0.33), (0.46, 0.37, -0.27)):
        c.spline(turned([(px, hi), (px + 0.09, 0.05), (px, lo)], x, y, 0, s), color="ink", width=0.8)
    c.circle((x - 0.58 * s, y + 0.08 * s), 0.045 * s, color="ink", width=0.5, fill="ink")
    for pts in ([(-0.4, -0.24), (-0.62, -0.45), (-0.5, -0.66)], [(-0.1, -0.32), (-0.3, -0.52), (-0.16, -0.72)],
                [(0.3, -0.3), (0.75, -0.22), (0.4, -0.55), (0.72, -0.76)]):
        c.path(turned(pts, x, y, 0, s), color="ink", width=1.0)


def microscope(c, x, y, s=1.0):
    """A microscope with two lenses on a stand, as in Hooke's book in outline: a tube that leans, a pillar and a foot."""
    c.rounded_rect(x - 0.7 * s, y - 0.95 * s, x + 0.75 * s, y - 0.8 * s, 0.06, color="ink", fill=tint("ink", 0.6), width=1.0)
    c.segment((x + 0.55 * s, y - 0.8 * s), (x + 0.55 * s, y + 0.8 * s), color="ink", width=1.8)
    tube = [(-0.17, -0.45), (0.17, -0.45), (0.21, 0.75), (-0.21, 0.75)]
    c.polygon(turned(tube, x - 0.1 * s, y + 0.05 * s, -14, s), fill="white", color="ink", width=1.1)
    c.polygon(turned([(-0.08, -0.68), (0.08, -0.68), (0.13, -0.45), (-0.13, -0.45)], x - 0.1 * s, y + 0.05 * s, -14, s), fill=tint("ink", 0.6),
              color="ink", width=1.0)
    c.polygon(turned([(-0.15, 0.75), (0.15, 0.75), (0.1, 0.92), (-0.1, 0.92)], x - 0.1 * s, y + 0.05 * s, -14, s), fill=tint("ink", 0.6),
              color="ink", width=1.0)
    c.segment((x + 0.12 * s, y + 0.25 * s), (x + 0.55 * s, y + 0.25 * s), color="ink", width=1.4)
    c.circle((x - 0.27 * s, y - 0.74 * s), 0.06 * s, color="accent", width=0.6, fill="accent")
