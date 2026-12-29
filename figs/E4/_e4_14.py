"""Shared helpers for the figures of E4, Chapter 14, The day of the asteroid. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. OLD tints the rock of the Cretaceous and NEW the rock after it. The orange
accent marks the one thing to look at: the iridium, the impact, the last find."""

import csv
import random
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LINE = 0.165                    # the distance of two lines of one label
OLD = tint("plastid", 0.78)
NEW = tint("rna", 0.80)
OLD2 = tint("plastid", 0.45)
NEW2 = tint("rna", 0.50)
CLAY = tint("ink", 0.25)
SEA = tint("water", 0.65)
GREY = tint("ink", 0.55)
LIME = tint("muted", 0.80)
GRANITE = tint("rna", 0.62)
MELT = tint("ink", 0.30)
BROKEN = tint("muted", 0.35)
IRIDIUM = Path(__file__).resolve().parents[2] / "data" / "E4" / "iridium-577b" / "extract" / "iridium-577b.csv"


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def line(c, *pts, color="ink", width=1.0, dash="solid"):
    c.path(list(pts), color=color, width=width, dash=dash)


def box(c, x0, y0, x1, y1, fill, color="ink", width=0.7):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def slices():
    """The 42 single slices of Section 4: (depth of the middle in cm, iridium in ppb, its error)."""
    with IRIDIUM.open() as h:
        rows = [r for r in csv.DictReader(h) if r["kind"] == "sample" and r["section"] == "4"]
    out = [((float(r["top_cm"]) + float(r["bottom_cm"])) / 2, float(r["ir_ppb"]), float(r["error_ppb"])) for r in rows]
    assert len(out) == 42
    return out


FINDS = (40, 24, 19, 15, 11, 9, 7, 4, 3, 1)


def made_up_finds(high=20.0, seed=14):
    """Ten made-up species that all live until the line at 0: the depths of their finds in metres below the line."""
    r = random.Random(seed)
    out = [[high - r.random() * high for _ in range(n)] for n in FINDS]
    assert [round(min(p), 1) for p in out] == [0.2, 2.5, 1.1, 0.3, 1.2, 0.8, 1.3, 6.2, 9.1, 12.4]
    return out


def shell(c, x, y, r, turn=0.0, n=6, fill="white", width=0.7):
    """A foraminifer: n round chambers on a spiral, each larger than the one before; r is the size of the whole."""
    for k in range(n):
        a = np.radians(turn + 62 * k)
        size = r * (0.17 + 0.065 * k)
        d = r * (0.12 + 0.092 * k)
        c.circle((x + d * np.cos(a), y + d * np.sin(a)), size, fill=fill, color="ink", width=width, n=28)
    c.circle((x, y), 0.13 * r, fill=fill, color="ink", width=width * 0.8, n=16)


def fern(c, x, y, s, color=None, turn=0.0, width=1.0):
    """A fern leaf that rises from (x, y), s high."""
    color = color or tint("plastid", 0.15)
    mid = curve([(0, 0), (0.02, 0.35), (0.1, 0.7), (0.24, 0.98)], n=10)
    c.path(put(mid, x, y, s, turn), color=color, width=width)
    for t in np.linspace(0.16, 0.95, 9):
        k = int(t * (len(mid) - 1))
        p, d = mid[k], mid[min(k + 1, len(mid) - 1)] - mid[k - 1]
        d = d / np.hypot(*d)
        long = 0.34 * np.sin(np.pi * (0.16 + 0.84 * t)) ** 0.8 + 0.04
        for side in (-1, 1):
            e = np.array([-d[1], d[0]]) * side * 0.93 + d * 0.38
            tip = p + e * long
            nrm = np.array([-e[1], e[0]]) * 0.028
            c.polygon(put(curve([p, p + 0.5 * long * e + nrm, tip, p + 0.5 * long * e - nrm], n=5, closed=True), x, y, s, turn), fill=color, color=color, width=0.2)


def cloud(c, x, y, s, fill=GREY, color="ink", width=0.8):
    parts = [oval(-0.28, 0.0, 0.2, 0.15), oval(-0.05, 0.1, 0.24, 0.2), oval(0.2, 0.03, 0.22, 0.17), oval(0.0, -0.05, 0.42, 0.12)]
    c.polygon(put(sh.union(parts, grain=0.01), x, y, s), fill=fill, color=color, width=width)


def dark_sun(c, x, y, s):
    """A sun behind a grey cloud."""
    for a in range(0, 360, 30):
        t = np.radians(a)
        line(c, (x + 0.27 * s * np.cos(t), y + 0.27 * s * np.sin(t)), (x + 0.36 * s * np.cos(t), y + 0.36 * s * np.sin(t)), color="muted", width=1.0)
    c.circle((x, y), 0.21 * s, fill=tint("accent", 0.6), color="ink", width=0.8, n=40)
    cloud(c, x + 0.03 * s, y - 0.13 * s, 0.9 * s)


def crater_rings(c, x, y, r, width=1.0):
    c.circle((x, y), r, fill=tint("accent", 0.75), color="accent", width=width, n=60)
    c.circle((x, y), 0.45 * r, fill="white", color="accent", width=width, n=60)


def steps(c, x, y, s, n=4):
    """A hill of flat lava flows, s wide, with its foot at y."""
    high = 0.13 * s
    for k in range(n):
        half = s * (0.5 - 0.095 * k)
        box(c, x - half, y + k * high, x + half, y + (k + 1) * high, fill=tint("ink", 0.62 - 0.12 * (k % 2)), width=0.6)


def column_dots(c, x, top, depths, last=True, r=1.6):
    for k, d in enumerate(sorted(depths)):
        c.point((x, top - d), r=r + (0.7 if last and k == 0 else 0), color="accent" if last and k == 0 else "muted")
