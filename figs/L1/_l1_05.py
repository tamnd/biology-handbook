"""Helpers shared by the figures of L1, Chapter 5, "Life histories"."""

import csv
import math
import os

from bhb.figlib import tint

CODE = "L1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "L1", "mammal-lives", "extract")
SKIN = tint("ink", 0.72)   # the body of an animal
PALE = tint("ink", 0.90)
LEAF = tint("plastid", 0.55)
WATER = tint("water", 0.80)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def mammals():
    """The species of the data set, with their numbers as floats and `young`, the young in a year."""
    with open(os.path.join(DATA, "mammals.csv"), encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["mass"], r["age"], r["life"] = (float(r[k]) for k in ("adult_mass_g", "female_maturity_d", "longest_life_yr"))
        r["young"] = float(r["litter_size"]) * float(r["litters_per_year"])
    return rows


def fit(xs, ys):
    """Slope and height at 0 of the least-squares line."""
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / sum((a - mx) ** 2 for a in xs)
    return slope, my - slope * mx


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, size="footnotesize", color=color, **kw)


def lines(c, x, y, words, step=0.38, **kw):
    for k, line in enumerate(words):
        say(c, x, y - step * k, line, **kw)


def oval(x, y, a, b, turn=0.0, n=24):
    """The points of an ellipse with half axes a and b, turned by `turn` degrees."""
    t = math.radians(turn)
    out = []
    for k in range(n):
        s = 2 * math.pi * k / n
        p, q = a * math.cos(s), b * math.sin(s)
        out.append((x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)))
    return out


def bend(p, q, r, n=14):
    """Points of the curve from p to r that is pulled towards q."""
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * q[0] + t * t * r[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * q[1] + t * t * r[1]) for t in (k / n for k in range(n + 1))]


def put(x, y, s=1.0, turn=0.0, flip=False):
    """A map from the units of a drawing to the canvas."""
    t = math.radians(turn)
    m = -1 if flip else 1

    def at(pts):
        return [(x + s * (m * a * math.cos(t) - b * math.sin(t)), y + s * (m * a * math.sin(t) + b * math.cos(t)))
                for a, b in pts]
    return at


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words. xgap is how far (points) the name of the x
    axis is under the axis; the name of the y axis starts at the axis and stands above its end."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels,
                             grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")


def scale_bar(c, x, y, long, words, pos="below", gap=2):
    c.segment((x, y), (x + long, y), color="ink", width=1.6)
    say(c, x + long / 2, y, words, pos=pos, gap=gap)


# ---- plants ------------------------------------------------------------------------------------------------------

