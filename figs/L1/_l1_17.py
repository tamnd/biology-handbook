"""Helpers shared by the figures of L1, Chapter 17, "People in the web". A drawing is made in inches."""

import math
import random

from bhb.figlib import tint

CODE = "L1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
LINE = 0.165               # the distance of two lines of a label, in inches
GREEN = tint("plastid", 0.45)
LEAF = tint("plastid", 0.2)
WATER = tint("water", 0.72)
SOIL = tint("membrane", 0.62)
WOOD = tint("membrane", 0.40)
NIGHT = tint("ink", 0.80)
DAY = tint("water", 0.92)
GLOW = tint("membrane", 0.80)      # the light of a lamp or a window
WALL = tint("ink", 0.92)
ASPHALT = tint("ink", 0.62)
FUR = tint("membrane", 0.45)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def turned(pts, x, y, s=1.0, turn=0.0, flip=1):
    """The points scaled by s, turned by `turn` degrees and moved to (x, y). flip = -1 mirrors them first."""
    t = math.radians(turn)
    return [(x + s * (flip * a * math.cos(t) - b * math.sin(t)), y + s * (flip * a * math.sin(t) + b * math.cos(t))) for a, b in pts]


def oval(x, y, a, b, turn=0.0, n=24):
    return turned([(a * math.cos(2 * math.pi * k / n), b * math.sin(2 * math.pi * k / n)) for k in range(n)], x, y, 1.0, turn)


def bend(p, q, r, n=14):
    """Points of the curve from p to r that is pulled towards q."""
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * q[0] + t * t * r[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * q[1] + t * t * r[1])
            for t in (k / n for k in range(n + 1))]


