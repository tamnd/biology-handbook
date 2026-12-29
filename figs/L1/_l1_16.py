"""Helpers shared by the figures of L1, Chapter 16, "Matter": the animals, plants and grounds of its drawings."""

import csv
import math
import os

from bhb.figlib import tint

CODE = "L1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GREEN = tint("plastid", 0.45)
LEAF = tint("plastid", 0.2)
PALE = tint("plastid", 0.8)
WATER = tint("water", 0.72)
SEA = tint("water", 0.45)
SOIL = tint("membrane", 0.72)
MUD = tint("membrane", 0.42)
DUNG = tint("membrane", 0.25)
ROCK = tint("ink", 0.78)
HIDE = tint("ink", 0.55)
FARLEG = tint("ink", 0.35)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def rows(folder: str, name: str) -> list[list[float]]:
    """The rows of a table of numbers, without its head."""
    with open(os.path.join(folder, name), newline="") as f:
        return [[float(x) for x in row] for row in list(csv.reader(f))[1:]]


def at(pts, x, y, s=1.0, turn=0.0, flip=1):
    """The points scaled by s, turned by `turn` degrees and moved to (x, y). flip = -1 mirrors them first."""
    t = math.radians(turn)
    return [(x + s * (flip * a * math.cos(t) - b * math.sin(t)), y + s * (flip * a * math.sin(t) + b * math.cos(t)))
            for a, b in pts]


def oval(x, y, a, b, turn=0.0, n=24):
    return at([(a * math.cos(2 * math.pi * k / n), b * math.sin(2 * math.pi * k / n)) for k in range(n)], x, y, 1.0, turn)


def bend(p, q, r, n=32):
    """Points of the curve from p to r that is pulled towards q."""
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * q[0] + t * t * r[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * q[1] + t * t * r[1]) for t in (k / n for k in range(n + 1))]


def slab(c, x0, x1, y0, y1, fill, edge="ink", width=0.7, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, dash=dash)


def words(c, x, y, text, color="ink", pos="center", gap=2.2):
    """One line of words. The strut gives each line the same height."""
    c.text((x, y), "\\strut " + text, pos=pos, size="footnotesize", color=color, gap=gap)


def lines(c, x, y, texts, step=0.34, **kw):
    for k, t in enumerate(texts):
        words(c, x, y - step * k, t, **kw)


def flow(c, p, q, r, color="accent", width=1.4, dash="solid"):
    """A curved arrow of matter from p to r, pulled towards q."""
    c.path(bend(p, q, r), color=color, width=width, arrow="->", dash=dash)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words under the x axis and over the y axis."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels,
                             grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")


# ------------------------------------------------------------------------------------------------ animals
def leg(c, pts, x, y, s, flip, fill, width):
    c.spline(at(pts, x, y, s, 0, flip), color="ink", width=width, closed=True, fill=fill)


FORE = [(0.20, 0.50), (0.47, 0.52), (0.42, 0.28), (0.375, 0.20), (0.375, 0.07), (0.42, 0.0), (0.27, 0.0), (0.285, 0.07),
        (0.28, 0.20), (0.25, 0.30)]
HIND = [(-0.95, 0.66), (-0.52, 0.52), (-0.62, 0.36), (-0.74, 0.26), (-0.735, 0.07), (-0.69, 0.0), (-0.85, 0.0),
        (-0.835, 0.07), (-0.87, 0.25), (-0.93, 0.40)]


