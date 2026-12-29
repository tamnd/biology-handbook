"""Helpers shared by the figures of F9, Chapter 12, "Medicine from many places". One unit of a drawing is one inch on the page."""

import csv
import math
import os

from bhb.figlib import tint

GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)

HERE = os.path.dirname(os.path.abspath(__file__))
MALARIA = os.path.join(HERE, "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "vietnam-malaria", "extract", "vietnam-malaria.csv")


def rows(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def lines(c, x, y, words, pos="center", color="ink", step=0.165):
    """Several lines of text, the first one at height y."""
    for k, t in enumerate(words):
        say(c, x, y - k * step, t, pos=pos, color=color)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def number(c, x, y, n):
    c.circle((x, y), 0.095, fill="white", color="ink", width=0.9)
    say(c, x, y, str(n))


def book(c, x, y, s, words=True):
    """An open book, seen from above; (x, y) is the middle of its lower edge."""
    for d in (-1, 1):
        c.polygon([(x, y), (x + d * 0.52 * s, y + 0.07 * s), (x + d * 0.52 * s, y + 0.67 * s), (x, y + 0.60 * s)], fill="white", color="ink", width=1.1)
        if words:
            for k in range(5):
                v = y + (0.12 + 0.10 * k) * s
                long = 0.42 if k % 2 else 0.34
                c.segment((x + d * 0.09 * s, v + 0.012 * s), (x + d * long * s, v + 0.056 * s), color="muted", width=0.9)


def flask(c, x, y, s, level=0.45, fill=SHADE):
    """A conical flask; (x, y) is the middle of its bottom."""
    half, neck = 0.36 * s, 0.085 * s
    top, mouth = 0.62 * s, 0.86 * s
    at = half - (half - neck) * level
    c.polygon([(x - half, y), (x + half, y), (x + at, y + top * level), (x - at, y + top * level)], fill=fill, color=None)
    c.path([(x - neck, y + mouth), (x - neck, y + top), (x - half, y), (x + half, y), (x + neck, y + top), (x + neck, y + mouth)], color="ink", width=1.3)
    c.segment((x - neck - 0.03 * s, y + mouth), (x + neck + 0.03 * s, y + mouth), color="ink", width=1.6)


def mouse(c, x, y, s, fill="white"):
    """A mouse from the side, looking to the right; (x, y) is the middle of its feet."""
    c.spline([(x - 0.34 * s, y + 0.08 * s), (x - 0.52 * s, y + 0.10 * s), (x - 0.66 * s, y + 0.02 * s), (x - 0.80 * s, y + 0.07 * s)], color="ink", width=1.0, cap="round")
    body = [(x - 0.34 * s, y), (x - 0.38 * s, y + 0.18 * s), (x - 0.20 * s, y + 0.34 * s), (x + 0.06 * s, y + 0.32 * s), (x + 0.26 * s, y + 0.24 * s), (x + 0.46 * s, y + 0.07 * s),
            (x + 0.32 * s, y), (x, y - 0.01 * s)]
    c.spline(body, closed=True, fill=fill, color="ink", width=1.0)
    c.circle((x + 0.18 * s, y + 0.30 * s), 0.075 * s, fill=fill, color="ink", width=1.0)
    c.circle((x + 0.32 * s, y + 0.15 * s), 0.016 * s, fill="ink", color=None)


def crystals(c, x, y, s):
    """Three crystals side by side; (x, y) is the middle of the group."""
    for dx, dy, turn, r in ((-0.20, -0.04, 0.35, 0.17), (0.05, 0.06, -0.15, 0.22), (0.27, -0.06, 0.60, 0.15)):
        pts = []
        for u, v in ((0, 1), (0.42, 0.45), (0.42, -0.55), (0, -1), (-0.42, -0.55), (-0.42, 0.45)):
            a, b = u * r * s, v * r * s
            pts.append((x + dx * s + a * math.cos(turn) - b * math.sin(turn), y + dy * s + a * math.sin(turn) + b * math.cos(turn)))
        c.polygon(pts, fill="white", color="ink", width=1.0)
        mid = ((pts[1][0] + pts[5][0]) / 2, (pts[1][1] + pts[5][1]) / 2)
        c.path([pts[5], mid, pts[1]], color="muted", width=0.7)
        c.segment(mid, ((pts[2][0] + pts[4][0]) / 2, (pts[2][1] + pts[4][1]) / 2), color="muted", width=0.7)


def verdict(c, x, y, kind, r=0.095):
    """full: yes; half: in part; empty: no; open: our sources do not say."""
    if kind == "open":
        c.text((x, y), r"\strut\textbf{?}", pos="center", color="ink")
        return
    c.circle((x, y), r, fill="accent" if kind == "full" else "white", color="ink", width=1.0)
    if kind == "half":
        arc = [(x - r * math.sin(a), y + r * math.cos(a)) for a in [k * math.pi / 16 for k in range(17)]]
        c.polygon(arc, fill="accent", color=None)
        c.circle((x, y), r, color="ink", width=1.0)
        c.segment((x, y - r), (x, y + r), color="ink", width=0.9)
