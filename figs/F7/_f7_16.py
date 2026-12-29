"""Helpers of the figures of F7, Chapter 16, "Reading a methods section". One unit of a drawing is one inch.

Protein X is dark blue (series1), Pgk1 is grey, and a fault is orange (series2). A band has the strength s from 0 to 1."""

import math

import numpy as np
from bhb.figlib import BACK, Canvas, tint  # noqa: F401

CODE = "F7"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.62)
BLUE = tint("series1", 0.8)
WARN = tint("series2", 0.72)
DARK = "#2B3442"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law"."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def band(c, x, y, s, wide=0.34, color="series1", high=0.1):
    """A band of the strength s (0 to 1): a dark core in a paler rim. Below 0.015 nothing is seen."""
    if s < 0.015:
        return
    s = min(s, 1.0)
    h = high * (0.35 + 0.65 * s)
    k = 0.8 * (1 - s) ** 1.3
    c.rounded_rect(x - wide / 2, y - h / 2, x + wide / 2, y + h / 2, 0.45 * h, fill=tint(color, 0.45 + 0.5 * k), color=None)
    c.rounded_rect(x - 0.43 * wide, y - 0.32 * h, x + 0.43 * wide, y + 0.32 * h, 0.3 * h, fill=tint(color, k) if k > 0.001 else color, color=None)


def tube(c, x, y, fill=None, h=0.42, w=0.17, level=0.5, color="ink"):
    """A small tube with a pointed end; (x, y) is its middle."""
    top, low = y + h / 2, y - h / 2
    cone = low + 0.42 * h

    def half(v):
        return w / 2 if v >= cone else w / 2 * (0.25 + 0.75 * (v - low) / (cone - low))

    if fill:
        v = low + level * h
        pts = [(x - half(v), v)] + ([(x - w / 2, cone)] if v > cone else []) + [(x - half(low), low), (x + half(low), low)]
        pts += ([(x + w / 2, cone)] if v > cone else []) + [(x + half(v), v)]
        c.polygon(pts, fill=fill, color=None, width=0)
    c.polyline([(x - w / 2, top), (x - w / 2, cone), (x - half(low), low), (x + half(low), low), (x + w / 2, cone), (x + w / 2, top)], color=color, width=0.9)
    c.segment((x - w / 2 - 0.03, top), (x + w / 2 + 0.03, top), color=color, width=1.3)


def flask(c, x, y, fill, h=0.44):
    """A flask with a culture; (x, y) is its middle."""
    low, top = y - h / 2, y + h / 2
    c.polygon([(x - 0.2, low), (x + 0.2, low), (x + 0.11, low + 0.52 * h), (x - 0.11, low + 0.52 * h)], fill=fill, color=None, width=0)
    c.polyline([(x - 0.055, top), (x - 0.055, low + 0.72 * h), (x - 0.21, low), (x + 0.21, low), (x + 0.055, low + 0.72 * h), (x + 0.055, top)], color="ink", width=0.9)
    c.segment((x - 0.085, top), (x + 0.085, top), color="ink", width=1.3)


def blob(c, x, y, r, fill, color="ink", seed=0, bump=0.12, width=0.8):
    """A folded protein as a lumpy round shape."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = r * (1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2])))
    c.spline(np.stack([x + rr * np.cos(t), y + rr * np.sin(t)], axis=1), closed=True, fill=fill, color=color, width=width)


def antibody(c, x, y, s=0.4, turn=0.0, color="ink", light=False):
    """A Y that holds on with its two arms below; (x, y) is the point between the tips of the arms, s its height."""
    a = math.radians(turn)

    def p(u, v):
        return x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))

    for q in ((-0.36, 0.0), (0.36, 0.0)):
        c.segment(p(*q), p(0, 0.5), color=color, width=2.6)
    c.segment(p(0, 0.48), p(0, 1.0), color=color, width=2.6)
    if light:
        q = p(0, 1.12)
        for k in range(8):
            b = math.radians(45 * k + 22.5)
            c.segment((q[0] + 0.05 * math.cos(b), q[1] + 0.05 * math.sin(b)), (q[0] + 0.11 * math.cos(b), q[1] + 0.11 * math.sin(b)), color="series2", width=1.0)
        c.circle(q, 0.04, fill="series2", color=None)


def cross(c, x, y, r=0.07, color="series2", width=1.8):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width)


def check(c, x, y, r=0.08, color="ink", width=1.8):
    c.polyline([(x - r, y), (x - 0.25 * r, y - 0.7 * r), (x + r, y + 0.8 * r)], color=color, width=width)


def envelope(c, x, y, w=0.5, h=0.32):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.02, fill="white", color="ink", width=0.9)
    c.polyline([(x - w / 2, y + h / 2), (x, y - 0.02), (x + w / 2, y + h / 2)], color="ink", width=0.9)


# the running case of the volume (made up): bands of X (Hsp104) and Pgk1 in six cultures
X = (100, 84, 114, 297, 289, 319)
PGK = (100, 105, 95, 110, 85, 110)
RATIO = (1.00, 0.80, 1.20, 2.70, 3.40, 2.90)


def sheet(c, x0, y0, x1, y1, fill="#F7F7F4"):
    """A pale sheet of a blot."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="muted", width=0.8)


def dish(c, x, y, r, n, seed=0, fill="#E9DCC0", big=0.0):
    """A round well of soft agar seen from above, with n colonies as small dots. big = extra size of a few."""
    c.circle((x, y), r, fill=fill, color="muted", width=0.9)
    rng = np.random.default_rng(seed)
    for k in range(n):
        a = rng.uniform(0, 6.283)
        d = r * 0.86 * math.sqrt(rng.uniform(0, 1))
        rr = 0.016 + big * (0.05 if rng.uniform() < 0.25 else 0.0)
        c.circle((x + d * math.cos(a), y + d * math.sin(a)), rr + rng.uniform(0, 0.012), fill="#6E5A33", color=None)


def pencil(c, p0, p1, color="series2", width=1.4):
    """A pencil stroke, as a mark a reader makes on a legend."""
    c.segment(p0, p1, color=color, width=width)


def ring(c, x, y, rx=0.2, ry=0.1, color="series2", width=1.3):
    """A pencil ring drawn round a word."""
    t = np.linspace(0, 2 * math.pi, 44)
    c.polyline(np.stack([x + rx * np.cos(t), y + ry * np.sin(t)], axis=1), color=color, width=width)
