"""Helpers shared by the figures of E1, Chapter 5, "Selection in the wild"."""

import math

from bhb.figlib import tint

CODE = "E1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
FEATHER = tint("ink", 0.62)   # the brown body of a ground finch, drawn in grey


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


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


def finch_head(c, x, y, s=1.0, depth=0.7, width=0.9, facing=1):
    """The head of a ground finch from the side, about 2.2s high. `depth` is the depth of the beak at its base, in
    units of s. Return the top and the bottom of the base of the beak."""
    def at(pts):
        return [(x + facing * s * a, y + s * b) for a, b in pts]
    top, bot, long = 0.10 + 0.52 * depth, 0.10 - 0.48 * depth, 0.75 + 0.35 * depth
    rise = 0.12 * depth
    chest = [(-1.25, -1.25), (-1.12, -0.55), (-0.98, 0.0), (-0.74, 0.5), (-0.32, 0.8 + rise)]
    chest += bend((-0.05, 0.86 + rise), (0.5, 0.82 + rise), (0.8, top), 5)
    chest += [(0.86, 0.1)] + bend((0.78, bot), (0.6, bot - 0.22), (0.62, min(-0.62, bot - 0.32)), 3)
    chest += [(0.74, -1.0), (0.9, -1.25)]
    c.spline(at(chest), color="ink", width=width, fill=FEATHER, closed=False)
    tip = (0.8 + long, 0.0)
    upper = bend((0.78, top), (0.8 + 0.62 * long, top + 0.02), tip) + bend(tip, (0.8 + 0.5 * long, 0.1), (0.72, 0.06))
    lower = bend((0.72, 0.06), (0.8 + 0.5 * long, 0.1), (tip[0] - 0.06, 0.0)) + bend(
        (tip[0] - 0.1, -0.03), (0.8 + 0.6 * long, bot + 0.02), (0.76, bot))
    c.polygon(at(lower), fill=tint("accent", 0.45), color="ink", width=width)
    c.polygon(at(upper), fill=tint("accent", 0.6), color="ink", width=width)
    c.circle((x + facing * 0.3 * s, y + 0.34 * s), 0.13 * s, fill="ink", color="ink", width=0.4)
    c.circle((x + facing * 0.34 * s, y + 0.38 * s), 0.035 * s, fill="white", color=None)
    return at([(0.8, top)])[0], at([(0.8, bot)])[0]


SPECKS = [(0.22, 0.28, 0.07), (0.45, 0.2, 0.06), (0.62, 0.02, 0.075), (0.85, -0.08, 0.06), (0.34, 0.04, 0.05),
          (0.55, -0.16, 0.06), (0.2, -0.04, 0.055), (0.38, -0.36, 0.06), (0.55, -0.5, 0.05), (0.24, -0.5, 0.06)]


def moth(c, x, y, s=0.5, dark=False, width=0.7):
    """A peppered moth at rest, seen from above with its head up and its wings flat, about 2s wide."""
    fill = tint("ink", 0.18) if dark else tint("ink", 0.9)
    for side in (-1, 1):
        def at(pts, side=side):
            return [(x + side * s * a, y + s * b) for a, b in pts]
        hind = [(0.05, -0.05), (0.5, -0.2), (0.74, -0.42), (0.62, -0.7), (0.34, -0.76), (0.08, -0.5)]
        fore = [(0.05, 0.4), (0.4, 0.36), (0.86, 0.1), (1.1, -0.16), (0.98, -0.3), (0.5, -0.26), (0.08, -0.1)]
        c.spline(at(hind), color="ink", width=width, closed=True, fill=fill)
        c.spline(at(fore), color="ink", width=width, closed=True, fill=fill)
        for a, b, r in SPECKS:
            if not dark:
                c.circle((x + side * s * a, y + s * b), r * s * 0.8, color=None, fill=tint("ink", 0.25))
        c.spline(at([(0.03, 0.52), (0.14, 0.7), (0.34, 0.8)]), color="ink", width=width)
    c.spline(oval(x, y - 0.02 * s, 0.1 * s, 0.56 * s), color="ink", width=width, closed=True,
             fill="ink" if dark else tint("ink", 0.7))


def fruit(c, x, y, r=0.3, width=0.7):
    """A large woody fruit with spines."""
    for k in range(9):
        a = 2 * math.pi * k / 9 + 0.2
        c.polygon([(x + r * math.cos(a - 0.17), y + r * math.sin(a - 0.17)), (x + 1.5 * r * math.cos(a),
                  y + 1.5 * r * math.sin(a)), (x + r * math.cos(a + 0.17), y + r * math.sin(a + 0.17))],
                  fill=tint("ink", 0.25), color="ink", width=width)
    c.circle((x, y), r, fill=tint("ink", 0.45), color="ink", width=width)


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


def slab(c, x0, x1, y0, y1, fill, edge="ink", width=0.7):
    """An upright bar from y0 to y1."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width)
