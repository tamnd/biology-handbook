"""Helpers shared by the figures of F12, Chapter 6, "Under the garden". One unit of a drawing is one inch on the page.

The animals are drawn after living ones: a woodlouse has seven pairs of legs and seven broad rings behind the head, a millipede two pairs of
legs on most rings, a springtail three pairs of legs and a fork under the belly, an earthworm rings and one pale saddle near the head.
"""

import numpy as np

from bhb.figlib import tint as mix
from bhb.figlib.bio import shape as sh


def tint(colour, k):
    """A colour with the share k of white. A hex colour gives a hex colour."""
    if not colour.startswith("#"):
        return mix(colour, k)
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


GREEN = "#1E6E46"
WATER = "#2493B8"
EARTH = "#6B4A2F"
SUN = "#E9B93A"
CLAY = "#B5654A"
LEAF = tint(GREEN, 0.38)
GRASS = tint(GREEN, 0.15)
GOLD = tint(SUN, 0.10)
BROWN = "#A9774A"
DARK = "#7A5636"
TOPSOIL = tint(EARTH, 0.50)          # the dark soil with rotted leaves
SOIL = "#E4D3BD"                     # the pale soil below
RED = tint(CLAY, 0.40)               # clay
WORM = "#D08A7C"
SADDLE = "#EBC0B2"
GREY = "#8C8F94"
THREAD = "#FFFFFF"
WOOD = "#C9A777"
SKY = tint(WATER, 0.88)
CAP = "#B07B4F"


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


# ------------------------------------------------------------------------------------------------ a leaf in four states
HALF = [(0, 0), (0.14, 0.17), (0.36, 0.27), (0.62, 0.24), (0.84, 0.12), (1.0, 0.0)]


def leaf(c, at, angle, s, fill=GOLD, veins=4, width=0.7, state="whole", stalk=0.16, flip=False, ground=SOIL, key=0):
    """One leaf with its foot at `at`, its tip towards `angle` and the length s.

    state: whole, soft (pale spots), holed (holes and one bitten edge) or ribs (only the ribs are left)."""
    up = sh.spline(np.array(HALF), 6)
    if state == "holed":                       # a bay is bitten out of the upper edge
        k = (up[:, 0] > 0.42) & (up[:, 0] < 0.62)
        up = up.copy()
        up[k, 1] -= 0.13 * np.sin(np.pi * (up[k, 0] - 0.42) / 0.20) ** 0.7
    low = (sh.spline(np.array(HALF), 6) * [1, -1])[::-1][1:-1]
    q = put(at, s, angle, flip)
    rib = tint(DARK, 0.10) if state != "whole" else tint(DARK, 0.25)
    if state != "ribs":
        c.polygon(q(np.vstack([up, low])), fill=fill, color="ink", width=width)
    c.path(q([(-stalk, 0.0), (0.96, 0)]), color=rib, width=1.6 if s > 0.6 else 1.1)
    for k in range(veins):
        x = 0.16 + 0.66 * k / max(veins - 1, 1) if veins > 1 else 0.4
        y = np.interp(x + 0.13, up[:, 0], sh.spline(np.array(HALF), 6)[:, 1]) * 0.86
        for m in (1, -1):
            if state == "holed" and m == 1 and 0.35 < x < 0.6:
                continue
            c.path(q([(x, 0), (x + 0.13, m * y)]), color=rib, width=0.9 if s > 0.6 else 0.5)
            if state == "ribs":                # the fine net between the ribs
                for g in (0.35, 0.62, 0.85):
                    a = np.array([x + 0.13 * g, m * y * g])
                    c.path(q([a, a + [0.10, m * 0.01]]), color=rib, width=0.4)
    if state == "soft":
        rs = sh.rng("spots", key)
        for x, y, r in ((0.27, 0.10, 0.05), (0.47, -0.11, 0.06), (0.63, 0.09, 0.045), (0.33, -0.13, 0.035), (0.77, -0.05, 0.035), (0.50, 0.17, 0.03)):
            c.polygon(q(sh.blob(r, r * 0.8, rough=0.12, rs=rs, n=16) + [x, y]), fill=tint(BROWN, 0.55), color=None)
    if state == "holed":
        rs = sh.rng("holes", key)
        for x, y, a, b in ((0.29, 0.10, 0.07, 0.05), (0.44, -0.11, 0.10, 0.06), (0.67, 0.07, 0.05, 0.04), (0.72, -0.08, 0.06, 0.035), (0.24, -0.09, 0.045, 0.04)):
            c.polygon(q(sh.blob(a, b, rough=0.14, rs=rs, n=18) + [x, y]), fill=ground, color="ink", width=0.5)


