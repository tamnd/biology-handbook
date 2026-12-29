"""Helpers shared by the figures of A2, Chapter 3, "Skin and the four tissues". One unit of a drawing is one inch on the page.

The colours of skin are not invented. They are calculated from the light that the forearms of a hundred people sent back, data set
data/A2/nist-skin-reflectance (refs cooksey2017 and wyman2013)."""

import csv
import math
from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
BLOOD = "energy"
BLOODP = tint("energy", 0.45)
FIBRE = tint("signal", 0.45)
DERMIS = tint("signal", 0.90)
FAT = tint("wall", 0.72)
NERVE = "dna"
MUSCLE = tint("energy", 0.60)
WATER = "water"
WATERP = tint("water", 0.60)
MELANIN = "#3B2416"
HORN = "#D9C49A"
CELL = "#F3E3C6"
NUC = tint("dna", 0.45)

DATA = Path(__file__).resolve().parents[2] / "data" / "A2" / "nist-skin-reflectance" / "extract" / "hundred-arms.csv"


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


# ---------------------------------------------------------------------------------------------- the colours of a hundred arms
def _lobe(x, a, b, g, d):
    return a * np.exp(-0.5 * ((x - b) * np.where(x < b, g, d)) ** 2)


def _xyz(lam):
    """The three curves of the CIE observer of 1931, in the form of Wyman, Sloan and Shirley (2013), equation 4."""
    x = _lobe(lam, 0.362, 442.0, 0.0624, 0.0374) + _lobe(lam, 1.056, 599.8, 0.0264, 0.0323) + _lobe(lam, -0.065, 501.1, 0.0490, 0.0382)
    y = _lobe(lam, 0.821, 568.8, 0.0213, 0.0247) + _lobe(lam, 0.286, 530.9, 0.0613, 0.0322)
    z = _lobe(lam, 1.217, 437.0, 0.0845, 0.0278) + _lobe(lam, 0.681, 459.0, 0.0385, 0.0725)
    return np.stack([x, y, z])


def colour(lam, r):
    """The colour of a surface that sends back the share r of a white light at the wavelengths lam, as hex. A white card is FFFFFF."""
    q = _xyz(np.asarray(lam, float))
    white = q.sum(axis=1)
    xyz = (q @ np.asarray(r, float)) / white * np.array([0.95047, 1.0, 1.08883])
    rgb = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]]) @ xyz
    rgb = np.clip(rgb, 0, 1)
    rgb = np.where(rgb <= 0.0031308, 12.92 * rgb, 1.055 * rgb ** (1 / 2.4) - 0.055)
    return "#" + "".join(f"{round(255 * v):02X}" for v in rgb)


def arms():
    """The hundred people, from the arm that sends back least light to the one that sends back most: (share of visible light, colour)."""
    rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
    keys = [k for k in rows[0] if k.startswith("r") and int(k[1:]) >= 400]
    lam = [int(k[1:]) for k in keys]
    out = sorted((float(r["mean_400_700"]), colour(lam, [float(r[k]) for k in keys])) for r in rows)
    assert len(out) == 100
    assert colour(lam, [1.0] * len(lam)) == "#FFFFFF"
    return out


def darker(hexa, k):
    """The colour mixed with black."""
    h = hexa.lstrip("#")
    return "#" + "".join(f"{round(int(h[i:i + 2], 16) * (1 - k)):02X}" for i in (0, 2, 4))


def lighter(hexa, k):
    """The colour mixed with white."""
    h = hexa.lstrip("#")
    return "#" + "".join(f"{round(255 - (255 - int(h[i:i + 2], 16)) * (1 - k)):02X}" for i in (0, 2, 4))


# --------------------------------------------------------------------------------------------------------- parts of the skin
def wave(x, base, deep, period, phase=0.0):
    """The wavy lower border of the epidermis at x."""
    return base - deep * (0.5 + 0.5 * np.cos(2 * math.pi * (np.asarray(x) - phase) / period)) ** 1.6