def box(c, x0, x1, y0, y1, fill=None, edge="ink", width=0.7, dash="solid"):
    """A rectangle with its sides along the axes."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, dash=dash)


def words(c, x, y, *lines, pos="center", color="ink", **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(lines):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0, over=(0.03, 0.06), at=None):
    """The axes of a plot in the units of the data, with names in words; `at` places them in a drawing in inches."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    f = ph.Frame(c, xr, yr, box=at)
    b = at or (x0, y0, x1, y1)
    ox, oy = over[0] * (b[2] - b[0]), over[1] * (b[3] - b[1])
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels, grid=False, over=(ox, oy))
    if xname:
        c.text(((b[0] + b[2]) / 2, b[1]), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((b[0], b[3] + oy), yname, pos="above right", gap=2, color="mutedtext")
    return f


# ------------------------------------------------------------------------------------------------ the street
def house(c, x0, x1, y, high, floors=3, wide=2, lit=(), wall=WALL, roof=0.32, dark=None, width=0.8):
    """A house from the front with rows of windows, the lowest first; `lit` holds the pairs (floor, window) with light."""
    box(c, x0, x1, y, y + high, wall, width=width)
    m = (x0 + x1) / 2
    c.polygon([(x0 - 0.05, y + high), (x1 + 0.05, y + high), (m, y + high + roof)], fill=tint("ink", 0.45), color="ink", width=width)
    fh, ww = high / floors, (x1 - x0) / wide
    for i in range(floors):
        for j in range(wide):
            a, b = x0 + (j + 0.27) * ww, y + (i + 0.28) * fh
            on = (i, j) in lit
            box(c, a, a + 0.46 * ww, b, b + 0.48 * fh, GLOW if on else (dark or tint("ink", 0.55)), width=width * 0.8)
            c.segment((a + 0.23 * ww, b), (a + 0.23 * ww, b + 0.48 * fh), color="ink", width=width * 0.6)


def lamp(c, x, y, high, arm=0.0, width=2.2):
    """A street lamp on a post; `arm` is how far its head stands out. Returns the point where the light starts."""
    c.path([(x, y), (x, y + high), (x + arm, y + high)] if arm else [(x, y), (x, y + high)], color="ink", width=width)
    hx, hy = x + arm, y + high
    c.polygon([(hx - 0.05, hy + 0.04), (hx + 0.05, hy + 0.04), (hx + 0.12, hy - 0.06), (hx - 0.12, hy - 0.06)], fill=tint("ink", 0.3), color="ink", width=0.7)
    c.polygon(oval(hx, hy - 0.075, 0.075, 0.035), fill="white", color="ink", width=0.6)
    return hx, hy - 0.08


def cone(c, hx, hy, y, half, fill=GLOW):
    """The light of a lamp down to the height y."""
    c.polygon([(hx - 0.07, hy), (hx + 0.07, hy), (hx + half, y), (hx - half, y)], fill=fill, color=None)


def tree(c, x, y, h=1.0, width=0.7, fill=GREEN):
    """A broad tree, h high."""
    c.polygon([(x - 0.05 * h, y), (x + 0.05 * h, y), (x + 0.03 * h, y + 0.5 * h), (x - 0.03 * h, y + 0.5 * h)], fill=WOOD, color="ink", width=width)
    c.spline(turned([(-0.32, 0.42), (-0.36, 0.62), (-0.24, 0.84), (0.0, 0.98), (0.24, 0.86), (0.36, 0.62), (0.3, 0.42), (0.12, 0.36), (-0.12, 0.36)], x, y, h),
             color="ink", width=width, closed=True, fill=fill)


def stars(c, pts, r=0.016):
    for p in pts:
        c.circle(p, r, fill="white", color=None, n=10)


def sun(c, x, y, r):
    for k in range(10):
        t = 2 * math.pi * k / 10
        c.path([(x + 1.3 * r * math.cos(t), y + 1.3 * r * math.sin(t)), (x + 1.8 * r * math.cos(t), y + 1.8 * r * math.sin(t))], color="ink", width=0.7)
    c.circle((x, y), r, fill=GLOW, color="ink", width=0.7)


# ------------------------------------------------------------------------------------------------ animals
def moth(c, x, y, s=0.22, turn=0.0, fill=None, width=0.6):
    """A moth from above with open wings, about s wide, with its head up at turn = 0."""
    fill = fill or tint("ink", 0.72)
    for m in (1, -1):
        c.polygon(turned([(0.02, 0.0), (0.30, 0.0), (0.42, -0.14), (0.30, -0.32), (0.08, -0.24)], x, y, s, turn, m), fill=fill, color="ink", width=width)
        c.polygon(turned([(0.03, 0.16), (0.30, 0.28), (0.58, 0.26), (0.56, 0.08), (0.36, -0.03), (0.04, -0.02)], x, y, s, turn, m), fill=fill, color="ink", width=width)
        c.path(turned([(0.02, 0.24), (0.09, 0.36), (0.20, 0.42)], x, y, s, turn, m), color="ink", width=width * 0.8)
    c.polygon(turned(oval(0, -0.03, 0.06, 0.25), x, y, s, turn), fill="ink", color=None)


def caterpillar(c, x, y, s=0.22, turn=0.0, fill="white", width=0.55):
    """A caterpillar, s long, that looks to the right."""
    n = 7
    for k in range(n):
        u = (k + 0.5) / n - 0.5
        q = turned([(u, 0.07 * math.sin(3 * math.pi * (u + 0.5)))], x, y, s, turn)[0]
        c.circle(q, 0.115 * s, fill="ink" if k == n - 1 else fill, color="ink", width=width, n=16)


def ant(c, x, y, s=0.09, turn=0.0, width=0.5):
    """An ant from above, about 2s long, that walks in the direction `turn` (0 is to the right)."""
    for side in (-1, 1):
        for leg in (((0.18, 0.08), (0.36, 0.4), (0.66, 0.6)), ((0.05, 0.1), (0.0, 0.48), (-0.12, 0.78)), ((-0.08, 0.08), (-0.36, 0.42), (-0.66, 0.72)),
                    ((0.66, 0.06), (0.86, 0.3), (1.12, 0.22))):
            c.path(turned([(a, side * b) for a, b in leg], x, y, s, turn), color="ink", width=width)
    for q, a, b in ((-0.58, 0.42, 0.27), (0.05, 0.27, 0.13), (0.52, 0.22, 0.2)):
        c.polygon(turned(oval(q, 0, a, b), x, y, s, turn), fill="ink", color=None)


def rat(c, x, y, s=0.5, flip=1, fill=FUR, width=0.8):
    """A brown rat from the side; (x, y) is on the ground under its middle, s the length without the tail."""
    def p(pts):
        return turned(pts, x, y, s, 0, flip)
    c.spline(p([(-0.44, 0.10), (-0.66, 0.03), (-0.90, 0.05), (-1.12, 0.01)]), color="ink", width=width * 1.9, cap="round")
    c.spline(p([(0.56, 0.15), (0.42, 0.29), (0.24, 0.35), (0.05, 0.39), (-0.22, 0.42), (-0.43, 0.31), (-0.49, 0.13), (-0.34, 0.04), (0.0, 0.03), (0.28, 0.06), (0.46, 0.09)]),
             closed=True, fill=fill, color="ink", width=width)
    c.circle(p([(0.21, 0.37)])[0], 0.06 * s, fill=fill, color="ink", width=width, n=20)
    c.circle(p([(0.39, 0.21)])[0], 0.024 * s, fill="ink", color=None, n=12)
    for u in (-0.28, 0.16):
        c.path(p([(u, 0.05), (u + 0.02, 0.0), (u + 0.12, 0.0)]), color="ink", width=width * 1.6)


def owl(c, x, y, h=0.5, width=0.7, fill=None):
    """A barn owl that sits, from the front, h high; (x, y) is between its feet."""
    fill = fill or tint("membrane", 0.62)
    c.spline(turned([(0.0, 1.0), (0.20, 0.95), (0.27, 0.78), (0.25, 0.62), (0.30, 0.42), (0.22, 0.14), (0.0, 0.03), (-0.22, 0.14), (-0.30, 0.42), (-0.25, 0.62), (-0.27, 0.78), (-0.20, 0.95)], x, y, h),
             closed=True, fill=fill, color="ink", width=width)
    c.spline(turned([(0.0, 0.56), (0.13, 0.42), (0.10, 0.18), (0.0, 0.08), (-0.10, 0.18), (-0.13, 0.42)], x, y, h), closed=True, fill="white", color=None)
    c.spline(turned([(0.0, 0.89), (0.12, 0.93), (0.20, 0.80), (0.12, 0.66), (0.0, 0.58), (-0.12, 0.66), (-0.20, 0.80), (-0.12, 0.93)], x, y, h), closed=True, fill="white", color="ink", width=width * 0.8)
    for m in (1, -1):
        c.circle(turned([(0.085, 0.79)], x, y, h, 0, m)[0], 0.035 * h, fill="ink", color=None, n=16)
        c.path(turned([(0.05, 0.05), (0.10, -0.02)], x, y, h, 0, m), color="ink", width=width * 1.3)
        c.path(turned([(0.24, 0.56), (0.19, 0.34), (0.10, 0.12)], x, y, h, 0, m), color="ink", width=width * 0.7)
    c.polygon(turned([(0.03, 0.74), (-0.03, 0.74), (0.0, 0.66)], x, y, h), fill=WOOD, color="ink", width=width * 0.6)


# ------------------------------------------------------------------------------------------------ plants
def flower(c, x, y, h=0.16, fill="white", width=0.6, r=0.026):
    """A small flower on a stalk."""
    c.segment((x, y), (x, y + h), color=LEAF, width=1.0)
    for k in range(5):
        t = 2 * math.pi * k / 5
        c.circle((x + r * math.cos(t), y + h + r * math.sin(t)), 0.75 * r, fill=fill, color="ink", width=width * 0.7, n=10)
    c.circle((x, y + h), 0.5 * r, fill=WOOD, color=None, n=10)


def rice(c, x, y, s=0.3, width=0.9):
    """A tuft of rice plants."""
    for lean, tall in ((-0.7, 0.75), (-0.32, 1.0), (0.05, 1.1), (0.4, 0.95), (0.75, 0.7)):
        c.path(bend((x + 0.1 * lean * s, y), (x + 0.25 * lean * s, y + 0.75 * tall * s), (x + lean * s, y + tall * s), 6), color=LEAF, width=width)


def hedge(c, x0, x1, y, high, seed=1, width=0.8, fill=GREEN):
    """A hedge from the side with a bumpy top."""
    r = random.Random(seed)
    n = max(3, int((x1 - x0) / 0.22))
    top = [(x0 + (x1 - x0) * k / n, y + high * (0.93 + 0.09 * r.random())) for k in range(n + 1)]
    c.polygon([(x0, y), (x1, y)] + top[::-1], fill=fill, color="ink", width=width)


def mangrove(c, x, y, s=0.4, pencils=(-0.9, -0.62, 0.55, 0.85), width=0.7):
    """A low grey mangrove about 2s wide: a short trunk, a wide crown, and breathing roots like pencils in the mud."""
    for q in pencils:
        c.segment((x + q * s, y), (x + q * s, y + 0.26 * s), color="ink", width=2.2 * width)
    for q in (-0.35, 0.0, 0.3):
        c.path(bend((x + 0.12 * q * s, y), (x + 0.1 * q * s, y + 0.4 * s), (x + q * s, y + 0.75 * s), 6), color=WOOD, width=3.4 * width)
    c.spline(turned([(-0.85, 0.62), (-0.95, 0.86), (-0.72, 1.12), (-0.38, 1.22), (-0.05, 1.38), (0.32, 1.26), (0.68, 1.14), (0.92, 0.88), (0.82, 0.62), (0.4, 0.68), (0.0, 0.58), (-0.4, 0.68)], x, y, s),
             color="ink", width=width, closed=True, fill=GREEN)


# ------------------------------------------------------------------------------------------------ the mountain
def peak(c, x, y, half, high, bands=(), width=1.0, fill=tint("ink", 0.88)):
    """A mountain with coloured bands (from, to, colour) in shares of its height."""
    def at(v):
        """The half width of the mountain at the share v of its height."""
        return half * (1 - v) ** 0.8
    c.polygon([(x - at(k / 40), y + high * k / 40) for k in range(41)] + [(x + at(k / 40), y + high * k / 40) for k in range(40, -1, -1)], fill=fill, color=None)
    for lo, hi, colour in bands:
        vs = [lo + (hi - lo) * k / 16 for k in range(17)]
        c.polygon([(x - at(v), y + high * v) for v in vs] + [(x + at(v), y + high * v) for v in vs[::-1]], fill=colour, color=None)
    c.path([(x - at(k / 40), y + high * k / 40) for k in range(41)] + [(x + at(k / 40), y + high * k / 40) for k in range(40, -1, -1)], color="ink", width=width)
    c.segment((x - half, y), (x + half, y), color="ink", width=width)


LEVELS = ("conditions", "numbers", "food web", "energy and matter")


def bars(c, x0, x1, top, rows, most, thick=0.17, step=0.42, inside=False):
    """Lying bars, each with its name above it and its number at its end. `rows` holds (name, value, colour, edge); a
    bar of the value `most` reaches from x0 to x1. With `inside` the number stands in the bar. Returns the frame that maps the values."""
    from bhb.figlib import physics as ph
    f = ph.Frame(c, (0, most), (0, 1), box=(x0, 0, x1, 1))
    for k, (name, v, fill, edge) in enumerate(rows):
        y = top - k * step
        words(c, x0 - 0.03, y + 0.10, name, pos="right")
        a, b = f(0, 0)[0], f(v, 0)[0]
        box(c, a, b, y - thick, y, fill, edge=edge, width=0.8)
        words(c, b - 0.02 if inside else b + 0.02, y - thick / 2, f"{v}", pos="left" if inside else "right")
    c.segment((x0, top + 0.06), (x0, top - (len(rows) - 1) * step - thick - 0.06), color="ink", width=0.6)
    return f
