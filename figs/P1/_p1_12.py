"""Helpers shared by the figures of P1, Chapter 12, "Two bodies take turns". One unit of a drawing is one inch on the page.

Teal always means one set of chromosomes (n) and purple two sets (2n)."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
HAP, HAPS, HAPD = tint("series3", 0.45), tint("series3", 0.78), tint("series3", 0.15)
DIP, DIPS, DIPD = tint("series4", 0.55), tint("series4", 0.82), tint("series4", 0.25)
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
WATER = tint("water", 0.78)
GREEN, GREENS = tint("plastid", 0.42), tint("plastid", 0.72)
BROWN, BROWNS = tint("series2", 0.50), tint("series2", 0.78)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def sets(c, x, y, two=False, pos="center"):
    """The sign n or 2n."""
    c.label((x, y), "2n" if two else "n", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, angle=0.0, n=48):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def curve(pts, n=120):
    """A smooth line through the points with n points at equal steps."""
    return sh.resample(sh.spline(pts, 24), n=n)


def rod(c, pts, wide, fill, width=0.8, edge="ink", taper=None, n=80):
    """A stem, a root or a stalk along the points."""
    p = curve(pts, n)
    v = wide if taper is None else wide * np.linspace(1, taper, n)
    c.polygon(sh.tube(p, v), fill=fill, color=edge, width=width)
    return p


# ------------------------------------------------------------------------------------------------ moss
def moss_leaf(c, at, angle, long, wide, fill=HAP, bend=0.0, width=0.6, rib=True):
    """A pointed leaf from its base at `at`. bend > 0 lets the tip hang outward to the left of its way."""
    t = np.linspace(0, 1, 26 if long > 0.2 else 11)
    mid = np.stack([t * long, bend * long * t**2], 1)
    h = wide / 2 * (np.sin(math.pi * t**0.62) ** 0.9 * 0.92 + 0.32 * (1 - t) * (t < 0.999))
    nr = sh.normals(mid)
    out = np.vstack([mid + nr * h[:, None], (mid - nr * h[:, None])[::-1]])
    c.polygon(sh.place(out, at, angle), fill=fill, color="ink", width=width)
    if rib:
        c.path(sh.place(mid[: int(0.85 * len(mid))], at, angle), color="ink", width=0.35)


def moss_shoot(c, x, y, tall, wet=True, fill=HAP, rows=9, leaf=0.0, lean=0.0, threads=True, width=0.6, front=True):
    """A leafy shoot from (x, y) upward; returns its tip."""
    leaf = leaf or tall * 0.34
    up = curve([(x, y), (x + 0.35 * lean, y + 0.5 * tall), (x + lean, y + tall)], 60)
    if threads:
        rs = sh.rng("threads", round(x, 2))
        for k in range(6):
            a = math.radians(-90 + (k - 2.5) * 24)
            r = tall * rs.uniform(0.16, 0.26)
            line(c, (x, y + 0.02), (x + 0.5 * r * math.cos(a) + 0.01, y + 0.55 * r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), width=0.5, color=GREY)
    c.path(up, color="ink", width=2.0)
    c.path(up, color=fill, width=1.0)
    for k in range(rows):
        u = 0.06 + 0.86 * k / (rows - 1)
        p = up[int(u * 59)]
        s = leaf * (0.72 + 0.5 * math.sin(math.pi * min(u + 0.12, 1)))
        out = (62 - 34 * u) if wet else (15 - 5 * u)
        for m in (1, -1):
            moss_leaf(c, p, 90 + m * out, s * (1 if wet else 0.92), s * (0.36 if wet else 0.20), fill=fill, bend=m * (0.16 if wet else -0.10), width=width)
        if front and k < rows - 1:
            q = up[min(int((u + 0.04) * 59), 59)]
            moss_leaf(c, q, 90 + (1 if k % 2 else -1) * (30 if wet else 6), s * (0.80 if wet else 0.72), s * (0.27 if wet else 0.18), fill=fill, bend=(0.12 if wet else 0) * (1 if k % 2 else -1), width=width)
    tip = up[-1]
    for a in (16, -16, 0):
        moss_leaf(c, tip - np.array([0, 0.05 * tall]), 90 + a * (1 if wet else 0.4), leaf * 0.62, leaf * (0.24 if wet else 0.15), fill=fill, width=width)
    return tip


def capsule(c, x, y, s, angle=90.0, cap=False, fill=DIP, lid=True, width=0.8, open_=False):
    """A capsule, s long, from its neck at (x, y) in the direction `angle`; cap=True puts the pointed cap of the mother over it."""
    q = lambda p: sh.place(np.asarray(p, float), (x, y), angle, s)
    half = [(0.0, 0.05), (0.14, 0.10), (0.34, 0.20), (0.58, 0.23), (0.80, 0.17)]
    if open_:
        half += [(0.86, 0.16)]
    else:
        half += [(0.92, 0.12), (1.0, 0.03)] if lid else [(0.92, 0.10)]
    p = sh.spline(half, 6)
    c.polygon(q(np.vstack([p, (p * [1, -1])[::-1]])), fill=fill, color="ink", width=width)
    if lid and not open_:
        c.path(q([(0.80, 0.17), (0.80, -0.17)]), color="ink", width=0.6)
    if open_:
        for u in np.linspace(-0.15, 0.15, 6):
            c.path(q([(0.86, u), (1.03, u * 1.7)]), color="ink", width=0.7)
    if cap:
        h = sh.spline([(0.42, 0.265), (0.62, 0.28), (0.84, 0.235), (1.02, 0.12), (1.20, 0.035), (1.42, 0.0)], 6)
        c.polygon(q(np.vstack([h, (h * [1, -1])[::-1]])), fill=HAP, color="ink", width=width)


def nodding(c, x, y, tall, side=1, s=0.24, fill=DIP, width=1.4, lean=0.0, open_=False):
    """A stalk with a capsule that hangs over to one side."""
    r = 0.42 * s
    top = (x + lean, y + tall)
    p = curve([(x, y), (x + 0.5 * lean - side * 0.01, y + 0.5 * tall), (top[0], top[1] - r), (top[0] + side * 0.4 * r, top[1] + 0.1 * r), (top[0] + side * 1.3 * r, top[1] - 0.35 * r)], 80)
    c.path(p, color="ink", width=width + 0.9)
    c.path(p, color=fill, width=width)
    d = p[-1] - p[-6]
    capsule(c, *p[-1], s, math.degrees(math.atan2(d[1], d[0])) - side * 22, fill=fill, open_=open_)
    return p


def spore(c, x, y, r, fill=HAP, width=0.8):
    c.circle((x, y), r, fill=fill, color="ink", width=width)
    c.circle((x, y), 0.36 * r, fill=HAPD if fill == HAP else DIPD, color=None)


def thread(c, pts, wide=0.05, cells=8, fill=HAP, width=0.6):
    """A thread of cells in one row."""
    p = curve(pts, 90)
    c.polygon(sh.tube(p, wide), fill=fill, color="ink", width=width)
    nr = sh.normals(p)
    for k in range(1, cells):
        i = int(89 * k / cells)
        s = 0.25 * wide * (1 if k % 2 else -1)
        t = sh.tangents(p)[i]
        c.path([p[i] + nr[i] * wide / 2 + t * s, p[i] - nr[i] * wide / 2 - t * s], color="ink", width=width)
    return p


def swimmer(c, x, y, s, angle):
    """A sperm cell with two whips behind its head, s long."""
    q = lambda p: sh.place(np.asarray(p, float), (x, y), angle, s)
    c.spline(q([(0.0, 0.0), (0.10, 0.06), (0.22, 0.02), (0.34, 0.05), (0.42, 0.0)]), color=HAPD, width=1.9, cap="round")
    for m in (1, -1):
        c.spline(q([(0.38, 0.0), (0.20, m * 0.16), (-0.05, m * 0.10), (-0.28, m * 0.20), (-0.55, m * 0.12)]), color="ink", width=0.55)


def sac(c, x, y, s, angle=90.0, fill=HAPS, dots=True):
    """The sac with sperm cells of a moss, s long."""
    p = sh.spline([(0, 0.05), (0.18, 0.13), (0.5, 0.19), (0.82, 0.14), (1.0, 0.0), (0.82, -0.14), (0.5, -0.19), (0.18, -0.13), (0, -0.05)], 6)
    c.polygon(sh.place(p, (x, y), angle, s), fill=fill, color="ink", width=0.7)
    if dots:
        d = [(u, v) for u in (0.24, 0.38, 0.52, 0.66, 0.80) for v in (-0.07, 0.0, 0.07)]
        c.stipple(sh.place(np.array(d), (x, y), angle, s), 0.075 * s, color=HAPD)


def flask(c, x, y, s, angle=90.0, fill=HAPS, egg=HAPD):
    """The flask with one egg in its belly, s long; its neck is open at the far end."""
    up = sh.spline([(0, 0.06), (0.10, 0.15), (0.26, 0.19), (0.42, 0.12), (0.56, 0.065), (0.85, 0.06), (1.0, 0.09)], 6)
    q = lambda p: sh.place(np.asarray(p, float), (x, y), angle, s)
    c.polygon(q(np.vstack([up, (up * [1, -1])[::-1]])), fill=fill, color="ink", width=0.7)
    c.polygon(q(np.array([[0.40, 0.022], [1.0, 0.03], [1.0, -0.03], [0.40, -0.022]])), fill="white", color=None)
    if egg:
        c.circle(q([(0.25, 0.0)])[0], 0.10 * s, fill=egg, color="ink", width=0.5)


# ------------------------------------------------------------------------------------------------ fern
def pinna(c, at, angle, long, wide, lobes=8, fill=DIP, width=0.5):
    t = np.linspace(0, 1, (16 if long > 0.2 else 6) * lobes + 1)
    h = wide / 2 * np.clip(1 - t, 0, 1) ** 0.65 * (0.42 + 0.58 * np.abs(np.sin(math.pi * lobes * t)) ** 0.7) + 0.002
    out = np.vstack([np.stack([t * long, h], 1), np.stack([t * long, -h], 1)[::-1]])
    c.polygon(sh.place(out, at, angle), fill=fill, color="ink", width=width)
    c.path(sh.place([(0, 0), (0.93 * long, 0)], at, angle), color="ink", width=0.35)


def frond(c, pts, wide, pairs=14, fill=DIP, lobes=8, bare=0.20, width=0.5):
    """A divided leaf along the points, from the foot to the tip."""
    p = curve(pts, 200)
    tg = sh.tangents(p)
    c.path(p, color="ink", width=1.2)
    long = sh.length(p)
    for k in range(pairs):
        u = bare + (0.97 - bare) * k / (pairs - 1)
        i = int(u * 199)
        a = math.degrees(math.atan2(tg[i][1], tg[i][0]))
        v = (u - bare) / (1 - bare)
        s = wide / 2 * (0.62 + 0.9 * v) if v < 0.33 else wide / 2 * (1.22 * (1 - v) ** 0.8 + 0.06) / (0.885)
        s = min(s, wide / 2)
        for m in (1, -1):
            pinna(c, p[i], a + m * (74 - 26 * v), s, min(0.36 * s, 1.15 * (1 - bare) * long / pairs) + 0.012, lobes=max(3, int(lobes * (1 - 0.6 * v))), fill=fill, width=width)
    return p


def heart_shape():
    h = [(0.0, 0.24), (0.05, 0.36), (0.18, 0.46), (0.36, 0.44), (0.49, 0.28), (0.49, 0.05), (0.38, -0.18), (0.20, -0.38), (0.0, -0.48)]
    p = sh.spline(h, 8)
    return np.vstack([p, (p * [-1, 1])[::-1][1:-1]])


def heart(c, x, y, s, angle=0.0, fill=HAP, threads=True, width=0.9):
    """The green heart of a fern, s long, with the notch upward."""
    q = lambda p: sh.place(np.asarray(p, float), (x, y), angle, s)
    if threads:
        rs = sh.rng("heart", round(x, 2))
        for k in range(15):
            u, v = rs.uniform(-0.17, 0.17), rs.uniform(-0.40, -0.16)
            l, d = rs.uniform(0.20, 0.34), rs.uniform(-0.09, 0.09)
            c.spline(q([(u * 0.8, v), (u + d, v - 0.5 * l), (u * 1.3 + d * 0.4, v - l)]), color=GREY, width=0.5, layer=0)
    c.polygon(q(heart_shape()), fill=fill, color="ink", width=width)
    return q


# ------------------------------------------------------------------------------------------------ bean
def leaflet(c, at, angle, long, wide, fill=DIP, lop=0.0, width=0.6, veins=3):
    """An oval pointed leaflet of a bean; lop > 0 makes its left side wider."""
    up = sh.spline([(0, 0), (0.10, 0.34), (0.32, 0.50), (0.60, 0.36), (0.84, 0.13), (1.0, 0.0)], 8)
    a, b = up * [long, wide * (1 + lop)], up * [long, -wide * (1 - lop)]
    c.polygon(sh.place(np.vstack([a, b[::-1]]), at, angle), fill=fill, color="ink", width=width)
    c.path(sh.place([(0, 0), (0.92 * long, 0)], at, angle), color="ink", width=0.4)
    for k in range(veins):
        u = 0.08 + 0.2 * k
        for m in (1, -1):
            c.path(sh.place([(u * long, 0), ((u + 0.20) * long, m * wide * 0.32 * (1 - 0.22 * k))], at, angle), color="ink", width=0.3)


def three(c, at, angle, stalk, s, fill=DIP, width=0.6):
    """A leaf of three leaflets on a stalk."""
    d = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
    at = np.asarray(at, float)
    e = at + d * stalk
    c.path([at, e], color="ink", width=1.1)
    for m in (1, -1):
        leaflet(c, e, angle + m * 68, 0.9 * s, 0.62 * s, fill=fill, lop=-m * 0.22, width=width)
    f = e + d * 0.28 * s
    c.path([e, f], color="ink", width=1.0)
    leaflet(c, f, angle, s, 0.64 * s, fill=fill, width=width)


def bean_plant(c, x, y, tall, fill=DIP, stem=DIPS, leaves=3, seedleaves=True, roots=False, size=1.0, pair=True):
    """A young bean on the soil line y: two seed leaves, a pair of single leaves, then leaves of three leaflets one at a time."""
    if roots:
        line(c, (x, y), (x + 0.01, y - 0.14 * tall), (x - 0.01, y - 0.30 * tall), width=1.4)
        for k, (u, m) in enumerate(((0.05, 1), (0.08, -1), (0.13, 1), (0.17, -1), (0.21, 1))):
            line(c, (x, y - u * tall), (x + m * 0.08 * tall, y - (u + 0.03) * tall), (x + m * (0.16 - 0.02 * k) * tall, y - (u + 0.09) * tall), width=0.7)
    p = curve([(x, y), (x + 0.02 * tall, y + 0.33 * tall), (x - 0.02 * tall, y + 0.68 * tall), (x + 0.01 * tall, y + tall)], 100)
    at = lambda u: p[int(u * 99)]
    s0 = 0.30 * tall * size
    for k in range(leaves):
        u = 0.56 + 0.42 * k / max(leaves - 1, 1)
        m = 1 if k % 2 else -1
        three(c, at(u), 90 - m * (58 - 40 * (k == leaves - 1)), (0.24 - 0.05 * k) * tall * size, s0 * (1 - 0.22 * k), fill=fill)
    c.polygon(sh.tube(p, 0.035 * tall * np.linspace(1, 0.5, 100)), fill=stem, color="ink", width=0.6)
    if pair:
        for m in (1, -1):
            leaflet(c, at(0.36), 90 - m * 82, 0.30 * tall * size, 0.22 * tall * size, fill=fill)
    if seedleaves:
        for m in (1, -1):
            c.polygon(oval(*(at(0.15) + np.array([m * 0.055 * tall, 0.012 * tall])), 0.052 * tall, 0.026 * tall, angle=m * 28), fill=DIPS if fill == DIP else BROWNS, color="ink", width=0.6)
    return p


def pollen(c, x, y, r, fill=HAP):
    """A pollen grain with a large cell and a small one inside."""
    c.circle((x, y), r, fill=fill, color="ink", width=1.6)
    for a in (90, 210, 330):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.circle((x + d[0] * r, y + d[1] * r), 0.13 * r, fill="white", color="ink", width=0.7)
    c.circle((x - 0.30 * r, y + 0.22 * r), 0.22 * r, fill=HAPD, color=None)
    c.polygon(oval(x + 0.28 * r, y - 0.26 * r, 0.42 * r, 0.24 * r, 35), fill="white", color="ink", width=0.7)
    c.circle((x + 0.28 * r, y - 0.26 * r), 0.14 * r, fill=HAPD, color=None)


def embryo_sac(c, x, y, s, angle=0.0, width=0.9, nuclei=True):
    """The embryo sac of seven cells, s long; its opening end (egg and two companions) points in the direction `angle`."""
    q = lambda p: sh.place(np.asarray(p, float), (x, y), angle, s)
    c.polygon(q(sh.blob(0.5, 0.27, rough=0, n=60)), fill=HAPS, color="ink", width=width)
    for v in (0.10, -0.10):                                # the two companions
        c.polygon(q(oval(0.35, v * 1.05, 0.13, 0.065, -math.copysign(18, v))), fill="white", color="ink", width=0.6)
    c.polygon(q(oval(0.27, 0.0, 0.16, 0.075)), fill=HAP, color="ink", width=0.8)
    for u, v in ((-0.42, 0.0), (-0.345, 0.105), (-0.345, -0.105)):    # three cells at the far end
        c.polygon(q(oval(u, v, 0.062, 0.058)), fill="white", color="ink", width=0.6)
    if nuclei:
        for u, v, r in ((0.36, 0.105, 0.024), (0.36, -0.105, 0.024), (0.20, 0.0, 0.034), (-0.42, 0.0, 0.022), (-0.345, 0.105, 0.022), (-0.345, -0.105, 0.022), (-0.06, 0.036, 0.040), (-0.06, -0.046, 0.040)):
            c.circle(q([(u, v)])[0], r * s, fill=HAPD, color=None)
    return q


def bean_seed(c, x, y, s, angle=0.0, fill=DIPS, cut=False):
    """A dry bean, s long, with its dent upward; cut=True shows the young plant on one seed leaf."""
    p = sh.spline([(-0.5, 0.0), (-0.38, 0.22), (-0.16, 0.24), (0.0, 0.17), (0.16, 0.24), (0.38, 0.22), (0.5, 0.0), (0.32, -0.25), (0.0, -0.31), (-0.32, -0.25)], 8, closed=True)
    q = lambda v: sh.place(np.asarray(v, float), (x, y), angle, s)
    c.polygon(q(p), fill=fill, color="ink", width=1.6 if cut else 0.9)
    if not cut:
        c.path(q([(-0.05, 0.13), (0.05, 0.13)]), color="ink", width=1.1)
        return
    c.polygon(q(sh.tube(curve([(0.02, 0.07), (0.15, 0.13), (0.27, 0.10), (0.33, 0.0)], 30), 0.075 * np.linspace(1, 0.7, 30))), fill=DIP, color="ink", width=0.7)
    for a in (205, 238):
        leaflet(c, q([(0.02, 0.07)])[0], angle + a, 0.24 * s, 0.13 * s, veins=0, width=0.6)
