"""Helpers shared by the figures of E1, Chapter 12, "How one species becomes two". Each figure is drawn in centimetres
on the page: `sheet` fixes the view, so that a length in the program is a length in print."""

import math

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "E1"
GREY = tint("ink", 0.62)
PALE = tint("ink", 0.86)
WARM = tint("accent", 0.6)
FAINT = tint("accent", 0.86)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the view to a sheet of `width` by `height` centimetres."""
    c.view(0, width, 0, height)


def words(c, x, y, text, pos="center", color="ink", halo=False):
    """Words at the size of the labels of a drawing."""
    c.text((x, y), r"\strut " + text, pos=pos, size="small", color=color, halo=halo)


def box(c, x0, y0, x1, y1, fill=None, edge="ink", width=0.8, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, dash=dash)


def oval(x, y, rx, ry, turn=0.0, n=24):
    """The points of an ellipse, turned by `turn` degrees."""
    a = math.radians(turn)
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        u, v = rx * math.cos(t), ry * math.sin(t)
        out.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    return out


def ellipse(c, x, y, rx, ry, turn=0.0, fill=None, edge="ink", width=0.8, dash="solid"):
    c.spline(oval(x, y, rx, ry, turn), closed=True, fill=fill, color=edge, width=width, dash=dash)


def frame(c, xr, yr, at, xticks, yticks, xname="", yname="", xticklabels=None, yticklabels=None):
    """A graph in the box `at` = (x0, y0, x1, y1) of the sheet, with the name of the upright axis above it and the
    name of the level axis under the middle of it. Light level lines help to read a value."""
    f = ph.Frame(c, xr, yr, box=at)
    for v in yticks:
        c.segment(f(xr[0], v), f(xr[1], v), color="light", width=0.5, layer=0)
    f.axes(x="", y="", xticks=xticks, yticks=yticks, grid=False, over=(0.25, 0.25), xticklabels=xticklabels,
           yticklabels=yticklabels)
    if xname:
        words(c, (at[0] + at[2]) / 2, at[1] - 0.78, xname)
    if yname:
        words(c, at[0] - 0.55, at[3] + 0.55, yname, pos="right")
    return f


def rod(c, x, y, h=0.6, fill="accent", width=0.6, r=0.055, dash="solid"):
    """A chromosome as a rod with round ends."""
    pts = [(x + r * math.cos(t), y + h / 2 - r + r * math.sin(t)) for t in (math.pi * k / 8 for k in range(9))]
    pts += [(x - r * math.cos(t), y - h / 2 + r - r * math.sin(t)) for t in (math.pi * k / 8 for k in range(9))]
    c.polygon(pts, fill=fill, color="ink", width=width, dash=dash)


def wedge(c, x, y, s=0.2, fill="accent"):
    """The sign of the new allele a: a wedge."""
    c.polygon([(x - s, y - s), (x + s, y - s), (x, y + s)], fill=fill, color="ink", width=0.8)


def disc(c, x, y, s=0.2, fill=GREY):
    """The sign of the new allele b: a disc."""
    c.circle((x, y), s, fill=fill, color="ink", width=0.8)


def cross_flow(x, width):
    """The share of the hill form at x kilometres from the middle of a belt of the given width."""
    return (1 + math.tanh(2 * x / width)) / 2


def shrimp(c, x, y, s=1.0, side=1, fill=WARM):
    """A snapping shrimp from the side, about 2.6 s long, with one large claw in front (to the right for side=1)."""
    def at(pts):
        return [(x + side * s * a, y + s * b) for a, b in pts]
    c.spline(at([(0.5, 0.2), (0.2, 0.34), (-0.3, 0.3), (-0.75, 0.05), (-0.95, -0.25), (-0.75, -0.22), (-0.35, -0.02),
                 (0.1, -0.1), (0.5, -0.05)]), closed=True, fill=fill, color="ink", width=0.7)
    for k, (a, b) in enumerate(((-0.1, 0.33), (-0.38, 0.27), (-0.62, 0.14))):
        c.path(at([(a, b), (a + 0.08, b - 0.36)]), color="ink", width=0.5)
    c.polygon(at([(-0.9, -0.2), (-1.3, -0.2), (-1.2, -0.48), (-0.86, -0.3)]), fill=fill, color="ink", width=0.6)
    for a in (0.35, 0.15, -0.05):
        c.path(at([(a, -0.08), (a + 0.1, -0.3), (a - 0.02, -0.5)]), color="ink", width=0.6)
    c.path(at([(0.45, 0.02), (0.62, -0.12), (0.75, 0.0)]), color="ink", width=1.0)
    c.spline(at([(0.72, -0.1), (0.98, -0.16), (1.3, -0.02), (1.42, 0.12), (1.15, 0.12), (1.38, 0.24), (1.2, 0.32),
                 (0.9, 0.22), (0.72, 0.08)]), closed=True, fill=fill, color="ink", width=0.8)
    c.path(at([(0.5, 0.18), (0.8, 0.5), (1.3, 0.62)]), color="ink", width=0.5)
    c.circle(at([(0.47, 0.12)])[0], 0.045 * s, fill="ink", color=None)


def fly(c, x, y, s=0.16, fill="ink"):
    """A small fly from above."""
    ellipse(c, x - 0.5 * s, y - 0.35 * s, 0.3 * s, 0.75 * s, -28, fill="white", width=0.5)
    ellipse(c, x + 0.5 * s, y - 0.35 * s, 0.3 * s, 0.75 * s, 28, fill="white", width=0.5)
    ellipse(c, x, y - 0.1 * s, 0.32 * s, 0.75 * s, 0, fill=fill, width=0.5)
    c.circle((x, y + 0.75 * s), 0.27 * s, fill=fill, width=0.5)