def drop(x, y, r):
    """A drop of water that hangs or runs, with its tip up."""
    t = np.linspace(-0.5 * math.pi - 2.45, -0.5 * math.pi + 2.45, 40)
    p = np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)
    return np.vstack([p, [(x, y + 2.0 * r)]])


def coil(x, y, a, b, turns=5, n=220):
    """A tangled tube: the coil of a sweat gland with its middle at (x, y)."""
    t = np.linspace(0, 1, n)
    return np.stack([x + a * (0.30 + 0.70 * t) * np.cos(2 * math.pi * turns * t), y + b * (0.95 * np.sin(2 * math.pi * (turns * t + 0.10)) * (0.5 + 0.5 * t) + 0.25 * np.sin(5 * math.pi * t))], axis=1)


def arm(c, x, y, s, skin, flip=False, long=2.2, nail=None, edge=0.8):
    """A forearm with its hand, seen from the back of the hand, fingers to the right. (x, y) is the wrist and s the length of the hand."""
    f = -1 if flip else 1
    fingers = [((0.46, 0.155), (0.96, 0.245), 0.098), ((0.48, 0.055), (1.06, 0.09), 0.102), ((0.47, -0.05), (1.0, -0.07), 0.098), ((0.44, -0.145), (0.84, -0.215), 0.086)]
    thumb = [(0.06, 0.15), (0.22, 0.32), (0.40, 0.40), (0.56, 0.42)]
    parts = [sh.tube(sh.spline([(-long, 0.0), (-1.2, 0.01), (-0.45, 0.0), (0.0, 0.0), (0.12, 0.0)], 12), _taper(long)),
             sh.blob(0.30, 0.205, 0, n=40, power=2.7) + np.array([0.27, 0.0]),
             sh.tube(sh.spline(thumb, 8), 0.125)]
    parts += [oval(0.55, 0.42, 0.066, 0.058)]
    for a, b, v in fingers:
        parts += [sh.tube(np.linspace(a, b, 14), v), oval(*b, v / 2, v / 2)]
    out = sh.union(parts, 0.012, 1.4, step=0.02)

    def put(p):
        return np.asarray(p, float) * [s, f * s] + [x, y]

    c.polygon(put(out), fill=skin, color=darker(skin, 0.50), width=edge)
    line = darker(skin, 0.32)
    light = nail or lighter(skin, 0.45)
    for a, b, v in fingers:
        a, b = np.array(a), np.array(b)
        d = (b - a) / np.hypot(*(b - a))
        o = np.array([-d[1], d[0]])
        for u in (0.36, 0.70):
            m = a + u * (b - a)
            c.spline(put([m - o * v * 0.28, m + d * 0.012, m + o * v * 0.28]), color=line, width=0.6)
        k = b - d * 0.005
        c.polygon(put(sh.place(sh.blob(0.042, v * 0.30, 0, n=24, power=2.6), k, math.degrees(math.atan2(d[1], d[0])))), fill=light, color=line, width=0.5)
        c.spline(put([a - d * 0.02 - o * 0.03, a + d * 0.01, a - d * 0.02 + o * 0.03]), color=line, width=0.7)
    c.polygon(put(sh.place(sh.blob(0.042, 0.036, 0, n=24, power=2.6), (0.545, 0.425), 5)), fill=light, color=line, width=0.5)
    return put


def _taper(long, n=49):
    u = np.linspace(-long, 0.12, n)
    return 0.30 + 0.17 * np.clip((-u - 0.25) / 1.3, 0, 1) ** 0.8


# rows of the living epidermis from the lowest to the highest: (share of the height, width of a cell against the lowest row, nucleus)
ROWS = [(0.24, 1.0, 1.0), (0.21, 1.15, 0.9), (0.18, 1.35, 0.85), (0.14, 1.6, 0.75), (0.11, 1.9, 0.65), (0.07, 2.2, 0.5), (0.05, 2.5, 0.0)]


