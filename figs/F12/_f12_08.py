"""Helpers shared by the figures of F12, Chapter 8, "Weeds, lawns and street trees". One unit of a drawing is one inch on the page.

Forms after living plants: a dandelion has toothed leaves in a flat ring, one head on a hollow stalk and one thick root; a grass plant has narrow blades
that all come from one place at the soil. The house is that of the opening plate of Chapter 1: white walls, a thick dark roof, a window with a pot plant.
"""

import numpy as np

from bhb.figlib import tint as mix
from bhb.figlib.bio import shape as sh


def tint(colour, k):
    """A colour with the share k of white. A hex colour gives a hex colour."""
    if not colour.startswith("#"):
        return mix(colour, k)
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


CODE = "F12"
GREEN = "#1E6E46"
WATER = "#2493B8"
CLAY = "#B5654A"
EARTH = "#6B4A2F"
SUN = "#E9B93A"
LEAF = tint(GREEN, 0.38)
LEAF2 = tint(GREEN, 0.55)
STEM = tint(GREEN, 0.20)
YELLOW = tint(SUN, 0.10)
POT = tint(CLAY, 0.45)
POT_DARK = tint(CLAY, 0.25)
SOIL = tint(EARTH, 0.60)
CRUMB = tint(EARTH, 0.42)
WET = tint(WATER, 0.45)
SKY = tint(WATER, 0.88)
WALL = tint("muted", 0.72)
ROOT = "#F3E9D2"
RED = "#C8452F"
SLAB = tint("#6F7682", 0.45)
STONE = tint("#6F7682", 0.62)
SAND = tint(SUN, 0.62)
BARK = tint(EARTH, 0.28)
GREY = tint("ink", 0.45)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def stroke(c, p, color="ink", width=1.3):
    """A round-ended line through many even points, thinned out so that the picture stays small."""
    k = max(1, len(p) // 12)
    q = np.vstack([p[:-1][::k], p[-1:]])
    c.spline([tuple(v) for v in q], color=color, width=width, cap="round")


def lead(c, *pts):
    c.path(list(pts), color="ink", width=0.6)


def rect(c, x0, y0, x1, y1, fill, color=None, width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def oval(x, y, a, b=0.0, n=40):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(at, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), at, angle, s, flip)


def curve(pts, n=80):
    """A smooth line through the points with n equal steps."""
    p = sh.spline(list(pts), 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


# ------------------------------------------------------------------------------------------------ plants
EGG = [(0, 0), (0.16, 0.17), (0.42, 0.27), (0.72, 0.19), (0.92, 0.07), (1.0, 0.0)]
TOOTH = [(0.0, 0.02), (0.18, 0.03), (0.14, 0.09), (0.30, 0.04), (0.27, 0.13), (0.46, 0.06), (0.43, 0.17), (0.64, 0.08), (0.62, 0.18), (0.86, 0.11), (1.0, 0.0)]


def leaf(c, at, angle, s, fill=LEAF, form=None, width=0.6, smooth=True, flat=1.0):
    """One leaf with its foot at `at`, its tip towards `angle` and the length s."""
    half = np.array(form or EGG) * [1, flat]
    up = sh.spline(half, 6) if smooth else half
    q = put(at, s, angle)
    c.polygon(q(np.vstack([up, (up * [1, -1])[::-1][1:-1]])), fill=fill, color="ink", width=width)
    c.path(q([(0.0, 0), (0.90, 0)]), color=STEM, width=0.6)


def rosette(c, x, y, s, k=1.0, angles=(4, 176, 24, 156, 48, 132, 75, 108)):
    """A flat ring of toothed leaves, seen from the side."""
    for i, a in enumerate(angles):
        leaf(c, (x, y), a, s * (1.0 - 0.07 * (i // 2)), fill=LEAF if i % 4 < 2 else LEAF2, form=TOOTH, width=0.6 * k, smooth=False)


def yellow_head(c, x, y, r, k=1.0):
    """A dandelion head in flower, seen a little from the side."""
    for ring, n, f in ((1.0, 15, tint(SUN, 0.05)), (0.66, 11, tint(SUN, 0.35))):
        for i in range(n):
            a = 2 * np.pi * i / n
            p = put((x, y), r * ring, np.degrees(a))
            c.polygon(p(oval(0.62, 0, 0.40, 0.15, 14)), fill=f, color="ink", width=0.35 * k)
    c.polygon(oval(x, y, 0.22 * r), fill=SUN, color=None)


def dandelion(c, x, y, s, tall, k=1.0, bend=0.06):
    stroke(c, curve([(x, y), (x + bend * 0.6, y + tall * 0.5), (x + bend, y + tall)], 25), color=STEM, width=2.2 * k)
    rosette(c, x, y, s, k)
    yellow_head(c, x + bend, y + tall + 0.02, 0.24 * s + 0.03, k)


def blade(c, x, y, top, lean, wide=0.045, fill=LEAF, cut=None, width=0.5):
    """A blade of grass from (x, y) up to the height `top`, with its tip `lean` to the side; `cut` ends it flat at that height."""
    p = curve([(x, y), (x + 0.22 * lean, y + 0.50 * top), (x + 0.62 * lean, y + 0.86 * top), (x + lean, y + top)], 40)
    t = np.linspace(0, 1, 40)
    half = wide / 2 * (1 - t ** 3)
    if cut is not None:
        keep = p[:, 1] <= cut
        p, half = p[keep], half[keep]
    d = np.gradient(p, axis=0)
    n = np.stack([-d[:, 1], d[:, 0]], axis=1) / np.hypot(d[:, 0], d[:, 1])[:, None]
    c.polygon(np.vstack([(p + n * half[:, None])[::3], (p - n * half[:, None])[::-1][::3]]), fill=fill, color="ink", width=width)


BLADES = [(-0.46, 0.80), (0.48, 0.84), (-0.30, 0.95), (0.31, 0.93), (-0.16, 1.02), (0.17, 1.0), (0.02, 1.05)]


def grass(c, x, y, tall, wide=1.0, cut=None, dot=True, thick=0.05):
    """A grass plant; the red dot is the growing point close to the soil."""
    for i, (u, v) in enumerate(BLADES):
        blade(c, x + 0.05 * u * wide, y, v * tall, u * wide, thick, LEAF if i % 2 else LEAF2, cut)
    if dot:
        c.circle((x, y + 0.05), 0.055, fill=RED, color="white", width=0.8)


def turf(c, x0, x1, y, high, key, gap=0.045, color=None):
    """A row of short blades."""
    rs = sh.rng("turf", key)
    for x in np.arange(x0, x1, gap):
        h = high * rs.uniform(0.7, 1.1)
        c.path([(x, y), (x + rs.uniform(-0.03, 0.03), y + h)], color=color or STEM, width=1.1)


def crown(c, x, y, r, key="crown", fill=LEAF, tall=0.92, k=1.0):
    """The crown of a tree: a cloud with bumps, and a few tufts of leaves inside."""
    n = 11
    rs = sh.rng("crown", key)
    pts = []
    for i in range(n):
        a = 2 * np.pi * i / n
        cx, cy = x + 0.76 * r * np.cos(a), y + 0.76 * r * tall * np.sin(a)
        rr = 0.33 * r * rs.uniform(0.92, 1.10)
        for b in np.linspace(a - 1.05, a + 1.05, 9):
            pts.append((cx + rr * np.cos(b), cy + rr * np.sin(b)))
    c.polygon(pts, fill=fill, color="ink", width=1.0 * k)
    for u, v in ((-0.45, 0.30), (0.05, 0.50), (0.45, 0.20), (-0.20, -0.10), (0.28, -0.30), (-0.52, -0.25)):
        t = np.linspace(np.pi * 0.1, np.pi * 0.9, 8)
        c.path([(x + u * r + 0.16 * r * np.cos(a), y + v * r * tall + 0.10 * r * np.sin(a)) for a in t], color=STEM, width=0.9 * k)


def trunk(c, x, y, top, wide=0.13):
    a = wide / 2
    c.polygon([(x - 1.5 * a, y), (x - a, y + 0.12), (x - 0.8 * a, top), (x + 0.8 * a, top), (x + a, y + 0.12), (x + 1.5 * a, y)], fill=BARK, color="ink", width=0.9)


def tree(c, x, y, high, r, key="tree", k=1.0, wide=0.13, fill=LEAF):
    """A tree on (x, y); `high` is the height of the middle of its crown."""
    trunk(c, x, y, y + high - 0.3 * r, wide)
    crown(c, x, y + high, r, key, fill, k=k)


def person(c, x, y, high, fill="white", side=1):
    """A person who stands on y, seen from the front."""
    h = high
    for m in (1, -1):
        c.polygon([(x + m * 0.015 * h, y), (x + m * 0.10 * h, y), (x + m * 0.095 * h, y + 0.46 * h), (x + m * 0.005 * h, y + 0.46 * h)], fill=tint("ink", 0.45), color="ink", width=0.8)
    for m in (1, -1):
        c.polygon(sh.spline([(x + m * 0.10 * h, y + 0.80 * h), (x + m * 0.17 * h, y + 0.62 * h), (x + m * 0.17 * h, y + 0.44 * h), (x + m * 0.12 * h, y + 0.44 * h), (x + m * 0.10 * h, y + 0.62 * h)], 5, closed=True), fill=fill, color="ink", width=0.8)
    c.polygon([(x - 0.11 * h, y + 0.42 * h), (x + 0.11 * h, y + 0.42 * h), (x + 0.13 * h, y + 0.76 * h), (x + 0.06 * h, y + 0.83 * h), (x - 0.06 * h, y + 0.83 * h), (x - 0.13 * h, y + 0.76 * h)], fill=fill, color="ink", width=0.9)
    c.polygon(oval(x, y + 0.92 * h, 0.075 * h, 0.085 * h), fill=tint(CLAY, 0.60), color="ink", width=0.9)
    t = np.linspace(-0.1, np.pi + 0.1, 14)
    c.polygon([(x + 0.082 * h * np.cos(a), y + 0.935 * h + 0.082 * h * np.sin(a)) for a in t], fill=tint("ink", 0.20), color=None)


def bottle(c, at, s, angle=0.0, sand=True, seeds=True, k=1.0):
    """A bottle of the length s with its foot at `at` and its mouth towards `angle`, filled with sand and seeds."""
    q = put(at, s, angle)
    half = np.array([(0.0, 0.0), (0.0, 0.16), (0.03, 0.19), (0.62, 0.19), (0.76, 0.09), (0.94, 0.08), (0.95, 0.105), (1.0, 0.105), (1.0, 0.0)])
    out = np.vstack([half, (half * [1, -1])[::-1][1:-1]])
    c.polygon(q(out), fill=SAND if sand else tint(WATER, 0.85), color="ink", width=1.0 * k)
    if seeds:
        for u, v in ((0.10, 0.09), (0.16, -0.08), (0.24, 0.03), (0.33, 0.11), (0.36, -0.10), (0.46, 0.02), (0.55, 0.10), (0.58, -0.09), (0.68, 0.0), (0.82, 0.02)):
            c.polygon(q(oval(u, v, 0.030, 0.020, 12)), fill="ink", color=None)


def heavy_seed(c, at, s, angle=0.0, k=1.0):
    """A heavy seed of Crepis: thick, curved a little, with no tuft."""
    q = put(at, s, angle)
    c.polygon(q(sh.spline([(-0.5, 0.0), (-0.3, 0.13), (0.1, 0.16), (0.45, 0.06), (0.5, 0.0), (0.35, -0.10), (0.0, -0.10), (-0.35, -0.08)], 5, closed=True)), fill=EARTH, color="ink", width=0.7 * k)
    c.path(q([(-0.36, 0.02), (0.0, 0.05), (0.36, 0.02)]), color=tint(EARTH, 0.6), width=0.5 * k)


def flying_seed(c, at, s, angle=90.0, k=1.0):
    """A thin seed with a tuft of hairs; the tuft points to `angle`."""
    q = put(at, s, angle)
    for a in np.linspace(-62, 62, 11):
        r = np.radians(a)
        c.path(q([(0.42, 0.0), (0.42 + 0.58 * np.cos(r), 0.58 * np.sin(r))]), color=GREY, width=0.6 * k)
    c.polygon(q(sh.spline([(-0.20, 0), (0.05, 0.055), (0.40, 0.02), (0.42, 0), (0.40, -0.02), (0.05, -0.055)], 4, closed=True)), fill=tint(EARTH, 0.25), color="ink", width=0.5 * k)


def mower(c, x, y, s=1.0, flip=False):
    """A push mower that stands on y, its handle to the left."""
    m = -1 if flip else 1
    p = lambda u, v: (x + m * u * s, y + v * s)
    c.path([p(-0.10, 0.18), p(-0.62, 0.78)], color="ink", width=2.4 * s)
    c.path([p(-0.62, 0.78), p(-0.74, 0.80)], color="ink", width=2.8 * s)
    c.polygon([p(-0.24, 0.08), p(0.24, 0.08), p(0.22, 0.24), p(-0.20, 0.24)], fill=tint(RED, 0.35), color="ink", width=0.9)
    c.polygon([p(-0.09, 0.24), p(0.11, 0.24), p(0.09, 0.36), p(-0.07, 0.36)], fill=tint("ink", 0.35), color="ink", width=0.9)
    for u in (-0.22, 0.22):
        c.polygon(oval(*p(u, 0.09), 0.09 * s), fill=tint("ink", 0.25), color="ink", width=0.8)
        c.polygon(oval(*p(u, 0.09), 0.035 * s), fill="white", color=None)


def bird(c, x, y, s=1.0, flip=False):
    """A small bird that stands on y."""
    m = -1 if flip else 1
    p = lambda pts: [(x + m * u * s, y + v * s) for u, v in pts]
    for u in (-0.01, 0.04):
        c.path(p([(u, 0.07), (u + 0.01, 0.0)]), color="ink", width=0.8)
    c.polygon(sh.spline(p([(-0.20, 0.08), (-0.08, 0.16), (0.02, 0.20), (0.07, 0.25), (0.14, 0.24), (0.16, 0.18), (0.11, 0.09), (0.02, 0.05), (-0.08, 0.06)]), 5, closed=True), fill=tint(EARTH, 0.45), color="ink", width=0.8)
    c.polygon(p([(-0.16, 0.10), (-0.30, 0.05), (-0.28, 0.02), (-0.13, 0.07)]), fill=tint(EARTH, 0.30), color="ink", width=0.7)
    c.polygon(p([(0.155, 0.215), (0.215, 0.195), (0.155, 0.185)]), fill=SUN, color="ink", width=0.5)
    c.polygon(oval(*p([(0.115, 0.215)])[0], 0.012 * s, n=10), fill="ink", color=None)


def sun(c, x, y, r=0.16, rays=10):
    for k in range(rays):
        a = 2 * np.pi * k / rays
        c.path([(x + 1.35 * r * np.cos(a), y + 1.35 * r * np.sin(a)), (x + 1.85 * r * np.cos(a), y + 1.85 * r * np.sin(a))], color=SUN, width=1.6)
    c.polygon(oval(x, y, r), fill=SUN, color=None)


def slabs(c, x0, x1, y0, y1, joints, fill=SLAB):
    """Paving slabs in section between the joints, a list of (middle, width)."""
    edges = [x0] + [e for m, g in joints for e in (m - g / 2, m + g / 2)] + [x1]
    for a, b in zip(edges[::2], edges[1::2], strict=True):
        rect(c, a, y0, b, y1, fill, "ink", 0.9)
