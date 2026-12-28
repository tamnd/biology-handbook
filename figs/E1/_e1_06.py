"""Helpers shared by the figures of E1, Chapter 6, "How selection moves a trait". Each figure is drawn in centimetres
on the page: `sheet` fixes the view, so that a length in the program is a length in print."""

import csv
import math
from pathlib import Path

from bhb.figlib import physics as ph
from bhb.figlib import tint

CODE = "E1"
OUT = Path(__file__).resolve().parents[2] / "sims" / "E1" / "breeder" / "out"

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


def step(p, w11, w12, w22):
    """The share of A after one generation of selection (prop:e1-06-allele-change)."""
    q = 1 - p
    mean = p * p * w11 + 2 * p * q * w12 + q * q * w22
    return p + p * q * (p * (w11 - w12) + q * (w12 - w22)) / mean


def path(p, n, w11, w12, w22):
    """The share of A in the generations 0 to n."""
    out = [p]
    for _ in range(n):
        out.append(step(out[-1], w11, w12, w22))
    return out


def table(name):
    """The rows of an output file of sims/E1/breeder, with numbers for values."""
    lines = [r for r in (OUT / name).read_text().splitlines() if r and not r.startswith("#")]
    return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(lines)]


def bell(x, m=0.0, s=1.0):
    return math.exp(-0.5 * ((x - m) / s) ** 2)


def hill(c, x0, x1, y0, height, m=0.5, s=0.16, color="ink", width=1.1, dash="solid", fill=None, n=60):
    """A bell-shaped hill between x0 and x1 on the line y0; m and s are parts of the width."""
    pts = [(x0 + (x1 - x0) * i / n, y0 + height * bell(i / n, m, s)) for i in range(n + 1)]
    if fill:
        c.path([(x0, y0), *pts, (x1, y0)], color=None, fill=fill, closed=True)
    c.path(pts, color=color, width=width, dash=dash)