def litter(c, x0, x1, y, key, n=0, s=(0.20, 0.30), fills=(BROWN, GOLD, tint(BROWN, 0.25))):
    """Fallen leaves that lie on the height y."""
    rs = sh.rng("litter", key)
    n = n or int((x1 - x0) / 0.13)
    for k in range(n):
        x = x0 + (x1 - x0) * (k + rs.uniform(0.1, 0.9)) / n
        a = rs.uniform(-16, 16) + (180 if k % 2 else 0)
        leaf(c, (x, y + rs.uniform(0.01, 0.06)), a, rs.uniform(*s), fill=fills[k % len(fills)], veins=2, width=0.5, stalk=0.12)


# ------------------------------------------------------------------------------------------------ animals
def worm(c, pts, wide=0.09, rings=0, saddle=0.27):
    """An earthworm along the points; the first point is the head."""
    p = curve(pts, 90)
    u = np.linspace(0, 1, 90)
    d = wide * np.clip(np.minimum(0.35 + u / 0.07, 0.45 + (1 - u) / 0.09), 0, 1)
    c.polygon(sh.tube(p, d), fill=WORM, color="ink", width=0.8)
    nr = sh.normals(p)
    i, j = int(90 * saddle), int(90 * (saddle + 0.09))
    if saddle:
        c.polygon(np.vstack([p[i:j] + nr[i:j] * wide * 0.52, (p[i:j] - nr[i:j] * wide * 0.52)[::-1]]), fill=SADDLE, color="ink", width=0.6)
    n = rings or int(sh.length(p) / (wide * 0.42))
    for k in range(2, n - 1):
        m = int(89 * k / n)
        if saddle and i - 1 <= m <= j:
            continue
        c.path([p[m] + nr[m] * d[m] * 0.42, p[m] - nr[m] * d[m] * 0.42], color=tint("#8A4538", 0.25), width=0.5)


def woodlouse(c, at, s=0.30, angle=0.0, flip=False, fill=GREY):
    """A woodlouse seen from above, s long, its head towards `angle`."""
    q = put(at, s, angle, flip)
    for k in range(7):
        x = 0.24 - 0.095 * k
        for m in (1, -1):
            c.path(q([(x, m * 0.17), (x + 0.03 - 0.015 * k, m * 0.31), (x - 0.01 - 0.02 * k, m * 0.37)]), color="ink", width=0.7)
    for m in (1, -1):
        c.path(q([(0.44, m * 0.05), (0.53, m * 0.15), (0.64, m * 0.14)]), color="ink", width=0.8)
        c.path(q([(-0.46, m * 0.03), (-0.55, m * 0.07)]), color="ink", width=0.8)
    c.polygon(q(sh.blob(0.48, 0.25, rough=0, n=40)), fill=fill, color="ink", width=0.8)
    for k in range(9):
        x = 0.30 - 0.088 * k
        y = 0.25 * np.sqrt(1 - (x / 0.48) ** 2)
        t = np.linspace(-1, 1, 9)
        c.path(q(np.stack([x - 0.05 * t**2, y * t * 0.99], axis=1)), color="ink", width=0.5)