def buffalo(c, x, y, s, flip=1, grazing=False, width=0.8):
    """A swamp buffalo from the side. (x, y) is the ground under its middle, s its height at the shoulder. It looks to
    the right, and to the left with flip = -1. The body is a barrel, about 1.4 times as long as the shoulder is high,
    and the horns sweep back."""
    for pts, dx in ((FORE, -0.16), (HIND, 0.17)):
        leg(c, [(a + dx, b) for a, b in pts], x, y, s, flip, FARLEG, width)
    tail = at([(-0.95, 0.80), (-1.05, 0.62), (-1.05, 0.38)], x, y, s, 0, flip)
    c.spline(tail, color="ink", width=1.8 * width)
    c.spline(at([(-1.05, 0.40), (-1.10, 0.28), (-1.05, 0.18), (-1.01, 0.28)], x, y, s, 0, flip), color="ink", width=width,
             closed=True, fill="ink")
    leg(c, HIND, x, y, s, flip, HIDE, width)
    leg(c, FORE, x, y, s, flip, HIDE, width)
    trunk = [(-0.96, 0.70), (-0.93, 0.84), (-0.80, 0.91), (-0.55, 0.96), (-0.20, 0.93), (0.10, 0.96), (0.34, 1.01)]
    belly = [(0.44, 0.42), (0.28, 0.35), (0.0, 0.29), (-0.30, 0.28), (-0.52, 0.34), (-0.70, 0.46), (-0.88, 0.52)]
    if grazing:
        neck = [(0.55, 0.92), (0.72, 0.74), (0.86, 0.58), (0.98, 0.40), (1.08, 0.22), (1.10, 0.10), (1.02, 0.05), (0.92, 0.10),
                (0.80, 0.24), (0.70, 0.32), (0.58, 0.38)]
        turn, hx, hy = -52, 0.80, 0.60
    else:
        neck = [(0.55, 1.00), (0.76, 0.99), (0.92, 0.95), (1.06, 0.82), (1.20, 0.66), (1.27, 0.56), (1.24, 0.47), (1.12, 0.46),
                (0.98, 0.55), (0.82, 0.60), (0.66, 0.54)]
        turn, hx, hy = 0, 0.90, 0.93
    c.spline(at(trunk + neck + belly, x, y, s, 0, flip), color="ink", width=width, closed=True, fill=HIDE)
    # the fold behind the shoulder and the flank
    c.spline(at([(0.20, 0.86), (0.13, 0.68), (0.20, 0.50)], x, y, s, 0, flip), color="ink", width=0.6 * width)
    c.spline(at([(-0.50, 0.80), (-0.56, 0.64), (-0.48, 0.50)], x, y, s, 0, flip), color="ink", width=0.6 * width)

    def head(pts):
        return at(at(pts, hx, hy, 1.0, turn), x, y, s, 0, flip)
    c.spline(head([(0.03, -0.02), (-0.08, 0.13), (-0.27, 0.22), (-0.52, 0.22), (-0.30, 0.13), (-0.14, 0.02), (-0.06, -0.07)]),
             color="ink", width=width, closed=True, fill=tint("ink", 0.85))
    c.spline(head([(-0.05, -0.08), (-0.20, -0.06), (-0.29, -0.14), (-0.18, -0.18), (-0.06, -0.14)]), color="ink",
             width=0.8 * width, closed=True, fill=FARLEG)
    c.circle(head([(0.09, -0.13)])[0], 0.022 * s, fill="ink", color="ink", width=0.4)
    c.circle(at([(1.04, 0.15) if grazing else (1.21, 0.57)], x, y, s, 0, flip)[0], 0.014 * s, fill="ink", color="ink", width=0.3)


def pat(c, x, y, s, width=0.7):
    """A pat of buffalo dung on the ground, 2s wide."""
    c.spline(at([(-1.0, 0.0), (-0.95, 0.20), (-0.55, 0.30), (-0.45, 0.46), (0.0, 0.56), (0.42, 0.45), (0.55, 0.28), (0.95, 0.18),
                 (1.0, 0.0), (0.0, -0.03)], x, y, s), color="ink", width=width, closed=True, fill=DUNG)
    for p in ([(-0.50, 0.28), (0.0, 0.20), (0.52, 0.27)], [(-0.36, 0.44), (0.0, 0.38), (0.36, 0.44)]):
        c.spline(at(p, x, y, s), color="ink", width=0.6 * width)


