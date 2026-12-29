"""Helpers shared by the figures of P1, Chapter 3, "Few tissues build every organ". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
MAIN = 2
GREY = tint("ink", 0.42)
SKIN = tint("ink", 0.72)
SKIN_LINE = tint("ink", 0.25)
GROUND = tint("plastid", 0.86)
GROUND_LINE = tint("plastid", 0.35)
GREEN = tint("plastid", 0.62)
STRAND = tint("plastid", 0.30)
XYLEM = tint("series1", 0.45)
XYLEM_LINE = "series1"
PHLOEM = tint("series2", 0.62)
PHLOEM_LINE = "series2"
HARD = tint("ink", 0.62)
WATER = tint("series1", 0.86)
SAP = tint("series2", 0.88)
AIR = "white"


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


def box(x0, y0, x1, y1):
    return np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float)


# ------------------------------------------------------------------------------------------------ nets of cells
def cut(poly, m, n):
    """The part of a convex polygon on the side of the line through m that n does not point to."""
    out = []
    v = (poly - m) @ n
    for i in range(len(poly)):
        a, b, va, vb = poly[i - 1], poly[i], v[i - 1], v[i]
        if (va <= 0) != (vb <= 0):
            out.append(a + (b - a) * va / (va - vb))
        if vb <= 0:
            out.append(b)
    return np.array(out).reshape(-1, 2)


def grid(region, d, *key, jitter=0.16, holes=(), edge=0.0):
    """Points of an uneven six-sided grid with the step d in the outline, not nearer than edge to it."""
    rs = sh.rng("p1-03", *key)
    region = np.asarray(region, float)
    x0, x1, y0, y1 = sh.box(region)
    h = d * math.sqrt(3) / 2
    pts = [((i + 0.5 * (j % 2)) * d, j * h) for j in range(int((y1 - y0) / h) + 2) for i in range(int((x1 - x0) / d) + 2)]
    p = np.array(pts) + (x0, y0) + rs.uniform(-jitter, jitter, (len(pts), 2)) * d
    ok = sh.inside(region, p)
    for q in holes:
        ok &= ~sh.inside(q, p)
    p = p[ok]
    if edge:
        r = sh.resample(region, step=d / 4, closed=True)
        p = p[np.array([np.hypot(*(r - q).T).min() > edge for q in p], bool)] if len(p) else p
    return p


def voronoi(pts, wall=0.0, reach=1.1, rounds=None):
    """The cell round each point as a polygon, with half of the wall taken off on each side. A cell at the rim is as large as reach times its next neighbour allows."""
    pts = np.asarray(pts, float)
    out = []
    for i, p in enumerate(pts):
        d = np.hypot(*(pts - p).T)
        near = np.argsort(d)[1:19]
        r = reach * np.median(d[near[:3]]) * 0.55 if len(near) else 1.0
        q = sh.blob(r, r, 0, n=16) + p
        for k in near:
            n = (pts[k] - p) / d[k]
            q = cut(q, p + n * (d[k] - wall) / 2, n)
            if len(q) < 3:
                break
        if len(q) >= 3:
            out.append(q)
    return out


def soft(poly, k=0.25, times=2):
    """A polygon with its corners cut: k = 0.5 gives the roundest cell."""
    p = np.asarray(poly, float)
    for _ in range(times):
        a, b = p, np.roll(p, -1, axis=0)
        p = np.stack([a + k * (b - a), b - k * (b - a)], axis=1).reshape(-1, 2)
        k = 0.25
    return p


def grow(poly, s):
    m = np.mean(poly, axis=0)
    return m + (np.asarray(poly) - m) * s


def tissue(c, region, d, *key, wall=0.0, fill=GROUND, color=GROUND_LINE, width=0.5, k=0.25, jitter=0.16, holes=(), edge=0.0, reach=1.1, clip=None):
    """A net of cells in the outline. Gives the outlines of the cells."""
    q = [soft(p, k) for p in voronoi(grid(region, d, *key, jitter=jitter, holes=holes, edge=edge), wall, reach)]
    c.shapes(q, color=color, width=width, fill=fill, layer=MAIN, clip=clip)
    return q


def row(c, line_, d, thick, *key, fill=SKIN, color=SKIN_LINE, width=0.5, gap=0.006, uneven=0.12):
    """One row of brick-like cells along a line, on its right side when it is walked."""
    rs = sh.rng("p1-03-row", *key)
    p = sh.resample(line_, step=d / 10)
    n = sh.normals(p)
    total = len(p) - 1
    m = max(1, int(round(total / 10)))
    ends = np.linspace(0, total, m + 1)
    ends[1:-1] += rs.uniform(-uneven, uneven, m - 1) * 10
    out = []
    for a, b in zip(ends[:-1], ends[1:], strict=True):
        i = np.arange(int(round(a)), int(round(b)) + 1)
        lo, hi = p[i] + n[i] * gap, p[i] + n[i] * (thick - gap)
        lo[0], lo[-1] = lo[0] + (lo[1] - lo[0]) * 0.25, lo[-1] + (lo[-2] - lo[-1]) * 0.25
        hi[0], hi[-1] = hi[0] + (hi[1] - hi[0]) * 0.25, hi[-1] + (hi[-2] - hi[-1]) * 0.25
        out.append(np.vstack([lo, hi[::-1]]))
    for q in out:
        c.polygon(q, fill=fill, color=color, width=width)
    return out


# ------------------------------------------------------------------------------------------------ small signs, about s high or wide
def bundle(c, x, y, s, angle=90.0, sheath=False, width=0.5):
    """A bundle as a sign: an oval of the length s, the phloem half towards the direction `angle` (degrees), and the xylem half with three round pipes."""
    at = lambda v: sh.place(v, (x, y), angle, s)
    t = np.radians(np.linspace(-90, 90, 19))
    out = np.stack([0.5 * np.cos(t), 0.40 * np.sin(t)], axis=1)
    if sheath:
        c.polygon(at(oval(0, 0, 0.60, 0.50)), fill=HARD, color=None)
    c.polygon(at(out), fill=PHLOEM, color=PHLOEM_LINE, width=width)
    c.polygon(at(out * [-1, 1]), fill=tint("series1", 0.72), color=XYLEM_LINE, width=width)
    c.shapes([at(oval(-0.18, m, 0.095)) for m in (-0.2, 0.0, 0.2)], fill="white", color=XYLEM_LINE, width=width, layer=MAIN)


def nucleus(c, x, y, a, b=0.0, color="ink"):
    c.polygon(oval(x, y, a, b or a, n=24), fill=tint("ink", 0.62), color=color, width=0.6)
    c.circle((x + a * 0.2, y), min(a, b or a) * 0.3, fill="ink", color=None)


def around(x, y, r, t):
    """The point at the distance r from (x, y) in the direction t (degrees)."""
    return np.array([x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))])


def stalk(c, x, y, r, width=1.3, inside=True):
    """A cut celery stalk as a bow with nine ribs, hollow side up. (x, y) is the middle of the round of the ribs, and r its radius."""
    rim = lambda t: r * (1 + 0.044 * math.cos(math.radians((t - 198) / 18 * 360)))
    out = [around(x, y, rim(t), t) for t in np.linspace(189, 351, 163)]
    inn = [around(x, y, r * (0.686 - 0.235 * math.sin(math.radians(t - 180)) ** 2), t) for t in np.linspace(351, 189, 60)]
    c.spline(np.vstack([out[::3], [around(x, y, 0.88 * r, 354.5)], inn[::4], [around(x, y, 0.88 * r, 185.5)]]), closed=True, fill=GROUND, color=SKIN_LINE, width=width)
    for t in np.linspace(198, 342, 9):
        if inside:
            c.polygon(sh.place(oval(0, 0, 0.031 * r, 0.057 * r), around(x, y, rim(t) - 0.051 * r, t), t), fill="white", color=STRAND, width=0.8)
            bundle(c, *around(x, y, 0.80 * r, t), 0.132 * r, angle=t)
        else:
            c.circle(around(x, y, 0.80 * r, t), 0.055 * r, fill=GREY, color=None)


def stone(c, x, y, r, key="stone", layers=7):
    """One stone cell: a wall of many layers, a tiny hole and canals."""
    q = sh.blob(r, r * 0.92, 0.05, rs=sh.rng("p1-03", key), n=24)
    c.polygon(q + (x, y), fill=HARD, color="ink", width=0.9)
    for s in np.linspace(0.88, 0.30, layers):
        c.polygon(q * s + (x, y), color=tint("ink", 0.30), width=0.35)
    for k in range(0, 24, 4):
        c.path([(x, y), q[k] * 0.93 + (x, y)], color="ink", width=0.55)
    c.polygon(oval(x, y, 0.10 * r, 0.08 * r, n=14), fill="white", color="ink", width=0.6)


def sieve(c, x, y0, y1, plates, half, width=1.2, wall=PHLOEM_LINE, tilt=0.10):
    """A sieve tube from y0 to y1 with oblique end walls at the heights `plates`."""
    c.polygon(box(x - half, y0, x + half, y1), fill=SAP, color=None)
    for m in (-1, 1):
        c.segment((x + m * half, y0), (x + m * half, y1), color=wall, width=width)
    for y in plates:
        a, b = np.array([x - half, y - tilt]), np.array([x + half, y + tilt])
        u = np.linspace(0, 1, 12)
        for k in range(0, 11, 2):
            c.segment(a + (b - a) * u[k], a + (b - a) * u[k + 1], color=wall, width=2.2 * width)
