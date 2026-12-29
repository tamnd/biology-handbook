"""Helpers of the figures of M2, Chapter 15, "One body, many organs". One unit of a drawing is one inch on the page.

The map comes from `_m2_map.py`. An organ is a plain outline in one pale colour, never a portrait of a body."""

import csv
import math
from pathlib import Path

import numpy as np
from _m2_map import inch  # noqa: F401
from bhb.figlib import BACK

ROOT = Path(__file__).resolve().parents[2]
FLESH, EDGE, GREY = "#EFD9CF", "#8A5A4A", "#B3B9C2"
LIVER = [(-0.42, 0.02), (-0.40, 0.17), (-0.26, 0.25), (-0.02, 0.21), (0.22, 0.19), (0.45, 0.14), (0.38, 0.05), (0.16, -0.02),
         (-0.02, -0.12), (-0.16, -0.24), (-0.32, -0.22)]
BRAIN = [(-0.30, 0.0), (-0.27, 0.15), (-0.14, 0.24), (0.04, 0.26), (0.20, 0.20), (0.30, 0.07), (0.29, -0.06), (0.18, -0.12),
         (0.10, -0.22), (0.04, -0.24), (0.02, -0.12), (-0.12, -0.12), (-0.24, -0.10)]


def table(name):
    """The rows of one file of the data set `fuels-of-the-body`."""
    with open(ROOT / "data/M2/fuels-of-the-body/extract" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the first|the second". The key in the Vietnamese map has two
    backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def _place(p, pts, s):
    return np.asarray(p, float) + s * np.array(pts, float)


def liver(c, p, s=1.0, fill=FLESH, color=EDGE):
    """The liver from the front, about 0.87 wide."""
    c.spline(_place(p, LIVER, s), closed=True, fill=fill, color=color, width=1.1)
    c.spline(_place(p, [(0.03, 0.20), (0.05, 0.10), (0.03, -0.06)], s), color=color, width=0.7)


def brain(c, p, s=1.0, fill=FLESH, color=EDGE):
    """The brain from the side, about 0.6 wide."""
    c.spline(_place(p, BRAIN, s), closed=True, fill=fill, color=color, width=1.1)
    for fold in ([(-0.20, 0.10), (-0.10, 0.06), (-0.04, 0.14), (0.02, 0.22)], [(0.02, 0.04), (0.10, 0.12), (0.20, 0.10)],
                 [(-0.18, -0.03), (-0.06, -0.02), (0.04, -0.05), (0.14, -0.01)]):
        c.spline(_place(p, fold, s), color=color, width=0.7)


def muscle(c, p, s=1.0, fill=FLESH, color=EDGE):
    """A muscle between two tendons, about 0.8 long."""
    c.spline(_place(p, [(-0.32, 0.0), (-0.16, 0.12), (0.0, 0.15), (0.16, 0.12), (0.32, 0.0), (0.16, -0.10), (0.0, -0.13), (-0.16, -0.10)], s),
             closed=True, fill=fill, color=color, width=1.1)
    for k in (-0.045, 0.0, 0.05):
        c.spline(_place(p, [(-0.24, 0.2 * k), (0.0, k * 1.4), (0.24, 0.2 * k)], s), color=color, width=0.6)
    for m in (-1, 1):
        c.segment(*_place(p, [(m * 0.31, 0), (m * 0.42, 0)], s), color=color, width=1.8)


def fat_cells(c, p, s=1.0, fill="#FBF0CF", color="#A98222"):
    """A few round fat cells side by side."""
    for x, y, r in ((-0.19, 0.06, 0.13), (0.06, 0.11, 0.14), (0.27, -0.03, 0.11), (-0.05, -0.12, 0.11), (0.14, -0.15, 0.09)):
        c.circle(_place(p, (x, y), s), r * s, n=40, fill=fill, color=color, width=1.0)


def red_cells(c, p, s=1.0, fill="#EBC1BC", color="#A2463D"):
    for x, y in ((-0.16, 0.05), (0.06, 0.09), (0.18, -0.07)):
        q = _place(p, (x, y), s)
        c.circle(q, 0.10 * s, n=36, fill=fill, color=color, width=1.0)
        c.circle(q, 0.045 * s, n=24, fill="#F6E3E0", color=None)


def clock(c, p, hour, r=0.2):
    x, y = p
    c.circle(p, r, n=60, fill="white", color="ink", width=1.3)
    for k in range(12):
        a = math.radians(30 * k)
        d = np.array([math.sin(a), math.cos(a)])
        c.segment(np.array(p) + 0.82 * r * d, np.array(p) + 0.93 * r * d, width=0.7)
    a = math.radians(30 * hour)
    c.segment(p, (x + 0.5 * r * math.sin(a), y + 0.5 * r * math.cos(a)), width=1.8)
    c.segment(p, (x, y + 0.75 * r), width=1.1)


def moon(c, p, r=0.14, color="ink", fill="#FBF0CF"):
    """A crescent, open to the right."""
    x, y = p
    a = np.radians(np.linspace(50, 310, 40))
    end, d = math.radians(50), 0.5 * r
    k = math.hypot(r * math.cos(end) - d, r * math.sin(end))
    b0 = math.atan2(r * math.sin(end), r * math.cos(end) - d)
    b = np.linspace(2 * math.pi - b0, b0, 40)
    pts = np.vstack([np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), np.stack([x + d + k * np.cos(b), y + k * np.sin(b)], axis=1)])
    c.polygon(pts, fill=fill, color=color, width=0.9)


def disc(c, p, n="", full=False, r=0.095, color="ink", hot="accent"):
    """A carbon atom with its number."""
    c.circle(p, r, n=32, fill=hot if full else "white", color=hot if full else color, width=0.9, layer=5)
    if n != "":
        c.label(p, f"{n}", pos="center", color="white" if full else color)


def phosphate(c, p, r=0.085, color="ink"):
    c.circle(p, r, n=32, fill="white", color=color, width=1.0, layer=6)
    c.label(p, r"\mathrm{P}", pos="center", color=color)


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    kw.setdefault("arrow", "->")
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, **kw)


def bar(c, x, y0, y1, cap=0.03, **kw):
    """A bar for the spread of a value, from y0 to y1."""
    kw.setdefault("width", 0.9)
    c.segment((x, y0), (x, y1), **kw)
    for y in (y0, y1):
        c.segment((x - cap, y), (x + cap, y), **kw)


def frame(c, x0, y0, wide, high, xs, ys, xmax, ymax, xmin=0.0, ylab=True, tick=0.04):
    """The axes of a diagram with its lower left corner at (x0, y0). xs and ys are the ticks: a number or (number, words).
    Gives back the function that turns a pair of values into a point."""
    def at(x, y):
        return x0 + wide * (x - xmin) / (xmax - xmin), y0 + high * y / ymax

    c.segment((x0, y0), (x0 + wide, y0), width=1.0)
    c.segment((x0, y0), (x0, y0 + high), width=1.0)
    for t in xs:
        v, w = t if isinstance(t, tuple) else (t, f"{t}")
        q = at(v, 0)
        c.segment(q, (q[0], q[1] - tick), width=1.0)
        c.label((q[0], q[1] - 0.13), w, pos="center")
    for t in ys if ylab else ():
        v, w = t if isinstance(t, tuple) else (t, f"{t}")
        q = at(x0 * 0 + xmin, v)
        c.segment(q, (q[0] - tick, q[1]), width=1.0)
        c.label((q[0] - 0.02, q[1]), w, pos="left")
    return at