def beetle(c, x, y, s, turn=0.0, flip=1, width=0.7):
    """A black dung beetle from the side, s long, with a short horn on its head, which is on the right."""
    def g(pts):
        return at(pts, x, y, s, turn, flip)
    for pts in ([(0.22, -0.10), (0.34, -0.24), (0.46, -0.20)], [(0.0, -0.14), (0.04, -0.32), (0.16, -0.36)],
                [(-0.20, -0.12), (-0.30, -0.30), (-0.44, -0.36)]):
        c.path(g(pts), color="ink", width=2.0 * width)
    c.spline(g([(-0.50, -0.06), (-0.46, 0.14), (-0.26, 0.27), (0.0, 0.29), (0.10, 0.24), (0.10, -0.12), (-0.2, -0.17)]),
             color="ink", width=width, closed=True, fill=tint("ink", 0.25))
    c.spline(g([(0.10, 0.25), (0.24, 0.24), (0.34, 0.10), (0.32, -0.08), (0.10, -0.12)]), color="ink", width=width,
             closed=True, fill=tint("ink", 0.12))
    c.spline(g([(0.32, 0.08), (0.44, 0.02), (0.53, -0.09), (0.40, -0.12), (0.31, -0.08)]), color="ink", width=width, closed=True,
             fill=tint("ink", 0.25))
    c.spline(g([(0.38, 0.05), (0.42, 0.16), (0.38, 0.24)]), color="ink", width=1.8 * width)
    for q in (0.0, 0.10):
        c.spline(g([(-0.44 + q * 0.4, 0.06 + q), (-0.2, 0.12 + q), (0.08, 0.10 + q)]), color=tint("ink", 0.6), width=0.5 * width)


def grub(c, x, y, s, turn=0.0, width=0.7):
    """A grub of a dung beetle, bent like the letter C, about 2s wide, pale with a brown head."""
    back, front = [], []
    for k in range(15):
        t = k / 14
        a = math.radians(118 - 245 * t)
        half = 0.20 + 0.20 * math.sin(math.pi * (0.12 + 0.80 * t))
        back.append(((0.55 + half) * math.cos(a), (0.55 + half) * math.sin(a)))
        front.append(((0.55 - half) * math.cos(a), (0.55 - half) * math.sin(a)))
    c.spline(at(back + front[::-1], x, y, s, turn), color="ink", width=width, closed=True, fill="white")
    for k in range(2, 14, 2):
        c.path(at([back[k], [0.5 * u + 0.5 * v for u, v in zip(back[k], front[k])]], x, y, s, turn), color="ink", width=0.6 * width)
    for k in (2, 3, 4):
        p = front[k]
        c.path(at([p, (p[0] - 0.16, p[1] - 0.10)], x, y, s, turn), color="ink", width=1.2 * width)
    c.spline(oval(*at([(-0.38, 0.46)], x, y, s, turn)[0], 0.22 * s, 0.24 * s, turn), color="ink", width=width, closed=True,
             fill=tint("membrane", 0.3))


# ------------------------------------------------------------------------------------------------ plants
def grass(c, x, y, s, width=1.1, color="plastid"):
    """A tuft of grass, s high."""
    for u, v, b in ((-0.42, 0.62, -0.14), (-0.18, 0.92, -0.05), (0.04, 1.0, 0.0), (0.25, 0.85, 0.08), (0.46, 0.55, 0.16)):
        c.spline(at([(u * 0.15, 0), (u * 0.45 - b * 0.2, v * 0.55), (u, v)], x, y, s), color=color, width=width)


def blade(c, p, q, r, wide, fill=GREEN, width=0.6):
    """A leaf blade that starts at p, bends towards q and ends in a point at r."""
    mid = bend(p, q, r, 10)
    left, right = [], []
    for k, (a, b) in enumerate(mid):
        i, j = max(k - 1, 0), min(k + 1, 10)
        dx, dy = mid[j][0] - mid[i][0], mid[j][1] - mid[i][1]
        n = math.hypot(dx, dy) or 1
        h = wide * (0.55 + 0.45 * math.sin(math.pi * min(1, k / 8))) * (1 - (k / 10) ** 3)
        left.append((a - dy / n * h, b + dx / n * h))
        right.append((a + dy / n * h, b - dx / n * h))
    c.spline(left + right[-2::-1], color="plastid", width=width, closed=True, fill=fill)
    c.spline(mid[:-1], color="plastid", width=0.7 * width)


