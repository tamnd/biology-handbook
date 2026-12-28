"""Helpers shared by the figures of E1, Chapter 9, "Sexual selection".

The canvases are drawn in centimetres on the page. A widowbird is written in centimetres of the bird, so that its tail
has a true length, and is put on the page with a scale."""

import math

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "E1"

GREY = tint("ink", 0.72)
PALE = tint("ink", 0.88)
WARM = tint("accent", 0.72)
FAINT = tint("accent", 0.88)
DARK = tint("ink", 0.15)
BROWN = tint("membrane", 0.45)
GRASS = tint("membrane", 0.55)


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under the block."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    c.view(0, width, 0, height)


def words(c, x, y, text, pos="center", color="ink"):
    c.text((x, y), r"\strut " + text, pos=pos, size="small", color=color)


def box(c, x0, y0, x1, y1, fill=None, edge="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width)


def oval(x, y, a, b, turn=0.0, n=40):
    """The points of an ellipse round (x, y), turned by an angle in degrees."""
    t = math.radians(turn)
    out = []
    for i in range(n):
        u = 2 * math.pi * i / n
        p, q = a * math.cos(u), b * math.sin(u)
        out.append((x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)))
    return out


def frame(c, xr, yr, at, xticks, yticks, xname="", yname="", xticklabels=None, yticklabels=None):
    """Axes with light lines across at the height of each upright tick."""
    f = ph.Frame(c, xr, yr, box=at)
    for v in yticks:
        c.segment(f(xr[0], v), f(xr[1], v), color="light", width=0.5, layer=0)
    f.axes(x="", y="", xticks=xticks, yticks=yticks, grid=False, over=(0.25, 0.25), xticklabels=xticklabels,
           yticklabels=yticklabels)
    if xname:
        words(c, (at[0] + at[2]) / 2, at[1] - 0.85, xname)
    if yname:
        words(c, at[0] - 0.55, at[3] + 0.6, yname, pos="right")
    return f


def bar_axis(c, at, top, step, name):
    """A scale from 0 to top on the left of a bar chart, with light lines across. Gives the height of a value."""
    x0, y0, x1, y1 = at
    k = (y1 - y0) / top
    for i in range(int(round(top / step)) + 1):
        v = i * step
        c.segment((x0, y0 + k * v), (x1, y0 + k * v), color="light", width=0.5, layer=0)
        c.text((x0, y0 + k * v), f"{v:g}", pos="left", size="small", tick=True)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.7)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.7)
    words(c, x0 - 0.5, y1 + 0.45, name, pos="right")
    return lambda v: y0 + k * v


# ------------------------------------------------------------------------------------------------ the widowbird
def tail_line(length, start=0.0, end=0.0, n=40):
    """The middle line of a tail of this length, in centimetres of the bird, from (0, 0) to the left. Its slope turns from
    `start` to `end` degrees below the horizontal."""
    pts, x, y = [(0.0, 0.0)], 0.0, 0.0
    for i in range(n):
        a = math.radians(start + (end - start) * (i + 0.5) / n)
        x -= length / n * math.cos(a)
        y -= length / n * math.sin(a)
        pts.append((x, y))
    return pts


