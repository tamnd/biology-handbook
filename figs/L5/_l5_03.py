"""Helpers shared by the figures of L5, Chapter 3, "Drawing and photographs". One unit of a drawing is one inch on the page.

A leaf stands in its own box, one unit long, with its foot at (0, 0) and its tip at (0, 1). `put` moves, turns and scales it. The weed is
Bidens pilosa: leaves in pairs, three toothed leaflets, heads with a few white rays, dark narrow fruits with two barbed points.
"""

import numpy as np

from _l5_05 import closed, curve_leaf, head, line, mirror, oval, put, say, w  # noqa: F401
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
LEAF = tint("ink", 0.72)
UNDER = tint("ink", 0.88)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)

HIBISCUS = [(0, 0.03), (0.04, 0.13), (0.14, 0.24), (0.33, 0.30), (0.55, 0.245), (0.75, 0.145), (0.90, 0.055), (1.0, 0.0)]
LEAFLET = [(0, 0.02), (0.07, 0.12), (0.20, 0.205), (0.36, 0.225), (0.56, 0.175), (0.78, 0.09), (0.92, 0.03), (1.0, 0.0)]


def half(profile):
    p = sh.spline(profile, 10)
    return lambda t: np.interp(t, p[:, 0], p[:, 1])


def edge(profile, t0=0.0, t1=0.0, teeth=0, size=0.03):
    """The right edge of a leaf from its foot to its tip, with teeth that point to the tip between t0 and t1."""
    f = half(profile)
    out = [(f(t), t) for t in np.linspace(0, t0 if teeth else 1, 14)]
    if teeth:
        cut = np.linspace(t0, t1, teeth + 1)
        for a, b in zip(cut[:-1], cut[1:], strict=True):
            for u in (0.35, 0.7):
                t = a + (b - a) * u
                out.append((f(t) + size * (0.35 + 0.65 * u), t))
            t = a + (b - a) * 0.95
            out += [(f(t) + size, t + 0.012), (f(b), b)]
        out += [(f(t), t) for t in np.linspace(t1, 1, 6)[1:]]
    return np.array(out, float)


def whole(right):
    return np.vstack([right, (right * [-1, 1])[::-1][1:-1]])


def side_veins(c, q, profile, ts, k=1.0, color="ink", rise=0.16, wide=0.5):
    f = half(profile)
    for t in ts:
        for m in (1, -1):
            e = min(t + rise, 0.97)
            r = f(e) * 0.88
            c.spline([tuple(p) for p in q(np.array([(0, t), (m * r * 0.55, t + rise * 0.42), (m * r, e)]))], color=color, width=wide * k, cap="round")


def hibiscus(c, q, k=1.0, teeth=True, veins=True, fill="white", color="ink", width=1.0, stalk=True):
    """A hibiscus leaf: widest at one third, no teeth on the lowest part, three strong veins from the foot."""
    if stalk:
        c.path(q([(0, -0.22), (0, 0.0)]), color=color, width=1.7 * k)
    p = whole(edge(HIBISCUS, 0.34, 0.95, 8 if teeth else 0, 0.026))
    c.polygon(q(p), fill=fill, color=color, width=width * k)
    if veins:
        c.path(q([(0, 0), (0, 0.985)]), color=color, width=1.0 * k)
        for m in (1, -1):
            c.spline([tuple(a) for a in q([(0, 0), (m * 0.13, 0.17), (m * 0.205, 0.36), (m * 0.20, 0.50)])], color=color, width=0.9 * k)
        side_veins(c, q, HIBISCUS, (0.32, 0.46, 0.60, 0.74), k, color, 0.15)


def leaflet(c, q, k=1.0, fill=LEAF, detail=True, under=False):
    p = whole(edge(LEAFLET, 0.14, 0.93, 9 if detail else 6, 0.028))
    c.polygon(q(p), fill=fill, color="ink", width=0.8 * k)
    c.path(q([(0, 0), (0, 0.97)]), color="ink", width=(1.5 if under else 0.7) * k)
    if detail:
        side_veins(c, q, LEAFLET, (0.12, 0.26, 0.40, 0.54, 0.68), k, "ink", 0.13, 0.9 if under else 0.45)


def bleaf(c, at, s, angle=0.0, k=1.0, fill=LEAF, detail=True, under=False):
    """One leaf of the weed: a stalk, two side leaflets and a larger one at the end. s is the length of the whole leaf."""
    q = put(at[0], at[1], s, angle)
    c.path(q([(0, 0), (0, 0.42)]), color="ink", width=1.3 * k)
    for m in (1, -1):
        r = lambda pts, m=m: q(sh.place(pts, (0, 0.33), -58 * m, 0.46))
        leaflet(c, r, k, fill, detail, under)
    leaflet(c, lambda pts: q(sh.place(pts, (0, 0.40), 0, 0.60)), k, fill, detail, under)