def millipede(c, pts, wide=0.075):
    """A millipede along the points; the first point is the head."""
    p = curve(pts, 101)
    nr = sh.normals(p)
    t = sh.tangents(p)
    for k in range(4, 98, 3):
        for m in (1, -1):
            a = p[k] + nr[k] * m * wide * 0.4
            c.path([a, a + nr[k] * m * wide * 0.62 + t[k] * wide * (0.18 if (k // 3) % 2 else -0.12)], color="ink", width=0.5)
    c.polygon(sh.tube(p, wide), fill="#4A4038", color="ink", width=0.7)
    for k in range(6, 97, 4):
        c.path([p[k] + nr[k] * wide * 0.42, p[k] - nr[k] * wide * 0.42], color=tint("#4A4038", 0.55), width=0.5)
    for m in (1, -1):
        c.path([p[0], p[0] - t[0] * wide * 0.8 + nr[0] * m * wide * 0.7], color="ink", width=0.7)


def springtail(c, at, s=0.24, angle=0.0, flip=False, fill=tint(WATER, 0.55)):
    """A springtail seen from the side, s long, with its fork at the tail."""
    q = put(at, s, angle, flip)
    for x, y in ((0.22, -0.30), (0.10, -0.31), (-0.02, -0.30)):
        c.path(q([(x, -0.05), (x + 0.05, -0.17), (x, y)]), color="ink", width=0.6)
    c.path(q([(-0.34, -0.06), (-0.26, -0.20), (-0.50, -0.27)]), color="ink", width=0.7)
    c.path(q([(0.40, 0.10), (0.50, 0.24), (0.62, 0.24)]), color="ink", width=0.7)
    c.polygon(q(sh.spline([(0.30, 0.10), (0.05, 0.14), (-0.30, 0.10), (-0.50, 0.0), (-0.32, -0.10), (0.05, -0.13), (0.28, -0.08)], 6, closed=True)), fill=fill, color="ink", width=0.7)
    c.polygon(q(sh.blob(0.12, 0.11, rough=0, n=20) + [0.37, 0.03]), fill=fill, color="ink", width=0.7)
    for x in (0.14, -0.02, -0.18):
        c.path(q([(x, 0.12), (x - 0.01, -0.11)]), color="ink", width=0.4)
    c.polygon(q(sh.blob(0.025, 0.025, rough=0, n=10) + [0.40, 0.06]), fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ fungi, soil, heap
def mushroom(c, x, y, s=0.4, fill=CAP, lean=0.0):
    """A mushroom that stands on (x, y), s high."""
    q = put((x, y), s, lean)
    c.polygon(q([(-0.08, -0.04), (-0.065, 0.35), (-0.06, 0.62), (0.06, 0.62), (0.065, 0.35), (0.08, -0.04)]), fill="#F1E4D0", color="ink", width=0.7)
    cap = sh.spline([(-0.40, 0.58), (-0.36, 0.76), (-0.20, 0.93), (0, 1.0), (0.20, 0.93), (0.36, 0.76), (0.40, 0.58)], 6)
    under = np.array([(0.25, 0.555), (0.0, 0.55), (-0.25, 0.555)])
    c.polygon(q(np.vstack([cap, under])), fill=fill, color="ink", width=0.8)
    for k in np.linspace(-0.30, 0.30, 7):
        if abs(k) > 0.07:
            c.path(q([(k, 0.565), (k * 0.9, 0.61)]), color="ink", width=0.4)


def threads(c, start, angle, length, key, depth=4, width=1.1, color=THREAD, floor=0.06, ceil=9.0, x0=0.05, x1=5.24, spread=32):
    """A fan of threads of a fungus that branches from `start` towards `angle`."""
    rs = sh.rng("threads", key)

    def grow(p, a, L, d, wd):
        pts = [np.array(p, float)]
        for _ in range(3):
            a += rs.uniform(-14, 14)
            q = pts[-1] + L / 3 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
            if not (x0 < q[0] < x1 and floor < q[1] < ceil):
                break
            pts.append(q)
        if len(pts) > 1:
            c.spline([tuple(v) for v in pts], color=color, width=wd, cap="round")
        if d and len(pts) == 4:
            for m in (1, -1):
                grow(pts[-1], a + m * rs.uniform(0.5, 1.2) * spread, L * rs.uniform(0.66, 0.9), d - 1, max(wd * 0.82, 0.5))

    grow(start, angle, length, depth, width)


def crumbs(c, x0, x1, y0, y1, n, key, r=(0.012, 0.03), fill=tint(EARTH, 0.20), keep=None):
    """Loose crumbs of dark soil in a box."""
    rs = sh.rng("crumbs", key)
    for _ in range(n):
        x, y, a = rs.uniform(x0, x1), rs.uniform(y0, y1), rs.uniform(*r)
        if keep is None or keep(x, y):
            c.polygon(sh.blob(a, a * 0.8, rough=0.12, rs=rs, n=10) + [x, y], fill=fill, color=None)


def stones(c, spots, key=0, fill="#CFC8BE"):
    rs = sh.rng("stones", key)
    for x, y, r in spots:
        c.polygon(sh.blob(r, r * 0.72, rough=0.10, rs=rs, n=20) + [x, y], fill=fill, color="ink", width=0.6)


def grass(c, x0, x1, y, key, high=0.13, gap=0.05):
    """Blades of grass on the height y."""
    rs = sh.rng("grass", key)
    for x in np.arange(x0 + 0.02, x1, gap):
        h = high * rs.uniform(0.6, 1.1)
        c.path([(x, y), (x + rs.uniform(-0.04, 0.04), y + h)], color=GRASS, width=1.0)


def cast(c, x, y, s=0.2):
    """A worm cast on (x, y): coils of soil."""
    for u, v, a in ((-0.42, 0.10, 0.26), (0.40, 0.10, 0.27), (0.0, 0.12, 0.30), (-0.20, 0.34, 0.24), (0.22, 0.35, 0.23), (0.02, 0.54, 0.19)):
        c.polygon(oval(x + u * s, y + v * s, a * s, a * s * 0.62, 20), fill=tint(EARTH, 0.32), color="ink", width=0.6)


def steam(c, x, y, s=0.4, color=tint("#2493B8", 0.35)):
    for u in (-0.16, 0.0, 0.16):
        line(c, (x + u, y), (x + u + 0.05, y + 0.3 * s), (x + u - 0.04, y + 0.65 * s), (x + u + 0.03, y + s), color=color, width=1.5)


def tree(c, x, y, high, crown, wide=0.09, fill=GOLD):
    """A tree on (x, y): its trunk and a round crown of the half width `crown`."""
    c.polygon([(x - wide, y), (x - wide * 0.55, y + high * 0.55), (x + wide * 0.55, y + high * 0.55), (x + wide, y)], fill=tint(DARK, 0.15), color="ink", width=0.8)
    rs = sh.rng("tree", x, y)
    c.polygon(sh.blob(crown, crown * 0.78, rough=0.09, rs=rs, n=60, modes=(5, 9)) + [x, y + high * 0.72], fill=fill, color="ink", width=0.9)


def heap(c, x, y, wide, high, key=1):
    """An open heap of peel and leaves on (x, y)."""
    t = np.linspace(-1, 1, 41)
    rs = sh.rng("heap", key)
    top = np.stack([x + wide / 2 * t, y + high * (1 - np.abs(t) ** 2.2) ** 0.8 + 0.012 * np.sin(17 * t) * (1 - t**2)], axis=1)
    c.polygon(np.vstack([top, [(x + wide / 2, y), (x - wide / 2, y)]]), fill=tint(EARTH, 0.25), color="ink", width=0.9)
    for k in range(int(26 * wide * high / 0.5) + 8):
        u, v = rs.uniform(-0.74, 0.74), rs.uniform(0.14, 0.78)
        yy = v * high * (1 - abs(u) ** 2.2) ** 0.8
        f = (LEAF, GOLD, tint(BROWN, 0.2), tint(GREEN, 0.55))[k % 4]
        leaf(c, (x + u * wide / 2, y + yy), rs.uniform(0, 360), 0.13, fill=f, veins=0, width=0.4, stalk=0)
    return y + high


def teabag(c, x, y, s=0.26, fill=LEAF, string=0.3):
    """A tea bag with a string and a label; (x, y) is the middle of the bag."""
    line(c, (x, y + s / 2), (x + 0.03, y + s / 2 + string / 2), (x, y + s / 2 + string), color="ink", width=0.8)
    rect(c, x - 0.07, y + s / 2 + string, x + 0.07, y + s / 2 + string + 0.12, "white", "ink", 0.7)
    rect(c, x - s / 2, y - s / 2, x + s / 2, y + s / 2, tint(fill, 0.25), "ink", 0.8)
    rs = sh.rng("tea", x, y)
    for _ in range(26):
        u, v = rs.uniform(-0.42, 0.42, 2)
        a = rs.uniform(0, np.pi)
        c.path([(x + s * u, y + s * v * 0.9 - 0.01), (x + s * u + 0.03 * np.cos(a), y + s * v * 0.9 - 0.01 + 0.02 * np.sin(a))], color=tint(EARTH, 0.05), width=0.7)