def living(c, x0, x1, low, top, wide, seed=1, fill=CELL, edge="membrane", width=0.6, paint=None, melano=()):
    """The living layers between the lower border low(x) and the height top. wide is the width of a cell of the lowest row.
    paint(row, number) may give another fill for a cell. Returns the middles of all cells as a dict {(row, number): (x, y, half width, half height)}."""
    rng = np.random.default_rng(seed)
    done, places = 0.0, {}
    for r, (h, k, nuc) in enumerate(ROWS):
        x = x0 - (rng.uniform(0.2, 0.8) * wide * k if r else 0.0)
        n = 0
        while x < x1 - 1e-6:
            v = wide * k * rng.uniform(0.9, 1.1)
            a, b = max(x, x0), min(x + v, x1)
            if b - a > 0.03:
                xs = np.linspace(a, b, 9)
                lo, hi = low(xs) + (top - low(xs)) * done, low(xs) + (top - low(xs)) * (done + h)
                g = 0.012 if h > 0.08 else 0.006
                ring = np.vstack([np.stack([xs, lo + g / 2], axis=1), np.stack([xs, hi - g / 2], axis=1)[::-1]])
                ring[:, 0] = (a + b) / 2 + (ring[:, 0] - (a + b) / 2) * (1 - g / (b - a))
                f = (paint(r, n) if paint else None) or fill
                c.polygon(ring, fill=f, color=edge, width=width)
                m = ((a + b) / 2, float((lo.mean() + hi.mean()) / 2), (b - a) / 2, float((hi - lo).mean() / 2))
                places[(r, n)] = m
                if nuc and b - a > 0.6 * v:
                    c.polygon(oval(m[0], m[1], min(m[2] * 0.52, 0.42 * wide), m[3] * 0.50 * (0.6 + 0.4 * nuc)), fill=NUC, color="dna", width=0.4)
            x += v
            n += 1
        done += h
    return places


def horny(c, x0, x1, low, top, layers, wide, seed=2, fill=HORN, edge="membrane", width=0.4, lift=0.0):
    """The horny layer: flat dead cells in `layers` rows between low and top."""
    rng = np.random.default_rng(seed)
    d = (top - low) / layers
    c.polygon([(x0, low), (x1, low), (x1, top), (x0, top)], fill=fill, color=None)
    for k in range(layers + 1):
        c.path([(x0, low + k * d), (x1, low + k * d)], color=edge, width=width)
        if k < layers:
            x = x0 + rng.uniform(0.1, 1.0) * wide
            while x < x1:
                c.path([(x, low + k * d), (x - 0.2 * d, low + (k + 1) * d)], color=edge, width=width)
                x += wide * rng.uniform(0.85, 1.15)


def fibres(c, x0, x1, y0, y1, n, long, seed=4, color=FIBRE, width=0.9):
    """Wavy cords of collagen in the box."""
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y, t = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(-0.5, 0.5) + (math.pi if rng.random() < 0.5 else 0)
        s = np.linspace(-0.5, 0.5, 7) * long
        p = np.stack([x + s * math.cos(t) - 0.03 * long * np.sin(12 * s / long) * math.sin(t), y + s * math.sin(t) + 0.06 * long * np.sin(12 * s / long)], axis=1)
        p = p[(p[:, 0] > x0) & (p[:, 0] < x1) & (p[:, 1] > y0) & (p[:, 1] < y1)]
        if len(p) > 3:
            c.spline(p, color=color, width=width)


def fat(c, x0, x1, y0, y1, r, seed=5):
    """Fat cells side by side, cut at the border of the box."""
    rng = np.random.default_rng(seed)
    y = y1 - r
    k = 0
    while y > y0 - r:
        x = x0 + (r if k % 2 else 0)
        while x < x1 + r:
            q = oval(x + rng.uniform(-0.1, 0.1) * r, y, 1.02 * r, 0.98 * r, n=30)
            q[:, 0] = np.clip(q[:, 0], x0, x1)
            q[:, 1] = np.clip(q[:, 1], y0, y1)
            if np.ptp(q[:, 0]) > 0.3 * r and np.ptp(q[:, 1]) > 0.3 * r:
                c.polygon(q, fill=FAT, color="wall", width=0.5)
            x += 2 * r
        y -= 1.75 * r
        k += 1