def rice(c, x, y, s, width=0.6):
    """A plant of rice, s high, with narrow leaves that bend over and one hanging ear of grain."""
    for q, r, h in (((-0.10, 0.70), (-0.42, 0.62), 0.030), ((0.10, 0.75), (0.46, 0.66), 0.030), ((-0.04, 0.80), (-0.22, 0.92), 0.028),
                    ((0.03, 0.70), (0.20, 0.95), 0.028)):
        pts = at([(0, 0), q, r], x, y, s)
        blade(c, *pts, h * s, width=width)
    ear = bend(*at([(0.0, 0.0), (0.02, 1.15), (0.30, 0.98)], x, y, s), 10)
    c.spline(ear, color="plastid", width=1.6 * width)
    for a, b in ear[7:]:
        c.circle((a, b - 0.03 * s), 0.026 * s, fill=tint("accent", 0.6), color="plastid", width=0.4)


def tree(c, x, y, h, r=0.26, width=0.7, fill=GREEN):
    """A broad tree, h high, with a crown of half width r times h."""
    c.polygon([(x - 0.045 * h, y), (x + 0.045 * h, y), (x + 0.028 * h, y + 0.55 * h), (x - 0.028 * h, y + 0.55 * h)],
              fill=MUD, color="ink", width=width)
    pts = [(-0.70, 0.40), (-1.0, 0.54), (-0.94, 0.72), (-0.66, 0.86), (-0.30, 0.97), (0.10, 1.0), (0.52, 0.92), (0.90, 0.76),
           (1.0, 0.57), (0.78, 0.42), (0.30, 0.38), (-0.25, 0.36)]
    c.spline([(x + r * h * a, y + h * b) for a, b in pts], color="ink", width=width, closed=True, fill=fill)


def leaf(c, x, y, s, turn, fill=GREEN, width=0.6, edge="plastid"):
    """A broad pointed leaf, s long, that starts at (x, y)."""
    c.spline(at([(0, 0), (0.25, 0.24), (0.55, 0.25), (1.0, 0.0), (0.55, -0.25), (0.25, -0.24)], x, y, s, turn), color=edge,
             width=width, closed=True, fill=fill)
    c.path(at([(0, 0), (0.88, 0)], x, y, s, turn), color=edge, width=0.8 * width)


def bean(c, x, y, s, width=0.8, nodules=True, leaves=4):
    """A bean plant, s high over the ground at y, with leaves of three leaflets and round nodules on its roots. A lower
    number of leaves cuts the shoot short."""
    shoot = [(0, 0), (0.03, 0.4), (-0.01, 0.8), (0.02, 0.96)] if leaves == 4 else [(0, 0), (0.02, 0.14), (0.02, 0.30)]
    c.spline(at(shoot, x, y, s), color="plastid", width=2.0 * width)
    spots = ((0.36, 1, 0.24), (0.52, -1, 0.24), (0.74, 1, 0.20), (0.90, -1, 0.18)) if leaves == 4 else ((0.15, 1, 0.24), (0.28, -1, 0.22))
    for v, side, long in spots:
        a = 28 if side > 0 else 152
        p = at([(0.02, v)], x, y, s)[0]
        q = at([(long * math.cos(math.radians(a)), long * math.sin(math.radians(a)))], *p, s)[0]
        c.path([p, q], color="plastid", width=width)
        for d in (78, -78, 0):
            leaf(c, *q, 0.17 * s, a - 20 * side + d * 0.85, width=0.6 * width)
    root = "ink"
    c.spline(at([(0, 0), (0.02, -0.30), (-0.02, -0.68)], x, y, s), color=root, width=1.8 * width)
    side = [[(0, -0.06), (0.22, -0.18), (0.42, -0.34)], [(0, -0.10), (-0.22, -0.22), (-0.42, -0.30)],
            [(0.01, -0.28), (0.18, -0.42), (0.30, -0.60)], [(0.01, -0.32), (-0.18, -0.46), (-0.28, -0.64)]]
    for p in side:
        c.spline(at(p, x, y, s), color=root, width=width)
    if nodules:
        for a, b in ((0.13, -0.09), (0.25, -0.24), (0.34, -0.23), (-0.13, -0.20), (-0.27, -0.19), (-0.33, -0.30), (0.12, -0.41),
                     (0.24, -0.45), (-0.12, -0.38), (-0.21, -0.55), (0.05, -0.17), (-0.05, -0.50)):
            c.circle(at([(a, b)], x, y, s)[0], 0.036 * s, fill=tint("accent", 0.55), color="ink", width=0.7 * width)