def cress(c, x, y, s=1.0, width=0.8):
    """Thale cress, about 4.4s high above the ground at y: a ring of leaves on the ground, a thin stem with side stems,
    long thin pods on alternate sides, small white flowers and thin roots."""
    at = put(x, y, s)
    for p, q, r in (((0, 0), (-0.2, -0.3), (-0.5, -0.62)), ((0, 0), (0.05, -0.4), (-0.02, -0.85)),
                    ((0, 0), (0.2, -0.3), (0.48, -0.6)), ((-0.18, -0.24), (-0.2, -0.5), (-0.28, -0.72))):
        c.path(at(bend(p, q, r)), color="muted", width=width * 0.9)
    stems = [((0, 0.1), (0.12, 2.2), (0.0, 4.1), 11), ((0.05, 1.2), (0.62, 1.7), (0.85, 3.1), 7),
             ((0.06, 1.7), (-0.55, 2.1), (-0.78, 3.4), 6)]
    for p, q, r, first in stems:
        line = bend(p, q, r, 24)
        c.path(at(line), color="plastid", width=width * 1.5)
        for n, k in enumerate(range(first, 21, 2)):
            (x0, y0), (x1, y1) = line[k], line[k + 1]
            t = math.atan2(y1 - y0, x1 - x0) + (0.75 if n % 2 else -0.75)
            foot = (x0 + 0.13 * math.cos(t), y0 + 0.13 * math.sin(t))
            u = t + (-0.3 if n % 2 else 0.3)
            long = 0.52 - 0.014 * (k - first)
            c.path(at([(x0, y0), foot]), color="plastid", width=width * 0.7)
            c.segment(*at([foot, (foot[0] + long * math.cos(u), foot[1] + long * math.sin(u))]), color="plastid",
                      width=width * 2.0)
        fx, fy = r
        for dx, dy in ((0, 0.12), (-0.15, 0.0), (0.15, 0.0)):
            for k in range(4):
                a = math.pi / 4 + k * math.pi / 2
                c.circle(at([(fx + dx + 0.055 * math.cos(a), fy + dy + 0.055 * math.sin(a))])[0], 0.05 * s,
                         fill="white", color="ink", width=width * 0.5)
    for deg, long in ((172, 1.05), (8, 1.05), (150, 0.85), (30, 0.85), (192, 0.9), (348, 0.9), (118, 0.55), (62, 0.55)):
        t = math.radians(deg)
        tip = (long * math.cos(t), 0.12 + 0.42 * long * math.sin(t))
        turn = math.degrees(math.atan2(tip[1] - 0.05, tip[0]))
        c.segment(*at([(0, 0.05), (0.5 * tip[0], 0.5 * tip[1])]), color="plastid", width=width * 1.5)
        c.spline(at(oval(0.72 * tip[0], 0.72 * tip[1], 0.33 * long, 0.13, turn)), color="ink", width=width * 0.7,
                 closed=True, fill=LEAF)


def oak(c, x, y, s=1.0, width=0.9):
    """A pedunculate oak in the open, about 4.6s high and 5s wide, with its foot at (x, y)."""
    at = put(x, y, s)
    puffs = [(-1.75, 1.7, 0.62), (-2.05, 2.5, 0.62), (-1.6, 3.25, 0.66), (-0.85, 3.85, 0.66), (0.05, 4.05, 0.66),
             (0.95, 3.8, 0.66), (1.65, 3.2, 0.66), (2.05, 2.45, 0.62), (1.75, 1.7, 0.62), (-0.95, 1.55, 0.5),
             (0.95, 1.55, 0.5)]
    for px, py, r in puffs:
        c.circle(at([(px, py)])[0], r * s, fill=LEAF, color="ink", width=width)
    c.spline(at(oval(0, 2.65, 1.95, 1.3)), color=None, width=0.1, closed=True, fill=LEAF)
    for px, py, r in puffs:
        c.circle(at([(px * 0.97, py - 0.02)])[0], r * s * 0.93, fill=LEAF, color=None)
    c.spline(at([(-0.75, 1.42), (-0.3, 1.32), (0.3, 1.32), (0.75, 1.42), (0.5, 1.9), (-0.5, 1.9)]), color=None, width=0.1,
             closed=True, fill=LEAF)
    trunk = (bend((-0.66, 0.0), (-0.34, 0.1), (-0.28, 0.95)) + bend((-0.3, 1.25), (-0.6, 1.75), (-1.55, 2.2), 8)
             + bend((-1.5, 2.26), (-0.6, 2.0), (-0.2, 1.75), 8) + bend((-0.2, 2.1), (-0.22, 2.8), (-0.5, 3.5), 8)
             + bend((-0.44, 3.52), (0.0, 2.8), (0.06, 1.9), 8) + bend((0.3, 2.1), (0.9, 2.45), (1.35, 3.0), 8)
             + bend((1.4, 2.96), (0.95, 2.15), (0.32, 1.45), 8) + bend((0.28, 0.95), (0.34, 0.1), (0.68, 0.0)))
    c.polygon(at(trunk), fill=tint("ink", 0.45), color="ink", width=width)
    for p, q, r in (((-0.95, 2.0), (-1.3, 2.4), (-1.35, 2.8)), ((-0.22, 2.7), (0.15, 3.1), (0.3, 3.6)),
                    ((0.8, 2.3), (1.3, 2.35), (1.75, 2.3)), ((-0.7, 1.85), (-1.1, 1.75), (-1.5, 1.7))):
        c.path(at(bend(p, q, r)), color="ink", width=width * 1.3)
    for cx, cy in ((-1.95, 2.95), (-1.05, 3.45), (0.75, 3.7), (1.75, 3.35), (2.0, 1.95), (-1.0, 2.55), (0.55, 2.95)):
        c.path(at([(cx + 0.24 * math.cos(a), cy + 0.15 * math.sin(a)) for a in
                   (math.radians(d) for d in range(10, 171, 20))]), color="ink", width=width * 0.6)