def beside(line, off):
    """The points at the distance off(u) to one side of a line, where u runs from 0 to 1."""
    out, m = [], len(line) - 1
    for i, p in enumerate(line):
        a, b = line[max(i - 1, 0)], line[min(i + 1, m)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
        o = off(i / m)
        out.append((p[0] - (b[1] - a[1]) / d * o, p[1] + (b[0] - a[0]) / d * o))
    return out


WINGS = [(9.5, 1.6), (10.5, 5.5), (9.5, 10.5), (6.5, 15.5), (3.0, 18.0), (2.5, 14.5), (0.8, 13.6), (1.6, 11.0),
         (-0.4, 9.5), (1.2, 7.4), (0.2, 5.6), (2.6, 4.2), (4.0, 1.4)]
SHOULDER = [(9.6, 2.2), (10.4, 5.4), (9.7, 8.6), (7.6, 7.6), (6.6, 4.8), (7.2, 2.0)]


def widowbird(c, x, y, k, length, start=0.0, end=0.0, glue=None, wide=2.6):
    """A black male that flies to the right with the root of its tail at (x, y). k is the scale in centimetres of paper for
    one of the bird. glue is the place of the mark across the tail. Gives the middle line of the tail on the page."""

    def at(pts):
        return [(x + k * p, y + k * q) for p, q in pts]

    line = tail_line(length, start, end)
    half = lambda u: wide * (0.42 + 0.58 * min(1.0, 3.2 * u)) * (1.0 if u < 0.72 else max(0.0, 1 - ((u - 0.72) / 0.28) ** 2) ** 0.5)
    up, down = beside(line, half), beside(line, lambda u: -half(u))
    c.polygon(at(up + down[::-1]), fill=DARK, color="ink", width=0.5)
    for f in (-0.5, 0.0, 0.5):
        c.path(at(beside(line, lambda u, f=f: f * half(u))[1:-1]), color=tint("ink", 0.55), width=0.4)
    if glue is not None:
        i = round(glue / length * 40)
        a, b = beside(line, lambda u: wide * 1.7)[i], beside(line, lambda u: -wide * 1.7)[i]
        c.segment(*at([a, b]), color="accent", width=1.6)
    c.polygon(at([(6.0 + 0.9 * p, 1.2 + 0.9 * q) for p, q in WINGS]), fill=tint("ink", 0.35), color="ink", width=0.5)
    c.spline(at([(-0.6, 0.7), (4.0, 2.7), (10.0, 3.4), (13.4, 3.6), (13.6, 1.0), (10.0, -2.2), (5.0, -2.5), (0.5, -1.0)]),
             closed=True, fill=DARK, color="ink", width=0.5)
    c.polygon(at(WINGS), fill=DARK, color="ink", width=0.5)
    c.spline(at(SHOULDER), closed=True, fill=WARM, color="ink", width=0.4)
    c.circle((x + 14.2 * k, y + 2.9 * k), 2.35 * k, color="ink", fill=DARK, width=0.5)
    c.polygon(at([(16.0, 3.9), (18.7, 2.4), (16.0, 1.6)]), fill="white", color="ink", width=0.5)
    c.circle((x + 14.9 * k, y + 3.5 * k), 0.42 * k, color=None, fill="white")
    return at(line)


def measure(c, a, b, tick=0.14):
    """A line with a short stroke at each end, for a length."""
    d = math.hypot(b[0] - a[0], b[1] - a[1])
    nx, ny = -(b[1] - a[1]) / d * tick, (b[0] - a[0]) / d * tick
    c.segment(a, b, color="ink", width=0.7)
    for p in (a, b):
        c.segment((p[0] - nx, p[1] - ny), (p[0] + nx, p[1] + ny), color="ink", width=0.7)


# ------------------------------------------------------------------------------------------------ small animals
def animal(c, x, y, male=True, tail=0.3, ring=False, bar=False, s=1.0):
    """A small bird that looks to the right, with its body round (x, y). A ring is drawn round the whole body, and a bar
    lies across it."""
    fill = tint("ink", 0.25) if male else "white"
    c.polygon([(x - 0.2 * s, y + 0.09 * s), (x - (0.25 + tail) * s, y + 0.07 * s), (x - (0.25 + tail) * s, y - 0.07 * s),
               (x - 0.2 * s, y - 0.05 * s)], fill=fill, color="ink", width=0.7)
    c.polygon(oval(x, y, 0.32 * s, 0.19 * s), fill=fill, color="ink", width=0.8)
    c.circle((x + 0.32 * s, y + 0.13 * s), 0.13 * s, color="ink", fill=fill, width=0.8)
    c.polygon([(x + 0.44 * s, y + 0.18 * s), (x + 0.58 * s, y + 0.12 * s), (x + 0.44 * s, y + 0.07 * s)], fill="white",
              color="ink", width=0.6)
    if bar:
        c.segment((x - 0.02 * s, y - 0.13 * s), (x - 0.02 * s, y + 0.13 * s), color="white" if male else "accent", width=2.4)
    if ring:
        c.polygon(oval(x + 0.07 * s, y + 0.03 * s, 0.62 * s, 0.38 * s), fill=None, color="accent", width=1.3)


def guppy(c, x, y, s, spots, fill="white"):
    """A male guppy that looks to the left, s long, with the number of spots given."""
    c.polygon([(x + 0.18 * s, y + 0.05 * s), (x + 0.5 * s, y + 0.17 * s), (x + 0.46 * s, y), (x + 0.5 * s, y - 0.17 * s),
               (x + 0.18 * s, y - 0.05 * s)], fill=PALE, color="ink", width=0.7)
    c.polygon([(x - 0.12 * s, y + 0.1 * s), (x + 0.1 * s, y + 0.23 * s), (x + 0.08 * s, y + 0.07 * s)], fill=PALE, color="ink",
              width=0.6)
    c.spline([(x - 0.5 * s, y + 0.02 * s), (x - 0.3 * s, y + 0.12 * s), (x - 0.05 * s, y + 0.13 * s), (x + 0.22 * s, y + 0.055 * s),
              (x + 0.22 * s, y - 0.055 * s), (x - 0.05 * s, y - 0.13 * s), (x - 0.3 * s, y - 0.11 * s)], closed=True, fill=fill,
             color="ink", width=0.8)
    c.circle((x - 0.38 * s, y + 0.03 * s), 0.022 * s, color=None, fill="ink")
    places = [(-0.22, 0.04), (-0.1, -0.05), (0.02, 0.05), (0.12, -0.01), (-0.24, -0.05), (0.33, 0.06), (0.36, -0.06), (-0.04, 0.08),
              (-0.15, 0.085), (0.06, -0.06), (-0.12, 0.02), (0.42, 0.01), (-0.01, -0.01)]
    for p, q in places[:spots]:
        c.circle((x + p * s, y + q * s), 0.021 * s, color=None, fill="accent")