# ------------------------------------------------------------------------------------------------ places
def cloud(c, x, y, s=0.3, rain=0, fall=0.6, width=0.8):
    """A cloud about 2.4s wide, with `rain` lines of rain under it."""
    for k in range(rain):
        q = -0.75 + 1.5 * k / max(rain - 1, 1)
        c.segment((x + q * s, y - 0.2 * s), (x + q * s - 0.15 * s, y - (0.2 + fall) * s), color="water", width=1.2 * width)
    pts = [(-1.15, 0.0), (-1.1, 0.32), (-0.72, 0.45), (-0.55, 0.78), (-0.1, 0.9), (0.28, 0.72), (0.5, 0.62), (0.8, 0.58),
           (0.98, 0.34), (1.18, 0.2), (1.12, 0.0), (0.5, -0.06), (-0.4, -0.05)]
    c.spline([(x + s * a, y + s * b) for a, b in pts], color="ink", width=width, closed=True, fill=tint("water", 0.88))


def boulder(c, x, y, s, width=0.8):
    """A grey rock, 2s wide, with a few cracks and moss on it."""
    c.polygon(at([(-1.0, 0.0), (-0.92, 0.42), (-0.55, 0.88), (0.02, 1.02), (0.50, 0.84), (0.86, 0.50), (1.0, 0.0)], x, y, s),
              fill=ROCK, color="ink", width=width)
    for p in ([(-0.40, 0.90), (-0.28, 0.55), (-0.45, 0.28)], [(-0.28, 0.55), (0.08, 0.42)], [(0.40, 0.86), (0.36, 0.52), (0.56, 0.22)]):
        c.path(at(p, x, y, s), color="ink", width=0.7 * width)


# The outline of Lake 226, roughly after the photograph in Schindler (1974): two basins that meet at a neck near (0, 0).
UPPER = [(0.16, 0.30), (-0.08, 0.72), (0.02, 1.25), (0.50, 1.72), (1.20, 1.95), (2.05, 2.30), (2.95, 2.25), (3.55, 1.75),
         (3.60, 1.10), (3.15, 0.62), (2.40, 0.45), (1.70, 0.10), (1.05, -0.12), (0.62, -0.22)]
LOWER = [(0.62, -0.22), (0.72, -0.66), (0.50, -1.20), (-0.10, -1.62), (-0.95, -1.80), (-1.75, -2.15), (-2.70, -2.20), (-3.45, -1.75),
         (-3.60, -1.10), (-3.10, -0.60), (-2.35, -0.40), (-1.55, -0.02), (-0.75, 0.22), (0.16, 0.30)]


def lake(c, x, y, s, width=0.8, upper=tint("wall", 0.25), lower=tint("water", 0.05), edge="ink"):
    """The lake with its curtain, about 7.2s wide."""
    from bhb.figlib.bio import shape as sh
    a, b = sh.spline(UPPER, 6), sh.spline(LOWER, 6)
    c.polygon(at([tuple(p) for p in b], x, y, s), fill=lower, color=edge, width=width)
    c.polygon(at([tuple(p) for p in a], x, y, s), fill=upper, color=edge, width=width)
    c.path(at([(0.16, 0.30), (0.62, -0.22)], x, y, s), color="white", width=3.2 * width)
    c.path(at([(0.12, 0.35), (0.66, -0.27)], x, y, s), color="accent", width=2.0 * width)


def letter(c, x, y, name, r=0.24, fill="white"):
    """The letter of an element in a circle."""
    c.circle((x, y), r, fill=fill, color="ink", width=0.8)
    c.text((x, y), name, pos="center", size="footnotesize", color="ink")