def acorns(c, x, y, s=1.0, width=0.9):
    """One lobed leaf of an oak with two acorns on a long stalk. About 2.2s wide and 2.2s high."""
    at = put(x, y, s)
    right = [(0.05, -0.05), (0.22, 0.1), (0.2, 0.32), (0.5, 0.42), (0.55, 0.62), (0.33, 0.76), (0.62, 0.95),
             (0.66, 1.18), (0.4, 1.27), (0.55, 1.5), (0.48, 1.7), (0.22, 1.72), (0.0, 1.86)]
    leaf = right + [(-a, b) for a, b in right[-2::-1]]
    turn = put(-0.55, 0.1, 0.95, 22)
    c.spline(at(turn(leaf)), color="ink", width=width, closed=True, fill=LEAF)
    c.path(at(turn([(0, -0.3), (0, 1.65)])), color="ink", width=width)
    for a, b in ((0.35, 0.5), (0.8, 1.05), (1.2, 1.55)):
        for side in (-1, 1):
            c.segment(*at(turn([(0, a), (side * 0.38, b)])), color="ink", width=width * 0.6)
    c.path(at(bend((-0.45, -0.18), (0.1, 0.1), (0.62, 0.95))), color="ink", width=width * 1.2)
    for ax, ay, t in ((0.62, 1.0, -8), (0.3, 0.32, -65)):
        nut = put(ax, ay, 1.0, t)
        c.spline(at(nut([(-0.17, 0.14), (-0.18, 0.4), (-0.1, 0.62), (0.0, 0.7), (0.1, 0.62), (0.18, 0.4),
                         (0.17, 0.14)])), color="ink", width=width, closed=True, fill=tint("accent", 0.62))
        c.spline(at(nut([(-0.22, 0.2), (-0.2, 0.05), (0.0, -0.05), (0.2, 0.05), (0.22, 0.2), (0.0, 0.24)])),
                 color="ink", width=width, closed=True, fill=tint("ink", 0.4))


# ---- animals -----------------------------------------------------------------------------------------------------

def guppy(c, x, y, s=0.4, male=True, flip=False, width=0.7, fill=None, turn=0.0, spots=True):
    """A guppy from the side, looking to the right. A female is about 2s long, a male about 1.7s with a larger tail
    fin and spots."""
    at = put(x, y, s, turn, flip)
    fill = fill or (PALE if male else SKIN)
    if male:
        body = [(0.75, 0.02), (0.5, 0.2), (0.15, 0.26), (-0.3, 0.16), (-0.6, 0.09), (-0.6, -0.09), (-0.3, -0.16),
                (0.15, -0.24), (0.5, -0.18)]
        tail = [(-0.57, 0.09), (-0.8, 0.3), (-1.12, 0.36), (-1.2, 0.0), (-1.12, -0.36), (-0.8, -0.3), (-0.57, -0.09)]
        back = [(0.02, 0.25), (-0.2, 0.52), (-0.5, 0.45), (-0.3, 0.16)]
    else:
        body = [(1.0, 0.04), (0.7, 0.25), (0.2, 0.34), (-0.35, 0.2), (-0.75, 0.1), (-0.75, -0.1), (-0.35, -0.24),
                (0.1, -0.44), (0.55, -0.36), (0.85, -0.14)]
        tail = [(-0.72, 0.1), (-1.0, 0.27), (-1.22, 0.2), (-1.24, 0.0), (-1.22, -0.2), (-1.0, -0.27), (-0.72, -0.1)]
        back = [(0.05, 0.33), (-0.15, 0.55), (-0.42, 0.45), (-0.3, 0.2)]
    c.spline(at(tail), color="ink", width=width, closed=True, fill=tint("accent", 0.6) if male else fill)
    c.spline(at(back), color="ink", width=width, closed=True, fill=fill)
    c.spline(at(body), color="ink", width=width, closed=True, fill=fill)
    if male and spots:
        for a, b, r in ((0.2, 0.06, 0.08), (-0.12, -0.04, 0.07), (-0.38, 0.03, 0.05)):
            c.circle(at([(a, b)])[0], r * s, fill="accent", color=None)
    c.circle(at([((0.55 if male else 0.77), 0.07)])[0], 0.055 * s, fill="ink", color=None)


