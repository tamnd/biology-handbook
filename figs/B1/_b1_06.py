"""Helpers shared by the figures of B1, Chapter 6, "How microbes grow". One unit of a drawing is one inch on the page."""

import os
import csv
import math
import statistics
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
MID = tint("accent", 0.45)
DATA = Path(__file__).resolve().parents[2] / "data" / "B1"
BLANK = 0.084


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def rod(c, x, y, length, wide, angle=0.0, fill=PALE, color="ink", width=0.8, tail=0.0):
    """A rod-shaped cell with round ends and its middle at (x, y). tail is the length of a wavy flagellum at its rear end."""
    r = wide / 2
    s = length / 2 - r
    a = np.linspace(-math.pi / 2, math.pi / 2, 14)
    right = np.stack([s + r * np.cos(a), r * np.sin(a)], axis=1)
    p = np.vstack([right, -right])
    t = math.radians(angle)
    m = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
    if tail:
        u = np.linspace(0, 1, 40)
        q = np.stack([-length / 2 - tail * u, 0.42 * wide * np.sin(u * 4 * math.pi) * np.minimum(1, 4 * u)], axis=1)
        c.path(q @ m + np.array([x, y]), color=color, width=0.8)
    c.polygon(p @ m + np.array([x, y]), fill=fill, color=color, width=width)


def tube(c, x, y0, y1, r, fill="white", width=1.1):
    """A glass tube with a round bottom, open at the top, with its fluid up to y1 - 0.18."""
    a = np.linspace(math.pi, 2 * math.pi, 24)
    b = np.stack([x + r * np.cos(a), y0 + r + r * np.sin(a)], axis=1)
    top = y1 - 0.18
    c.polygon(np.vstack([[(x - r, top)], b, [(x + r, top)]]), fill=fill, color=None)
    c.path(np.vstack([[(x - r - 0.04, y1)], [(x - r, y1 - 0.04)], b, [(x + r, y1 - 0.04)], [(x + r + 0.04, y1)]]), color="ink", width=width)
    c.segment((x - r, top), (x + r, top), color="ink", width=0.7)


def runs(settings):
    """The medians of the eight wells with the blank taken off: a dictionary from the setting to (hours, density)."""
    out = {s: ([], []) for s in settings}
    with open(DATA / "ecoli-warmth" / "extract" / "readings.csv", encoding="utf8") as f:
        for r in csv.DictReader(f):
            if int(r["setting"]) in out:
                h, d = out[int(r["setting"])]
                h.append(float(r["minute"]) / 60)
                d.append(statistics.median(float(r[f"well{i}"]) for i in range(1, 9)) - BLANK)
    return {s: (np.array(h), np.array(d)) for s, (h, d) in out.items()}


def rates():
    """Growth rates by species: a dictionary from the name to (degrees Celsius, rate for each hour), in the order of the warmth."""
    out = {}
    with open(DATA / "growth-temperature" / "extract" / "rates.csv", encoding="utf8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["name"], []).append((float(r["celsius"]), float(r["rate_per_hour"])))
    return {k: tuple(np.array(sorted(v)).T) for k, v in out.items()}
