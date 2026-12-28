"""Helpers shared by the figures of E1, Chapter 11, "Cooperation and conflict". Each figure is drawn in centimetres on
the page: `sheet` fixes the view, so that a length in the program is a length in print."""

import math

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "E1"
GREY = tint("ink", 0.72)
PALE = tint("ink", 0.88)
WARM = tint("accent", 0.72)
FAINT = tint("accent", 0.88)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the view to a sheet of `width` by `height` centimetres."""
    c.view(0, width, 0, height)


def words(c, x, y, text, pos="center", color="ink"):
    """Words at the size of the labels of a drawing."""
    c.text((x, y), r"\strut " + text, pos=pos, size="small", color=color)


def box(c, x0, y0, x1, y1, fill=None, edge="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width)


def frame(c, xr, yr, at, xticks, yticks, xname="", yname="", xticklabels=None, yticklabels=None):
    """A graph in the box `at` = (x0, y0, x1, y1) of the sheet, with the name of the upright axis above it and the
    name of the level axis under the middle of it."""
    f = ph.Frame(c, xr, yr, box=at)
    f.axes(x="", y="", xticks=xticks, yticks=yticks, grid=False, over=(0.25, 0.25), xticklabels=xticklabels,
           yticklabels=yticklabels)
    if xname:
        words(c, (at[0] + at[2]) / 2, at[1] - 0.78, xname)
    if yname:
        words(c, at[0] - 0.55, at[3] + 0.55, yname, pos="right")
    return f


def bars(c, at, top, step, items):
    """A bar chart in the box `at` on a scale from 0 to `top`: items are (value, text of the value, name, fill)."""
    x0, y0, x1, y1 = at

    def y(v):
        return y0 + (y1 - y0) * v / top

    for k in range(1, round(top / step) + 1):
        c.segment((x0, y(k * step)), (x1, y(k * step)), color="light", width=0.5, layer=0)
    for k in range(round(top / step) + 1):
        c.label((x0, y(k * step)), f"{k * step:g}", pos="left", size="footnotesize", tick=True)
    c.segment((x0, y0), (x1, y0), width=0.9)
    each = (x1 - x0) / len(items)
    for k, (value, shown, name, fill) in enumerate(items):
        mid = x0 + (k + 0.5) * each
        if value > 0:
            box(c, mid - 0.27 * each, y0, mid + 0.27 * each, y(value), fill=fill, width=0.9)
        words(c, mid, y(value) + 0.28, shown)
        words(c, mid, y0 - 0.32, name)


def oval(c, x, y, a, b, turn=0.0, n=48, **kw):
    """An ellipse with the half axes a and b, turned by `turn` degrees."""
    s, t = math.sin(math.radians(turn)), math.cos(math.radians(turn))
    pts = [(a * math.cos(2 * math.pi * i / n), b * math.sin(2 * math.pi * i / n)) for i in range(n)]
    c.path([(x + p * t - q * s, y + p * s + q * t) for p, q in pts], closed=True, **kw)


def place(x, y, s, flip=1):
    """A map from the units of a small drawing to the sheet."""
    return lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]


def bee(c, x, y, s, fill="white", flip=1, width=0.8):
    """A bee from the side, about 2 s long, with its middle at (x, y)."""
    at = place(x, y, s, flip)
    for a in (-0.2, 0.05, 0.3):
        c.path(at([(a, -0.2), (a + 0.05, -0.42), (a - 0.05, -0.55)]), width=width * 0.8)
    c.spline(at([(-0.05, 0.05), (-0.3, 0.12), (-0.75, 0.05), (-1.05, -0.18), (-0.75, -0.3), (-0.3, -0.25),
                 (-0.05, -0.12)]), closed=True, fill=fill, width=width)
    for a, hi, lo in ((-0.35, 0.12, -0.26), (-0.58, 0.1, -0.29), (-0.8, 0.02, -0.29)):
        c.path(at([(a, hi), (a - 0.04, (hi + lo) / 2), (a, lo)]), width=width * 1.5)
    oval(c, *at([(0.12, -0.02)])[0], 0.26 * s, 0.22 * s, fill=GREY, width=width)
    oval(c, *at([(0.5, -0.03)])[0], 0.15 * s, 0.16 * s, fill="white", width=width)
    c.path(at([(0.58, 0.1), (0.68, 0.26), (0.82, 0.28)]), width=width * 0.8)
    c.spline(at([(0.1, 0.18), (-0.1, 0.5), (-0.45, 0.68), (-0.6, 0.5), (-0.25, 0.24)]), closed=True, fill="white",
             width=width * 0.8)


def fish(c, x, y, s, fill="white", flip=1, width=0.8, stripe=False):
    """A fish from the side, about 2 s long, with its middle at (x, y) and its head to the right."""
    at = place(x, y, s, flip)
    c.spline(at([(-0.7, 0), (-1.05, 0.34), (-0.95, 0), (-1.05, -0.34)]), closed=True, fill=fill, width=width)
    c.spline(at([(0.95, 0.0), (0.55, 0.3), (0.0, 0.4), (-0.5, 0.2), (-0.78, 0.0), (-0.5, -0.2), (0.0, -0.36),
                 (0.55, -0.27)]), closed=True, fill=fill, width=width)
    if stripe:
        c.path(at([(0.85, 0.02), (0.0, 0.06), (-0.8, 0.0)]), width=width * 2.2)
    c.path(at([(0.42, 0.24), (0.34, 0.0), (0.42, -0.2)]), width=width * 0.8)
    c.point(at([(0.64, 0.1)])[0], r=1.0)


def hatch(c, x0, y0, x1, y1, gap=0.16):
    """A box with slanted lines from the lower left to the upper right."""
    box(c, x0, y0, x1, y1, fill="white")
    k = y0 - (x1 - x0)
    while k < y1:
        a, b = max(k, y0), min(k + (x1 - x0), y1)
        if b > a:
            c.segment((x0 + a - k, a), (x0 + b - k, b), width=0.6)
        k += gap
    box(c, x0, y0, x1, y1, width=0.9)


# ---- the numbers of the chapter

def workers(m):
    """The mean relatedness of two workers whose mother has m mates with equal shares (prop:e1-11-mates)."""
    return 1 / 4 + 1 / (2 * m)


def carriers(x, drag):
    """The share of mice with one t copy after one generation; a carrier father gives t to `drag` of his young."""
    sperm, egg = drag * x, 0.5 * x
    both = sperm * egg
    return (sperm + egg - 2 * both) / (1 - both)


def path(x, n, drag):
    out = [x]
    for _ in range(n):
        out.append(carriers(out[-1], drag))
    return out