def hunter(c, x, y, s=1.0, flip=False, width=0.9, turn=0.0):
    """A pike cichlid from the side: long and low, with a long fin on the back. About 2.3s long."""
    at = put(x, y, s, turn, flip)
    c.spline(at([(0.45, 0.22), (0.2, 0.44), (-0.3, 0.42), (-0.72, 0.36), (-0.82, 0.12)]), color="ink", width=width,
             closed=True, fill=tint("ink", 0.62))
    c.spline(at([(-0.2, -0.2), (-0.42, -0.4), (-0.76, -0.32), (-0.8, -0.1)]), color="ink", width=width, closed=True,
             fill=tint("ink", 0.62))
    c.spline(at([(-0.86, 0.11), (-1.08, 0.24), (-1.26, 0.18), (-1.3, 0.0), (-1.26, -0.18), (-1.08, -0.24),
                 (-0.86, -0.11)]), color="ink", width=width, closed=True, fill=tint("ink", 0.62))
    c.spline(at([(1.1, 0.0), (0.92, 0.14), (0.6, 0.24), (0.1, 0.27), (-0.5, 0.2), (-0.9, 0.12), (-0.9, -0.12),
                 (-0.5, -0.19), (0.1, -0.26), (0.6, -0.24), (0.95, -0.12)]), color="ink", width=width, closed=True,
             fill=tint("ink", 0.45))
    c.path(at([(1.08, -0.01), (0.86, -0.05), (0.76, -0.03)]), color="ink", width=width)
    c.circle(at([(0.76, 0.1)])[0], 0.055 * s, fill="white", color="ink", width=width * 0.7)
    c.spline(at([(0.42, -0.02), (0.22, 0.06), (0.14, -0.06), (0.26, -0.14)]), color="ink", width=width * 0.7, closed=True,
             fill=tint("ink", 0.62))
    c.circle(at([(-0.84, 0.03)])[0], 0.045 * s, fill="ink", color=None)


def killifish(c, x, y, s=0.45, flip=False, width=0.7):
    """A jumping guabine from the side: a small round-tailed fish with its back fin far behind."""
    at = put(x, y, s, 0, flip)
    c.spline(at([(-0.35, 0.18), (-0.5, 0.36), (-0.68, 0.3), (-0.62, 0.12)]), color="ink", width=width, closed=True, fill=PALE)
    c.spline(at([(-0.2, -0.18), (-0.4, -0.38), (-0.64, -0.3), (-0.6, -0.12)]), color="ink", width=width, closed=True,
             fill=PALE)
    c.spline(at(oval(-0.98, 0.0, 0.24, 0.2)), color="ink", width=width, closed=True, fill=PALE)
    c.spline(at([(0.9, 0.08), (0.6, 0.2), (0.0, 0.22), (-0.6, 0.13), (-0.84, 0.1), (-0.84, -0.1), (-0.6, -0.13),
                 (0.0, -0.21), (0.6, -0.19), (0.86, -0.04)]), color="ink", width=width, closed=True, fill="white")
    c.circle(at([(0.66, 0.07)])[0], 0.055 * s, fill="ink", color=None)