def ray(a, b, wide):
    """A broad ray with three small teeth at its end."""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    n = np.array([-d[1], d[0]]) / np.hypot(*d) * wide / 2
    pts = [(0, -0.35), (0.3, -0.85), (0.65, -1.0), (0.93, -0.72), (0.97, -0.36), (0.93, -0.30), (1.0, 0.0), (0.93, 0.30), (0.97, 0.36), (0.93, 0.72), (0.65, 1.0), (0.3, 0.85), (0, 0.35)]
    return np.array([a + d * u + n * v for u, v in pts])


def head_front(c, x, y, r, k=1.0, rays=5):
    """A flower head from the front: five white rays round a disc of small flowers."""
    for i in range(rays):
        t = np.pi / 2 + 2 * np.pi * i / rays
        u = np.array([np.cos(t), np.sin(t)])
        c.polygon(ray(u * r * 0.26 + [x, y], u * r + [x, y], r * 0.62), fill="white", color="ink", width=0.9 * k)
        for s in (0.10, -0.10):
            n = np.array([-u[1], u[0]])
            c.path([tuple(u * r * 0.45 + n * r * s + [x, y]), tuple(u * r * 0.86 + n * r * s * 1.3 + [x, y])], color="muted", width=0.5 * k)
    c.polygon(oval(x, y, r * 0.36), fill=SHADE, color="ink", width=0.9 * k)
    m = 26
    for i in range(m):
        a, e = 2.399963 * i, r * 0.31 * np.sqrt((i + 0.5) / m)
        c.circle((x + e * np.cos(a), y + e * np.sin(a)), r * 0.036, fill="accent", color=None)


def head_side(c, x, y, r, k=1.0, stalk=0.8, angle=0.0):
    """A flower head from the side: a green cup on a stalk, a low dome, white rays held out."""
    q = put(x, y, r, angle)
    c.path(q([(0, -0.40), (0, -0.40 - stalk)]), color="ink", width=1.5 * k)
    for m in (1, -1):
        c.polygon(q(closed((0.24 * m, 0.10), (0.55 * m, 0.26), (0.95 * m, 0.24), (1.0 * m, 0.14), (0.60 * m, 0.02), (0.26 * m, -0.02), n=6)), fill="white", color="ink", width=0.9 * k)
    c.polygon(q(closed((-0.30, 0.06), (-0.24, 0.26), (0, 0.33), (0.24, 0.26), (0.30, 0.06), n=6)), fill=SHADE, color="ink", width=0.8 * k)
    for i in range(7):
        a = -0.24 + 0.08 * i
        c.path(q([(a, 0.12), (a * 1.05, 0.30 - 0.9 * a * a)]), color="accent", width=1.1 * k)
    c.polygon(q(closed((-0.30, 0.10), (-0.32, -0.14), (-0.14, -0.38), (0, -0.42), (0.14, -0.38), (0.32, -0.14), (0.30, 0.10), (0, 0.04), n=6)), fill=LEAF, color="ink", width=0.9 * k)
    for a in (-0.16, 0.0, 0.16):
        c.path(q([(a * 0.6, -0.37), (a, 0.03)]), color="ink", width=0.6 * k)


def fruit(c, at, s, angle=0.0, k=1.0):
    """One dark narrow fruit with two barbed points, s long."""
    q = put(at[0], at[1], s, angle)
    c.polygon(q(closed((-0.03, 0.0), (-0.065, 0.32), (-0.045, 0.70), (0, 0.73), (0.045, 0.70), (0.065, 0.32), (0.03, 0.0), n=5)), fill=DARK, color="ink", width=0.8 * k)
    for m in (1, -1):
        a, b = np.array([0.03 * m, 0.70]), np.array([0.13 * m, 1.0])
        c.path(q([a, b]), color="ink", width=1.3 * k)
        d = (b - a) / np.hypot(*(b - a))
        n = np.array([-d[1], d[0]])
        for u in (0.45, 0.70, 0.94):
            for g in (1, -1):
                p = a + (b - a) * u
                c.path(q([p, p - d * 0.05 + n * 0.032 * g]), color="ink", width=0.9 * k)


def burr(c, x, y, r, k=1.0, n=11):
    """An old head: the fruits stand out like needles."""
    for i in range(n):
        a = -115 + 230 * i / (n - 1)
        t = np.deg2rad(90 - a)
        u = np.array([np.cos(t), np.sin(t)])
        c.path([(x, y), tuple(np.array([x, y]) + u * r)], color="ink", width=1.5 * k)
        for g in (0.22, -0.22):
            v = np.array([np.cos(t + g), np.sin(t + g)])
            c.path([tuple(np.array([x, y]) + u * r), tuple(np.array([x, y]) + v * r * 1.28)], color="ink", width=0.6 * k)


