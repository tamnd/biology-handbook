"""Helpers shared by the figures of L1, Chapter 9, "Eaters and eaten".

A drawing is made in inches. Plants are green, animals that eat plants are in a light blue tint, and animals that eat
animals are in a brown tint. An animal is about one unit long in its own units and is placed with a point (x, y) and a
scale s; it looks to the right unless it is mirrored."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", CODE, "ladybird-meals", "extract")

LINE = 0.165                       # the distance of two lines of a label, in inches
GREEN = "plastid"
LEAF = tint("plastid", 0.72)
PLANTEATER = tint("water", 0.62)
HUNTER = tint("membrane", 0.50)
PALE = tint("membrane", 0.88)
GROUND = tint("muted", 0.78)
SEA = tint("water", 0.86)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def lead(c, *pts, width=0.6):
    """A thin line from a label to its thing."""
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=40):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def polar(x, y, r, deg):
    return np.array([x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))])


def sign(c, x, y, letter, r=0.10):
    """A letter of the volume in a small white disc: P, H or C."""
    c.circle((x, y), r, fill="white", color="ink", width=0.8)
    c.text((x, y), "\\strut " + letter)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06), box=None):
    """The axes of a plot in the units of the data, with names in words; box places them in a drawing."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    f = ph.Frame(c, xr, yr, box=box)
    b = box or (x0, y0, x1, y1)
    ox, oy = over[0] * (b[2] - b[0]), over[1] * (b[3] - b[1])
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels, grid=False, over=(ox, oy))
    if xname:
        c.text(((b[0] + b[2]) / 2, b[1]), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((b[0], b[3] + oy), yname, pos="above right", gap=2, color="mutedtext")
    return f


def dot_bar(c, x, y, err, cap, color="ink", r=2.2, hollow=False):
    """A mean as a dot with a bar of one standard error to both sides; all in inches."""
    if err > 0.02:
        c.segment((x, y - err), (x, y + err), color=color, width=1.0)
        for v in (y - err, y + err):
            c.segment((x - cap, v), (x + cap, v), color=color, width=1.0)
    c.point((x, y), color=color, r=r, hollow=hollow)


def meals(temperature):
    """The rows (offered, mean, standard error) of the adult ladybirds with the aphid Lipaphis erysimi."""
    with open(os.path.join(DATA, "ladybird-meals.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["aphid"] == "Lipaphis erysimi" and r["stage"] == "adult"
                and float(r["temperature_c"]) == temperature]
    return sorted((float(r["offered"]), float(r["eaten_mean"]), float(r["eaten_se"])) for r in rows)


# ------------------------------------------------------------------------------------------------ plants
LEAF_HALF = [(0.0, 0.0), (0.12, 0.13), (0.34, 0.235), (0.60, 0.20), (0.84, 0.09), (1.0, 0.0)]


def leaf_outline(wide=1.0, n=8):
    """A leaf one unit long from its stalk at (0, 0) to its tip at (1, 0)."""
    up = sh.spline(np.array(LEAF_HALF) * [1, wide], n)
    return np.vstack([up, (up * [1, -1])[::-1][1:-1]])


def leaf(c, x, y, s, angle=0.0, wide=1.0, fill=LEAF, holes=(), bite=None, width=0.8, veins=True, stalk=0.12):
    """A leaf with its stalk at (x, y). holes are (u, v, r) in units of the leaf; bite = (u, side, r) is a wide bite at the edge."""
    out = leaf_outline(wide)
    if bite:
        u, side, r = bite
        edge = np.interp(u, *np.array(LEAF_HALF).T) * wide * side
        out = bitten(out, (u, edge), r)
    p = at(out, x, y, s, angle)
    if stalk:
        c.segment((x, y), at([(-stalk, 0)], x, y, s, angle)[0], color=GREEN, width=width * 1.6)
    c.polygon(p, fill=fill, color=GREEN, width=width)
    inside = lambda q: sh.inside(out, np.asarray([q]))[0] and all(math.hypot(q[0] - a, q[1] - b) > r for a, b, r in holes)  # noqa: E731
    if veins:
        for a, b in [((0, 0), (0.93, 0))] + [((t, 0), (t + 0.16, m * 0.17 * wide)) for t in (0.2, 0.4, 0.6) for m in (-1, 1)]:
            ts = np.linspace(0, 1, 40)
            run = []
            for t in ts:
                q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
                if inside(q):
                    run.append(q)
                else:
                    if len(run) > 2:
                        c.path(at(run, x, y, s, angle), color=GREEN, width=width * 0.6)
                    run = []
            if len(run) > 2:
                c.path(at(run, x, y, s, angle), color=GREEN, width=width * 0.6)
    for u, v, r in holes:
        c.circle(at([(u, v)], x, y, s, angle)[0], r * s, fill="white", color=GREEN, width=width, n=30)


def bitten(out, middle, r, lobes=3):
    """The outline without the points in a scalloped disc round `middle`, with the edge of the bite put in."""
    out = np.asarray(out)
    m = np.array(middle)
    d = np.hypot(*(out - m).T)
    keep = d > r
    k0 = next(k for k in range(len(out)) if keep[k - 1] and not keep[k])
    out = np.roll(out, -k0, axis=0)
    keep = np.roll(keep, -k0)
    k1 = next(k for k in range(len(out)) if keep[k])
    a = m + r * (out[0] - m) / np.hypot(*(out[0] - m))
    b = m + r * (out[k1 - 1] - m) / np.hypot(*(out[k1 - 1] - m))
    t0, t1 = math.atan2(*(a - m)[::-1]), math.atan2(*(b - m)[::-1])
    mid = -m if np.hypot(*m) else np.array([0, -1.0])
    inner = np.array([0.0, -np.sign(m[1]) or -1.0]) if abs(m[1]) > 1e-9 else mid
    span = (t1 - t0) % (2 * math.pi)
    half = t0 + span / 2
    if np.dot([math.cos(half), math.sin(half)], inner) < 0:
        span -= 2 * math.pi
    t = np.linspace(0, 1, 31)
    ang = t0 + span * t
    rad = r * (1 + 0.10 * np.abs(np.sin(lobes * math.pi * t)))
    cut = m + np.stack([rad * np.cos(ang), rad * np.sin(ang)], axis=1)
    return np.vstack([cut, out[k1:]])


def grass(c, x, y, s, width=1.1):
    """A tuft of grass, s high."""
    for u, v, b in ((-0.30, 0.72, -0.10), (-0.12, 0.95, -0.02), (0.05, 1.0, 0.0), (0.22, 0.85, 0.06), (0.36, 0.60, 0.12)):
        c.spline(at([(u * 0.15, 0), (u * 0.45 - b * 0.2, v * 0.55), (u, v)], x, y, s), color=GREEN, width=width, cap="round")


def herb(c, x, y, s, flower=True, width=0.9):
    """A herb with broad leaves, s high."""
    c.spline(at([(0, 0), (0.03, 0.4), (0.0, 0.86)], x, y, s), color=GREEN, width=width * 1.5)
    for v, a, z in ((0.16, 20, 0.50), (0.24, 158, 0.50), (0.46, 25, 0.42), (0.54, 152, 0.42)):
        p = at([(0.02, v)], x, y, s)[0]
        leaf(c, *p, z * s, a, wide=1.1, width=width * 0.7, stalk=0, veins=False)
    if flower:
        p = at([(0.0, 0.90)], x, y, s)[0]
        for k in range(7):
            c.polygon(at(oval(0.085, 0, 0.055, 0.032, n=14), *p, s, 360 / 7 * k), fill="white", color=GREEN, width=0.6)
        c.circle(p, 0.04 * s, fill=tint("accent", 0.5), color=GREEN, width=0.5, n=16)


def flowers(c, pts, r=0.030):
    """Small trumpet flowers as dots in the accent."""
    for p in pts:
        c.circle(p, r, fill="accent", color=None, n=14)


def gilia(c, x, y, s, eaten=False, width=0.9):
    """Scarlet gilia: a rosette with one tall stalk, or with a cut stump and five new stalks."""
    for a in (8, 40, 90, 140, 172):
        c.spline([(x, y), polar(x, y, 0.10 * s, a), polar(x, y, 0.17 * s, a - 12 * (1 if a < 90 else -1))], color=GREEN, width=1.1, cap="round")

    def stalk(u, v, bend):
        line = sh.spline(at([(0, 0), (bend, 0.45 * v), (u, v)], x, y, s), n=10)
        c.path(line, color=GREEN, width=1.2)
        n = len(line)
        for k, t in enumerate((0.55, 0.66, 0.77, 0.88, 0.98)):
            i = min(int(t * (n - 1)), n - 1)
            m = -1 if k % 2 else 1
            q = line[i] + np.array([m * 0.055, 0.035]) * s * (0.8 if eaten else 1.0)
            c.segment(line[i], q, color=GREEN, width=0.7)
            flowers(c, [q], r=0.022 * s)
    if eaten:
        for u, v, b in ((-0.36, 0.52, -0.22), (-0.17, 0.66, -0.12), (0.17, 0.68, 0.12), (0.36, 0.54, 0.22), (0.0, 0.62, -0.03)):
            stalk(u, v, b)
        c.segment((x - 0.012, y), (x - 0.03 * s, y + 0.17 * s), color="ink", width=2.4)
    else:
        stalk(0.02, 1.0, -0.02)


def thorn_twig(c, x, y, s, angle=0.0, width=0.9):
    """A twig, s long, with pairs of long straight thorns and small leaves."""
    c.polygon(at(sh.tube(np.array([(0.0, 0.0), (0.5, 0.02), (1.0, 0.0)]), np.array([0.055, 0.045, 0.03])), x, y, s, angle), fill=HUNTER, color="ink", width=width * 0.7)
    for k, u in enumerate((0.16, 0.42, 0.68, 0.92)):
        for m in (-1, 1):
            c.polygon(at([(u - 0.02, 0.012 * m), (u + 0.10 + 0.02 * m, 0.27 * m), (u + 0.025, 0.012 * m)], x, y, s, angle), fill="white", color="ink", width=width * 0.7)
            q = at([(u - 0.04, 0.03 * m)], x, y, s, angle)[0]
            for a in (115, 85):
                leaf(c, *q, 0.13 * s, angle + a * m, width=0.5, stalk=0, veins=False)


def stump(c, x, y, s, shoots=3, width=1.0):
    """A cut stem with new shoots from its base, s high."""
    for u, v in ((-0.42, 0.80), (0.40, 0.88), (0.22, 0.55), (-0.24, 0.50))[:shoots]:
        line = sh.spline(at([(0, 0.02), (u * 0.75, v * 0.4), (u, v)], x, y, s), n=8)
        c.path(line, color=GREEN, width=1.3 * width)
        for t, m in ((0.45, 1), (0.68, -1), (1.0, 0)):
            p = line[int(t * (len(line) - 1))]
            leaf(c, *p, 0.24 * s, 90 - 55 * m - 8 * np.sign(u), width=0.6, stalk=0, veins=False)
    c.polygon(at([(-0.045, 0.0), (0.045, 0.0), (0.045, 0.40), (-0.045, 0.34)], x, y, s), fill=LEAF, color="ink", width=0.8 * width)
    c.polygon(at(oval(0, 0.372, 0.047, 0.026, n=20), x, y, s, 0), fill="white", color="ink", width=0.7 * width)


# ------------------------------------------------------------------------------------------------ insects and spiders
def caterpillar(c, pts, wide, stripes=9, width=0.8, fill=PLANTEATER, cut=None):
    """A striped caterpillar along the line pts, the head at the end."""
    line = sh.resample(sh.spline(np.asarray(pts, float), n=10), n=60)
    nrm = sh.normals(line)
    prof = wide * (0.72 + 0.28 * np.sin(np.linspace(0.25, 2.9, len(line)))) / 2
    side = -1 if nrm[len(nrm) // 2][1] > 0 else 1
    for k in list(range(8, 16, 3)) + list(range(28, 48, 5)):
        c.segment(line[k] + side * nrm[k] * prof[k] * 0.8, line[k] + side * nrm[k] * prof[k] * 1.45, color="ink", width=width * 1.8)
    up, lo = line + nrm * prof[:, None], line - nrm * prof[:, None]
    end = np.radians(np.linspace(20, 160, 9))
    d = line[0] - line[2]
    d = d / np.hypot(*d) * prof[0]
    cap = [line[0] - nrm[0] * prof[0] * np.cos(t) + d * np.sin(t) for t in end]
    c.polygon(np.vstack([up, lo[::-1], cap]), fill=fill, color="ink", width=width)
    for k in np.linspace(5, 53, stripes):
        k = int(round(k))
        c.polygon([up[k], up[k + 2], lo[k + 2], lo[k]], fill="ink", color=None)
    c.circle(line[-1], wide * 0.46, fill="ink", color="ink", width=width, n=24)
    return line, nrm, prof


def limb(c, pts, wide, fill, width=0.7):
    q = sh.spline(np.asarray(pts, float), n=6)
    c.polygon(sh.tube(q, np.linspace(wide[0], wide[1], len(q))), fill=fill, color="ink", width=width)


def mantis(c, x, y, s, mirror=False, angle=0.0, fill=LEAF, width=0.8):
    """A praying mantis from the side; (x, y) is on the twig under the middle of the body, s the length of the body."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    for a, b, d in (((-0.02, 0.24), (-0.18, 0.40), (-0.34, 0.0)), ((0.02, 0.26), (0.10, 0.36), (0.16, 0.0)), ((-0.02, 0.22), (-0.10, 0.30), (-0.14, 0.0)), ((0.03, 0.25), (0.20, 0.30), (0.34, 0.0))):
        c.path(p([a, b, d]), color=GREEN, width=width * 1.5)
    c.spline(p([(0.04, 0.32), (-0.20, 0.33), (-0.52, 0.22), (-0.66, 0.12), (-0.50, 0.10), (-0.22, 0.14), (0.02, 0.20)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(0.02, 0.31), (-0.26, 0.26), (-0.60, 0.135)]), color="ink", width=width * 0.6)
    limb(c, p([(0.0, 0.26), (0.16, 0.42), (0.28, 0.66)]), (0.11 * s, 0.075 * s), fill, width)
    for d in (0.05, 0.0):
        limb(c, p([(0.25 + d, 0.58), (0.36 + d, 0.47), (0.44 + d, 0.38)]), (0.05 * s, 0.045 * s), fill, width)
        limb(c, p([(0.43 + d, 0.36), (0.46 + d, 0.50), (0.51 + d, 0.67)]), (0.085 * s, 0.05 * s), fill, width)
        limb(c, p([(0.51 + d, 0.67), (0.53 + d, 0.55), (0.49 + d, 0.43)]), (0.035 * s, 0.015 * s), fill, width)
    c.polygon(p([(0.20, 0.80), (0.40, 0.76), (0.33, 0.64), (0.26, 0.66)]), fill=fill, color="ink", width=width)
    c.polygon(p(oval(0.385, 0.755, 0.036, 0.05, n=20)), fill="ink", color=None)
    for a in ((0.44, 1.02), (0.30, 1.06)):
        c.spline(p([(0.31, 0.78), (0.33 + 0.3 * (a[0] - 0.33), 0.92), a]), color="ink", width=width * 0.7)


def fly(c, x, y, s, angle=0.0, width=0.7):
    """A fly from above, head to the right."""
    def p(pts):
        return at(pts, x, y, s, angle)
    for a, b, d in ((0.12, 0.34, 0.44), (0.02, 0.05, 0.48), (-0.06, -0.24, 0.46)):
        for m in (-1, 1):
            c.path(p([(a, 0.08 * m), ((a + b) / 2 + 0.02, 0.32 * m), (b, d * m)]), color="ink", width=width)
    c.polygon(p(oval(-0.24, 0, 0.24, 0.15, n=24)), fill=PLANTEATER, color="ink", width=width)
    c.polygon(p(oval(0.06, 0, 0.16, 0.14, n=24)), fill=PLANTEATER, color="ink", width=width)
    c.circle(p([(0.27, 0)])[0], 0.11 * s, fill="ink", color=None, n=20)
    for m in (-1, 1):
        c.spline(p([(0.05, 0.07 * m), (-0.22, 0.36 * m), (-0.56, 0.36 * m), (-0.42, 0.12 * m)]), closed=True, fill="white", color="ink", width=width)


def aphid(c, x, y, s, angle=0.0, mirror=False, width=0.7, fill=PLANTEATER):
    """An aphid from the side; (x, y) is under its body, s its length."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    for a, b in ((0.26, 0.42), (0.08, 0.10), (-0.10, -0.26)):
        c.path(p([(a, 0.16), ((a + b) / 2 + 0.05, 0.20), (b, 0.0)]), color="ink", width=width)
    c.segment(*p([(0.42, 0.16), (0.38, 0.0)]), color="ink", width=width * 1.5)
    c.spline(p([(0.48, 0.22), (0.34, 0.33), (0.04, 0.48), (-0.30, 0.46), (-0.50, 0.26), (-0.32, 0.12), (0.05, 0.10), (0.40, 0.13)]), closed=True, fill=fill, color="ink", width=width)
    c.segment(*p([(-0.32, 0.44), (-0.48, 0.58)]), color="ink", width=width * 1.8)
    c.spline(p([(0.42, 0.28), (0.36, 0.52), (0.08, 0.64)]), color="ink", width=width * 0.8)
    c.circle(p([(0.40, 0.23)])[0], 0.03 * s, fill="ink", color=None, n=12)


def ladybird(c, x, y, s, angle=0.0, width=0.8):
    """A ladybird from above, head to the right, s long."""
    def p(pts):
        return at(pts, x, y, s, angle)
    for u, e in ((0.22, 0.14), (0.02, 0.0), (-0.18, -0.12)):
        for m in (-1, 1):
            c.path(p([(u, 0.30 * m), (u + e, 0.48 * m), (u + e * 1.8, 0.52 * m)]), color="ink", width=width * 1.2)
    c.polygon(p(oval(0.42, 0, 0.12, 0.17, n=24)), fill="ink", color=None)
    c.polygon(p(oval(-0.06, 0, 0.44, 0.40, n=36)), fill=tint("accent", 0.35), color="ink", width=width)
    c.segment(*p([(0.37, 0), (-0.50, 0)]), color="ink", width=width)
    for u, v in ((0.12, 0.20), (-0.14, 0.13), (-0.26, 0.24)):
        for m in (-1, 1):
            c.circle(p([(u, v * m)])[0], 0.062 * s, fill="ink", color=None, n=14)


def grasshopper(c, x, y, s, angle=0.0, mirror=False, width=0.8, fill=PLANTEATER):
    """A grasshopper from the side; (x, y) is under its body, s the length of the body."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    for a, b in ((0.30, 0.40), (0.16, 0.06)):
        c.path(p([(a, 0.17), ((a + b) / 2 + 0.06, 0.12), (b, 0.0)]), color="ink", width=width * 1.3)
    c.spline(p([(0.50, 0.30), (0.44, 0.42), (0.26, 0.40), (-0.10, 0.34), (-0.52, 0.24), (-0.50, 0.17), (-0.10, 0.13), (0.28, 0.14), (0.45, 0.17)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(0.20, 0.38), (-0.20, 0.38), (-0.62, 0.28), (-0.30, 0.24), (0.14, 0.26)]), closed=True, fill="white", color="ink", width=width * 0.8)
    c.spline(p([(0.32, 0.41), (0.28, 0.28), (0.33, 0.14)]), color="ink", width=width * 0.8)
    c.path(p([(-0.02, 0.18), (-0.36, 0.60)]), color="ink", width=width)
    c.polygon(p([(0.04, 0.15), (-0.04, 0.26), (-0.36, 0.62), (-0.33, 0.54), (-0.08, 0.13)]), fill=fill, color="ink", width=width)
    c.path(p([(-0.35, 0.60), (-0.52, 0.0), (-0.62, 0.0)]), color="ink", width=width * 1.6)
    c.circle(p([(0.42, 0.33)])[0], 0.034 * s, fill="ink", color=None, n=12)
    c.spline(p([(0.47, 0.40), (0.62, 0.58), (0.84, 0.62)]), color="ink", width=width * 0.8)


def spider(c, x, y, s, angle=0.0, glued=False, width=0.8):
    """A spider from above, head to the right, s the span of its legs; glued draws a band over its jaws."""
    def p(pts):
        return at(pts, x, y, s, angle)
    for a, b in ((55, 25), (25, 68), (-10, 112), (-45, 152)):
        for m in (-1, 1):
            k = polar(0, 0, 0.30, b)
            e = polar(0, 0, 0.52, {25: 14, 68: 60, 112: 118, 152: 160}[b])
            c.path(p([(0.04, 0.0), (k[0], (k[1] + 0.04) * m), (e[0], e[1] * m)]), color="ink", width=width * 1.5)
    c.polygon(p(oval(-0.22, 0, 0.21, 0.135, n=28)), fill=HUNTER, color="ink", width=width)
    c.polygon(p(oval(0.06, 0, 0.12, 0.095, n=24)), fill=HUNTER, color="ink", width=width)
    if glued:
        c.polygon(p([(0.14, -0.085), (0.23, -0.085), (0.23, 0.085), (0.14, 0.085)]), fill="accent", color="ink", width=width * 0.7)
    else:
        for m in (-1, 1):
            c.segment(*p([(0.17, 0.04 * m), (0.27, 0.025 * m)]), color="ink", width=width * 2)


# ------------------------------------------------------------------------------------------------ bird, snail, lizards
def bird(c, x, y, s, fill=HUNTER, mirror=False, angle=0.0, width=0.8):
    """A small songbird from the side; (x, y) is under its feet and s is its length."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    for u in (0.0, 0.08):
        c.segment(*p([(u, 0.12), (u + 0.02, 0.0)]), color="ink", width=width)
    c.polygon(p([(-0.20, 0.26), (-0.56, 0.20), (-0.54, 0.12), (-0.18, 0.15)]), fill=fill, color="ink", width=width)
    c.spline(p([(0.40, 0.44), (0.32, 0.55), (0.18, 0.54), (0.04, 0.42), (-0.18, 0.30), (-0.26, 0.20), (-0.08, 0.09), (0.12, 0.09), (0.28, 0.20), (0.34, 0.34)]), closed=True, fill=fill, color="ink", width=width)
    c.polygon(p([(0.375, 0.49), (0.52, 0.42), (0.385, 0.40)]), fill="ink", color=None)
    c.spline(p([(0.12, 0.34), (-0.04, 0.18), (-0.30, 0.17)]), color="ink", width=width)
    c.circle(p([(0.29, 0.465)])[0], 0.022 * s, fill="ink", color=None, n=12)


def snail(c, x, y, s, width=0.8, mirror=False, angle=0.0):
    """A land snail; (x, y) is under its middle, s the length of its foot."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    for u in (0.40, 0.48):
        c.segment(*p([(u, 0.16), (u + 0.09, 0.36)]), color="ink", width=width)
        c.circle(p([(u + 0.09, 0.36)])[0], 0.02 * s, fill="ink", color=None, n=10)
    c.spline(p([(-0.56, 0.0), (0.0, 0.0), (0.46, 0.0), (0.56, 0.10), (0.46, 0.20), (0.28, 0.14), (-0.10, 0.13)]), closed=True, fill=PLANTEATER, color="ink", width=width)
    c.polygon(p(oval(-0.05, 0.31, 0.27, 0.25, n=36)), fill=PALE, color="ink", width=width)
    t = np.linspace(0, 4.6 * math.pi, 80)
    r = 0.24 * (1 - t / (5.2 * math.pi))
    c.path(p(np.stack([-0.05 + r * np.cos(t - 0.9) * 1.03, 0.31 + r * np.sin(t - 0.9)], axis=1)), color="ink", width=width * 0.8)


def lizard(c, x, y, s, curled=False, fill=PLANTEATER, mirror=False, width=0.8, angle=0.0):
    """A lizard from the side on the ground; s is the length without the tail."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    if curled:
        t = np.linspace(0, 3.0 * math.pi, 50)
        r = 0.20 * (1 - t / (4.0 * math.pi))
        mid = np.array([-0.62, 0.43])
        spiral = mid + np.stack([r * np.sin(t) * -1, -r * np.cos(t)], axis=1)
        tail = np.vstack([[(-0.36, 0.17), (-0.48, 0.19)], spiral])
    else:
        tail = sh.spline(np.array([(-0.36, 0.17), (-0.70, 0.08), (-1.05, 0.10), (-1.35, 0.04)]), n=8)
    for a, k, b in ((-0.26, (-0.38, 0.10), (-0.28, 0.0)), (0.12, (0.05, 0.09), (0.16, 0.0))):
        c.path(p([(a, 0.16), k, b, (b[0] + 0.09, 0.0)]), color="ink", width=width * 2.6)
    c.polygon(sh.tube(p(tail), np.linspace(0.12, 0.02, len(tail)) * s), fill=fill, color="ink", width=width)
    c.spline(p([(0.52, 0.25), (0.42, 0.34), (0.26, 0.33), (0.0, 0.29), (-0.30, 0.24), (-0.40, 0.17), (-0.26, 0.12), (0.05, 0.12), (0.26, 0.18), (0.48, 0.20)]), closed=True, fill=fill, color="ink", width=width)
    c.circle(p([(0.40, 0.285)])[0], 0.022 * s, fill="ink", color=None, n=12)
    c.segment(*p([(0.52, 0.235), (0.40, 0.225)]), color="ink", width=width * 0.7)


def clock(c, x, y, r):
    c.circle((x, y), r, fill="white", color="ink", width=0.9)
    for a in range(0, 360, 30):
        c.segment(polar(x, y, 0.84 * r, a), polar(x, y, 0.97 * r, a), color="ink", width=0.7)
    c.segment((x, y), polar(x, y, 0.55 * r, 30), color="ink", width=1.3)
    c.segment((x, y), polar(x, y, 0.78 * r, 90), color="ink", width=1.0)


def island(c, x, y, half, high=0.10):
    """A low island with its waterline at y."""
    c.spline([(x - half, y), (x - 0.8 * half, y + 0.6 * high), (x - 0.4 * half, y + high), (x + 0.4 * half, y + high), (x + 0.8 * half, y + 0.6 * high), (x + half, y)], closed=True, fill=GROUND, color="ink", width=0.8)