def salmon(c, x, y, s=1.0, flip=False, width=0.9, fill=None, dead=False, turn=0.0):
    """A salmon from the side, about 2.4s long, with its small fat fin before the tail."""
    at = put(x, y, s, 180 + turn if dead else turn, flip)
    fill = fill or PALE
    fin = fill
    for pts in ([(0.2, 0.3), (0.08, 0.52), (-0.18, 0.46), (-0.22, 0.26)], [(-0.2, -0.28), (-0.34, -0.46), (-0.42, -0.24)],
                [(-0.55, -0.18), (-0.72, -0.36), (-0.82, -0.13)], [(-0.68, 0.16), (-0.8, 0.27), (-0.84, 0.13)],
                [(0.5, -0.24), (0.3, -0.42), (0.28, -0.28)]):
        c.polygon(at(pts), fill=fin, color="ink", width=width * 0.8)
    c.polygon(at([(-0.95, 0.09), (-1.28, 0.33), (-1.2, 0.0), (-1.28, -0.33), (-0.95, -0.09)]), fill=fin, color="ink",
              width=width)
    c.spline(at([(1.15, 0.0), (0.9, 0.16), (0.5, 0.28), (0.0, 0.31), (-0.55, 0.19), (-1.0, 0.09), (-1.0, -0.09),
                 (-0.55, -0.18), (0.0, -0.3), (0.5, -0.29), (0.95, -0.14)]), color="ink", width=width, closed=True, fill=fill)
    c.path(at([(1.12, -0.03), (0.94, -0.05), (0.84, -0.02)]), color="ink", width=width * 0.8)
    c.path(at(bend((0.68, 0.18), (0.56, 0.0), (0.68, -0.2), 6)), color="ink", width=width * 0.7)
    ex, ey = at([(0.86, 0.06)])[0]
    if dead:
        q = 0.05 * s
        c.segment((ex - q, ey - q), (ex + q, ey + q), color="ink", width=width * 0.8)
        c.segment((ex - q, ey + q), (ex + q, ey - q), color="ink", width=width * 0.8)
    else:
        c.circle((ex, ey), 0.045 * s, fill="ink", color=None)


def nest(c, x, y, s=1.0, eggs=4, extra=0, width=0.8):
    """A cup nest cut open, with eggs; `extra` of them in the accent colour. About 2.4s wide."""
    at = put(x, y, s)
    n = eggs + extra
    for k in range(n):
        ex = (k - (n - 1) / 2) * 0.36
        c.spline(at(oval(ex, 0.2 + 0.12 * (k % 2), 0.16, 0.22, 8 * (-1) ** k)), color="ink", width=width, closed=True,
                 fill=tint("accent", 0.35) if k >= eggs else "white")
    bowl = bend((-1.2, 0.35), (-0.95, -0.7), (0, -0.72), 10) + bend((0, -0.72), (0.95, -0.7), (1.2, 0.35), 10)
    inner = bend((0.95, 0.35), (0.75, -0.05), (0, -0.06), 10) + bend((0, -0.06), (-0.75, -0.05), (-0.95, 0.35), 10)
    c.polygon(at(bowl + inner), fill=tint("ink", 0.55), color="ink", width=width)
    for a, b in ((-0.9, 0.02), (-0.66, -0.2), (-0.36, -0.36), (0.0, -0.4), (0.36, -0.34), (0.62, -0.14)):
        c.segment(*at([(a, b), (a + 0.24, b + 0.14)]), color="ink", width=width * 0.5)