def weed(c, x, y, s, k=1.0, fill=LEAF, detail=False, burrs=True):
    """The whole weed, s high, with its foot at (x, y). The leaves stand in pairs."""
    q = put(x, y, s)
    p = lambda a, b: tuple(q([(a, b)])[0])
    line(c, p(0, 0), p(0.01, 0.30), p(-0.005, 0.62), p(0.0, 0.88), width=2.2 * k)
    for m, top in ((1, 0.80), (-1, 0.72)):
        line(c, p(0.0, 0.60), p(0.09 * m, 0.70), p(0.17 * m, top), width=1.4 * k)
    for i, (h, long, a) in enumerate(((0.17, 0.30, 74), (0.38, 0.32, 66), (0.60, 0.22, 78))):
        for m in (1, -1):
            bleaf(c, p(0, h), s * long, -a * m, 0.6 * k if not detail else k, fill, detail)
    head_front(c, *p(0.0, 0.93), s * 0.085, 0.7 * k)
    head_side(c, *p(0.18, 0.84), s * 0.075, 0.7 * k, stalk=0.3, angle=-10)
    if burrs:
        burr(c, *p(-0.175, 0.725), s * 0.062, 0.6 * k)
    else:
        head_side(c, *p(-0.18, 0.76), s * 0.07, 0.7 * k, stalk=0.3, angle=12)
    for g in (-0.05, 0.0, 0.045):
        line(c, p(0, 0.0), p(g * 0.6, -0.025), p(g, -0.045), width=0.8 * k)


def ruler(c, x0, y0, long, wide=0.12, marks=6, up=True, k=1.0):
    """A ruler with its lower left corner at (x0, y0), along y or along x."""
    x1, y1 = (x0 + wide, y0 + long) if up else (x0 + long, y0 + wide)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=0.9 * k)
    for i in range(1, 2 * marks):
        t = long * i / (2 * marks)
        e = wide * (0.62 if i % 2 == 0 else 0.38)
        c.segment(*(((x0, y0 + t), (x0 + e, y0 + t)) if up else ((x0 + t, y0), (x0 + t, y0 + e))), color="ink", width=0.8 * k)


def maple(c, q, k=1.0):
    """A winged fruit of a maple, one unit long: the seed end at the left and one stiff front edge."""
    wing = closed((0.10, 0.075), (0.38, 0.115), (0.70, 0.145), (0.92, 0.11), (1.0, 0.0), (0.93, -0.12), (0.72, -0.165), (0.46, -0.10), (0.26, -0.055), (0.12, -0.075), n=8)
    c.polygon(q(wing), fill=UNDER, color="ink", width=1.0 * k)
    for i, (a, b) in enumerate((((0.40, 0.095), (0.62, -0.125)), ((0.52, 0.11), (0.80, -0.135)), ((0.64, 0.12), (0.93, -0.085)), ((0.76, 0.12), (0.975, 0.0)), ((0.28, 0.085), (0.44, -0.075)))):
        m = ((a[0] + b[0]) / 2 + 0.03, (a[1] + b[1]) / 2 + 0.035)
        c.spline([tuple(x) for x in q([(0.18, 0.04), a, m, b])][1:], color="ink", width=0.5 * k)
    c.spline([tuple(x) for x in q([(0.12, 0.05), (0.38, 0.095), (0.70, 0.125), (0.90, 0.09)])], color="ink", width=1.7 * k)
    c.polygon(q(closed((0.0, 0.0), (0.05, 0.085), (0.15, 0.09), (0.235, 0.02), (0.19, -0.075), (0.07, -0.08), n=8)), fill=GREY, color="ink", width=1.0 * k)


def bar(c, x0, y, long, k=1.0, color="ink"):
    c.segment((x0, y), (x0 + long, y), color=color, width=2.2 * k)
    for x in (x0, x0 + long):
        c.segment((x, y - 0.045), (x, y + 0.045), color=color, width=1.4 * k)


def page(c, x0, y0, x1, y1, rings=True):
    c.polygon([(x0 + 0.05, y0 - 0.05), (x1 + 0.05, y0 - 0.05), (x1 + 0.05, y1 - 0.05), (x0 + 0.05, y1 - 0.05)], fill=FAINT, color="muted", width=0.7)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=1.1)
    if rings:
        for x in np.linspace(x0 + 0.14, x1 - 0.14, int((x1 - x0) / 0.14)):
            c.path([(x, y1 - 0.05), (x, y1 + 0.06)], color="ink", width=1.3)


def frame(c, x0, y0, x1, y1, fill="white"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=1.3)


def soft(c, pts, x, y, s, angle=0.0, k0=0.80, k1=0.96, grow=1.5, n=7, ink="ink"):
    """A shape without an edge: the same outline again and again, from wide and dim to small and strong."""
    for g, k in zip(np.linspace(grow, 0.75, n), np.linspace(k0, k1, n), strict=True):
        c.polygon(put(x, y, s * g, angle)(np.asarray(pts, float)), fill=tint(ink, k), color=None)