def tit(c, x, y, s=1.0, flip=False, width=0.8):
    """A great tit from the side, about 2.2s long: dark cap, white cheek, pale breast with a dark line."""
    at = put(x, y, s, 0, flip)
    c.polygon(at([(-0.62, 0.05), (-1.4, -0.32), (-1.32, -0.46), (-0.5, -0.24)]), fill=tint("ink", 0.35), color="ink",
              width=width)
    c.spline(at([(0.62, 0.62), (0.42, 0.84), (0.12, 0.8), (-0.12, 0.5), (-0.5, 0.2), (-0.72, -0.05), (-0.4, -0.36),
                 (0.1, -0.44), (0.5, -0.2), (0.62, 0.15), (0.66, 0.4)]), color="ink", width=width, closed=True,
             fill=tint("accent", 0.82))
    c.spline(at([(0.66, 0.6), (0.44, 0.85), (0.12, 0.81), (-0.06, 0.58), (0.05, 0.52), (0.3, 0.66), (0.5, 0.6)]),
             color="ink", width=width * 0.6, closed=True, fill="ink")
    c.spline(at(oval(0.3, 0.52, 0.17, 0.12, -10)), color="ink", width=width * 0.5, closed=True, fill="white")
    c.spline(at([(0.0, 0.3), (-0.4, 0.2), (-0.95, -0.2), (-0.35, -0.18), (0.05, 0.0)]), color="ink", width=width,
             closed=True, fill=tint("ink", 0.5))
    c.polygon(at([(0.62, 0.64), (0.86, 0.56), (0.64, 0.5)]), fill="ink", color="ink", width=width * 0.5)
    c.circle(at([(0.5, 0.66)])[0], 0.035 * s, fill="white", color=None)
    c.path(at([(0.52, 0.42), (0.5, 0.1), (0.32, -0.25)]), color="ink", width=width * 2)
    for a in (0.0, 0.18):
        c.path(at([(a, -0.42), (a + 0.05, -0.68), (a + 0.22, -0.7)]), color="ink", width=width)


def bat(c, x, y, s=1.0, width=0.8, fill=None):
    """A bat in flight seen from below, about 3s wide, with four long fingers in each wing."""
    fill = fill or tint("ink", 0.55)
    for m in (False, True):
        at = put(x, y, s, 0, m)
        wrist = (0.72, 0.42)
        tips = [(1.52, 0.18), (1.2, -0.42), (0.78, -0.5), (0.35, -0.42)]
        edge = [(0.1, 0.18), (0.4, 0.12), wrist, tips[0]]
        for p, q in zip(tips, tips[1:]):
            edge += bend(p, ((p[0] + q[0]) / 2 - 0.02, (p[1] + q[1]) / 2 + 0.14), q, 5)[1:]
        edge += bend(tips[3], (0.2, -0.25), (0.06, -0.42), 5)[1:]
        c.polygon(at(edge), fill=fill, color="ink", width=width)
        for t in tips[1:3]:
            c.segment(*at([wrist, t]), color="ink", width=width * 0.6)
        c.polygon(at([(0.03, 0.4), (0.12, 0.62), (0.16, 0.36)]), fill=fill, color="ink", width=width * 0.8)
    c.spline(oval(x, y, 0.15 * s, 0.36 * s), color="ink", width=width, closed=True, fill=tint("ink", 0.35))
    c.circle((x, y + 0.36 * s), 0.13 * s, fill=tint("ink", 0.35), color="ink", width=width)


def mouse(c, x, y, s=1.0, flip=False, width=0.8, fill=None):
    """A house mouse from the side, about 1.6s long without its tail."""
    at = put(x, y, s, 0, flip)
    fill = fill or SKIN
    c.path(at(bend((-0.72, -0.1), (-1.2, -0.35), (-1.62, 0.02))), color="ink", width=width * 1.4)
    c.spline(at([(0.86, -0.02), (0.66, 0.2), (0.38, 0.3), (0.05, 0.4), (-0.4, 0.38), (-0.74, 0.1), (-0.72, -0.24),
                 (-0.3, -0.3), (0.3, -0.28), (0.66, -0.18)]), color="ink", width=width, closed=True, fill=fill)
    c.spline(at(oval(0.36, 0.36, 0.15, 0.17, -20)), color="ink", width=width, closed=True, fill=PALE)
    c.circle(at([(0.62, 0.1)])[0], 0.04 * s, fill="ink", color=None)
    for a in (-0.45, 0.35):
        c.path(at([(a, -0.28), (a + 0.05, -0.4), (a + 0.2, -0.4)]), color="ink", width=width)
    for q in (-0.1, 0.02, 0.12):
        c.segment(*at([(0.78, -0.02), (1.05, q)]), color="ink", width=width * 0.4)
