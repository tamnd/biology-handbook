"""Helpers shared by the figures of L5, Chapter 8, "Insects and other small animals". One unit of a drawing is one inch on the page.

An insect from above is drawn in its own box, about one unit long, with its head at the top; an animal of the soil has its head at the
right. `put` moves, turns and scales it. `hot` names the parts that a figure shows in the accent, because they are the mark of the group.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
LIGHT = tint("ink", 0.80)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)
CLEAR = tint("muted", 0.93)
SOIL = tint("ink", 0.72)
CLAY = tint("accent", 0.62)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def mirror(half, n=8):
    """A closed outline from its right half, given from the top to the bottom, both on the line x = 0."""
    p = sh.spline(half, n)
    return np.vstack([p, (p * [-1, 1])[::-1][1:-1]])


def lead(c, *pts):
    c.path(list(pts), color="ink", width=0.6)


def curve(pts, n=80):
    """A smooth line through the points with n equal steps."""
    p = sh.spline(list(pts), 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def band(outline, y0, y1, n=14):
    """The part of a mirrored outline between the heights y1 (top) and y0, a little curved, so that it lies on the body."""
    p = np.asarray(outline, float)
    r = p[p[:, 0] >= 0]
    r = r[np.argsort(r[:, 1])]
    half = lambda y: float(np.interp(y, r[:, 1], r[:, 0]))
    ys = np.linspace(y1, y0, n)
    right = np.array([(half(y) * 0.985, y) for y in ys])
    dip = 0.018
    low = np.array([(half(y0) * 0.985 * t, y0 - dip * (1 - t * t)) for t in np.linspace(1, -1, n)])
    top = np.array([(half(y1) * 0.985 * t, y1 - dip * (1 - t * t)) for t in np.linspace(-1, 1, n)])
    return np.vstack([right, low, right[::-1] * [-1, 1], top])


def blade(c, q, base, tip, wide, m, k=1.0, fill=CLEAR, veins=2):
    """A clear wing from its base to its tip, on the side m."""
    a, b = np.array(base, float), np.array(tip, float)
    t = np.linspace(0, 1, 36)
    mid = a + (b - a) * t[:, None]
    p = sh.tube(mid, 0.035 + wide * np.sin(np.pi * np.clip(t, 0, 1) ** 1.35 * 0.93) ** 0.85)
    c.polygon(q(p * [m, 1]), fill=fill, color="ink", width=0.8 * k)
    n = np.array([-(b - a)[1], (b - a)[0]]) / np.hypot(*(b - a))
    for e in (0.22, -0.16)[:veins]:
        line(c, *q(np.array([a, a + (b - a) * 0.5 + n * e * wide, a + (b - a) * 0.88 + n * e * wide * 0.7]) * [m, 1]), width=0.45 * k)


# ------------------------------------------------------------------------------------------------ animals of the soil, head at the right
CUTS = [0.345, 0.255, 0.170, 0.085, 0.0, -0.085, -0.165, -0.240, -0.285, -0.325, -0.362, -0.396, -0.428]  # the front edges of the plates; 7 of the body, 5 of the tail
SPLIT = 4  # the front half ends after the fourth of the seven body plates


def _half(u):
    return 0.232 * max(0.0, 1 - abs((u + 0.02) / 0.50) ** 2.5) ** 0.5


def _plate(u0, u1, q):
    """The outline of one plate from its front edge u0 to its rear edge u1, with corners that point back."""
    t = np.linspace(-1, 1, 15)
    a, b = _half(u0), _half(u1)
    front = [(u0 + 0.012 * (1 - v * v), a * v) for v in t]
    rear = [(u1 - 0.030 * v * v, b * v * (1.03 if abs(v) == 1 else 1)) for v in t[::-1]]
    return q(np.array(front + rear))


def woodlouse(c, x, y, s, front=GREY, back=GREY, edge="white", width=0.6, legs=True, limb="ink", angle=0.0, flip=False, dash="solid"):
    """From above with the head to the right: a head, seven body plates each with a pair of legs, five short tail plates. front or back = None
    leaves that half out."""
    q = put(x, y, s, angle, flip)
    if legs:
        for k in range(7):
            if (front if k < SPLIT else back) is None:
                continue
            u = (CUTS[k] + CUTS[k + 1]) / 2
            lean = 0.075 - 0.03 * k
            v = _half(u)
            for m in (1, -1):
                line(c, *q([(u, m * v * 0.9), (u + lean * 0.5, m * (v + 0.035)), (u + lean, m * (v + 0.055)), (u + lean * 1.25, m * (v + 0.085))]), color=limb, width=max(0.6, 1.0 * s))
    if front is not None:
        for m in (1, -1):
            line(c, *q([(0.42, m * 0.06), (0.47, m * 0.15), (0.55, m * 0.17), (0.62, m * 0.25)]), color=limb, width=max(0.7, 1.4 * s))
    if back is not None:
        for m in (1, -1):
            c.polygon(q([(-0.43, m * 0.035), (-0.44, m * 0.085), (-0.545, m * 0.062), (-0.535, m * 0.045)]), fill=back, color=edge if edge != "white" else back, width=width, dash=dash)
    for k in range(len(CUTS) - 2, -1, -1):
        f = front if k < SPLIT else back
        if f is None:
            continue
        c.polygon(_plate(CUTS[k], CUTS[k + 1] - 0.012, q), fill=f, color=edge, width=width, dash=dash)
    if back is not None:
        c.polygon(q([(-0.425, 0.06), (-0.50, 0.0), (-0.425, -0.06)]), fill=back, color=edge, width=width, dash=dash)
    if front is not None:
        c.polygon(q([(0.335, 0.150), (0.375, 0.152), (0.435, 0.095), (0.455, 0.0), (0.435, -0.095), (0.375, -0.152), (0.335, -0.150), (0.347, 0.0)]), fill=front, color=edge, width=width, dash=dash)
        for m in (1, -1):
            c.polygon(sh.place(sh.blob(0.017, 0.026, 0, n=20), q([(0.385, m * 0.115)])[0], angle, s), fill="muted" if front == "white" else "ink", color=None)



def centipede(c, x, y, s, color=GREY, n=15, wide=0.05, angle=0.0, limb="ink"):
    """From above with the head to the right: one pair of legs on each of n rings. The last pair points back."""
    q = put(x, y, s, angle)
    us = np.linspace(0.36, -0.42, n)
    d = us[0] - us[1]
    for k, u in enumerate(us):
        for m in (1, -1):
            r = 0.105 + 0.03 * k / n
            a = [(u, m * wide * 0.8), (u - 0.015 - 0.02 * k / n, m * (wide + r * 0.6)), (u - 0.05 - 0.05 * k / n, m * (wide + r))]
            if k == n - 1:
                a = [(u, m * wide * 0.7), (u - 0.09, m * 0.075), (u - 0.19, m * 0.13)]
            line(c, *q(a), color=limb, width=max(0.7, 1.3 * s))
    for m in (1, -1):
        line(c, *q([(0.46, m * 0.025), (0.55, m * 0.07), (0.66, m * 0.12)]), color=limb, width=max(0.7, 1.2 * s))
    for k, u in list(enumerate(us))[::-1]:
        h = wide * (1.0 if k < n - 2 else 0.8)
        c.polygon(q([(u + d * 0.47, h * 0.92), (u + d * 0.2, h), (u - d * 0.45, h * 0.95), (u - d * 0.45, -h * 0.95), (u + d * 0.2, -h), (u + d * 0.47, -h * 0.92)]), fill=color, color="white", width=0.4)
    c.polygon(sh.place(sh.blob(0.045, 0.055, 0, n=30), q([(0.435, 0)])[0], angle, s), fill=color, color="white", width=0.4)


def millipede(c, line_, wide=0.10, k=1.0, fill=DARK):
    """A millipede along a line from its head to its rear: rings, and a fringe of legs on both sides."""
    p = curve(line_, 241)
    nr = sh.normals(p)
    for i in range(10, 236, 4):
        for m in (1, -1):
            c.path([p[i] + m * nr[i] * wide * 0.45, p[i] + m * nr[i] * wide * 0.80], color="ink", width=0.6 * k)
    for m in (1, -1):
        t = p[0] - p[4]
        t = t / np.hypot(*t)
        c.path([p[0], p[0] + t * wide * 0.7 + m * nr[0] * wide * 0.5], color="ink", width=0.8 * k)
    for j in list(range(20))[::-1]:
        s = p[j * 12:j * 12 + 13]
        c.polygon(sh.tube(s, wide * (1.0 if j < 18 else 0.85 if j == 18 else 0.6)), fill=fill, color="white", width=0.45 * k)
    c.polygon(oval(*p[0], wide * 0.50), fill=fill, color="white", width=0.4 * k)


def springtail(c, q, k=1.0, fill="white", edge="ink"):
    """From the side, head at the right, with the fork under the hind body."""
    for x in (0.0, 0.11, 0.22):
        c.path(q([(x, -0.03), (x - 0.02, -0.12), (x + 0.03, -0.19)]), color=edge, width=0.8 * k)
    line(c, *q([(-0.26, -0.05), (-0.12, -0.16), (-0.32, -0.20), (-0.46, -0.17)]), color=edge, width=1.0 * k)
    c.polygon(q(sh.tube(curve([(-0.42, 0.0), (0.0, 0.05), (0.22, 0.04)], 30), np.linspace(0.12, 0.19, 30))), fill=fill, color=edge, width=0.7 * k)
    c.polygon(q(oval(0.33, 0.06, 0.10, 0.09)), fill=fill, color=edge, width=0.7 * k)
    line(c, *q([(0.38, 0.11), (0.48, 0.22), (0.60, 0.21)]), color=edge, width=0.9 * k)


def slug(c, q, k=1.0, fill=GREY):
    """From the side, head at the right, with the mantle on the back and two pairs of horns."""
    for x, y, u, v in ((0.40, 0.13, 0.50, 0.26), (0.35, 0.14, 0.42, 0.29), (0.46, 0.05, 0.545, 0.075)):
        c.path(q([(x, y), (u, v)]), color="ink", width=1.5 * k)
        c.polygon(q(oval(u, v, 0.018, n=14)), fill="ink", color=None)
    c.polygon(q(closed((-0.56, 0.0), (-0.36, 0.09), (-0.10, 0.17), (0.12, 0.20), (0.30, 0.17), (0.44, 0.14), (0.49, 0.06), (0.42, 0.0), (0.0, -0.01), (-0.34, -0.01))), fill=fill, color="ink", width=0.9 * k)
    c.polygon(q(closed((-0.08, 0.155), (0.08, 0.215), (0.26, 0.19), (0.29, 0.12), (0.16, 0.085), (0.0, 0.09))), fill=MID, color="ink", width=0.7 * k)
    c.polygon(q(oval(0.16, 0.115, 0.022, 0.016, n=14)), fill="ink", color=None)
    for x in np.linspace(-0.42, -0.10, 6):
        line(c, *q([(x, 0.03), (x + 0.04, 0.06), (x + 0.10, 0.075 + 0.05 * (x + 0.42))]), width=0.5 * k)


def snail(c, q, k=1.0, fill=PALE):
    """From the side, head at the right."""
    for x, y, u, v in ((0.42, 0.10, 0.50, 0.25), (0.37, 0.10, 0.42, 0.27)):
        c.path(q([(x, y), (u, v)]), color="ink", width=1.2 * k)
    c.polygon(q(closed((-0.50, 0.0), (-0.20, 0.10), (0.20, 0.12), (0.42, 0.12), (0.47, 0.05), (0.40, 0.0), (0.0, -0.01))), fill=GREY, color="ink", width=0.8 * k)
    c.polygon(q(oval(-0.06, 0.26, 0.27, 0.24)), fill=fill, color="ink", width=0.9 * k)
    t = np.linspace(0, 4.6 * np.pi, 90)
    r = 0.235 * np.exp(-0.12 * t)
    c.path(q(np.stack([-0.06 + r * np.cos(t - 0.6), 0.26 + 0.9 * r * np.sin(t - 0.6)], axis=1)), color="ink", width=0.7 * k)


def small_ant(c, q, k=1.0):
    """A walking ant from the side, head at the right."""
    for a in ([(0.02, 0.0), (-0.04, 0.10), (-0.16, -0.20)], [(0.08, 0.0), (0.07, 0.11), (0.05, -0.20)], [(0.14, 0.0), (0.21, 0.09), (0.28, -0.20)]):
        c.path(q(a), color="ink", width=0.8 * k)
    c.path(q([(-0.12, 0.0), (0.02, 0.02)]), color="ink", width=1.2 * k)
    c.polygon(q(oval(-0.28, 0.02, 0.18, 0.12, n=28)), fill="ink", color=None)
    c.polygon(q(oval(-0.055, 0.02, 0.035, 0.05, n=16)), fill="ink", color=None)
    c.polygon(q(oval(0.09, 0.03, 0.11, 0.065, n=24)), fill="ink", color=None)
    c.polygon(q(oval(0.29, 0.06, 0.095, 0.08, n=24)), fill="ink", color=None)
    c.path(q([(0.35, 0.10), (0.42, 0.25), (0.56, 0.19)]), color="ink", width=0.8 * k)


# ------------------------------------------------------------------------------------------------ insects from above, head at the top
LEGS = [[(0.10, 0.24), (0.27, 0.36), (0.33, 0.49), (0.37, 0.53)], [(0.13, 0.11), (0.33, 0.12), (0.41, 0.0), (0.46, -0.04)], [(0.12, 0.0), (0.31, -0.10), (0.36, -0.32), (0.40, -0.40)]]


def legs(c, q, sets=LEGS, k=1.0, wide=1.0, y=0.0, width=1.3):
    for pts in sets:
        for m in (1, -1):
            line(c, *q(np.array(pts) * [m * wide, 1] + [0, y]), width=width * k)


def two(c, q, pts, k=1.0, width=1.1, color="ink"):
    """The same line on both sides."""
    for m in (1, -1):
        c.path(q(np.array(pts) * [m, 1]), color=color, width=width * k)


def beetle(c, q, k=1.0, hot=(), fill=GREY):
    """A ground beetle: two lids that meet in one straight line."""
    legs(c, q, k=k)
    for m in (1, -1):
        line(c, *q(np.array([(0.05, 0.45), (0.12, 0.54), (0.22, 0.60), (0.32, 0.59)]) * [m, 1]), width=1.1 * k)
        c.polygon(q(closed((0.01, 0.53), (0.055, 0.49), (0.05, 0.45), (0.0, 0.46), n=4) * [m, 1]), fill=DARK, color="ink", width=0.5 * k)
    c.polygon(q(mirror([(0, 0.48), (0.07, 0.47), (0.105, 0.40), (0.08, 0.33), (0, 0.32)])), fill=DARK, color="ink", width=0.8 * k)
    c.polygon(q(mirror([(0, 0.34), (0.13, 0.33), (0.18, 0.24), (0.15, 0.13), (0, 0.12)])), fill=DARK, color="ink", width=0.9 * k)
    c.polygon(q(mirror([(0, 0.13), (0.17, 0.12), (0.225, -0.05), (0.205, -0.28), (0.10, -0.46), (0, -0.51)])), fill=fill, color="ink", width=0.9 * k)
    for m in (1, -1):
        for x in (0.055, 0.115):
            line(c, *q(np.array([(x, 0.09), (x * 1.25, -0.10), (x * 1.05, -0.32), (x * 0.6, -0.44)]) * [m, 1]), width=0.4 * k)
    c.path(q([(0, 0.12), (0, -0.50)]), color="accent" if "line" in hot else "ink", width=(2.8 if "line" in hot else 1.0) * k)


def shield_bug(c, q, k=1.0, hot=()):
    """A shield bug: a triangle in front and wing tips that cross behind."""
    legs(c, q, [[(0.16, 0.20), (0.36, 0.34), (0.40, 0.46)], [(0.22, 0.06), (0.44, 0.06), (0.54, -0.04)], [(0.20, -0.08), (0.42, -0.18), (0.48, -0.36)]], k)
    legs(c, q, [[(0.05, 0.42), (0.14, 0.55), (0.28, 0.62)]], k, width=1.1)
    c.polygon(q(mirror([(0, 0.48), (0.07, 0.46), (0.11, 0.36), (0.10, 0.28), (0, 0.27)])), fill=PALE, color="ink", width=0.8 * k)
    c.polygon(q(mirror([(0, 0.20), (0.27, 0.14), (0.32, -0.06), (0.27, -0.30), (0.14, -0.45), (0, -0.48)])), fill=PALE, color="ink", width=0.9 * k)
    for m in (-1, 1):
        c.polygon(q(closed((0.20, -0.13), (0.23, -0.28), (0.12, -0.42), (-0.06, -0.50), (-0.13, -0.42), (0.0, -0.26), n=6) * [m, 1]), fill=CLEAR, color="ink", width=0.7 * k)
    c.polygon(q(mirror([(0, 0.33), (0.12, 0.32), (0.33, 0.17), (0.25, 0.11), (0, 0.10)])), fill=PALE, color="ink", width=0.9 * k)
    c.polygon(q(mirror([(0, 0.10), (0.16, 0.10), (0.06, -0.12), (0, -0.18)])), fill="white", color="ink", width=0.8 * k)
    if "cross" in hot:
        for m in (1, -1):
            line(c, *q(np.array([(0.19, -0.14), (0.02, -0.29), (-0.13, -0.44)]) * [m, 1]), color="accent", width=2.6 * k)


FLYBODY = mirror([(0, 0.10), (0.11, 0.08), (0.155, -0.04), (0.15, -0.20), (0.10, -0.38), (0.04, -0.46), (0, -0.48)])


def fly(c, q, k=1.0, hot=(), bands=False):
    """A fly: one pair of wings, two knobs, large eyes, stubs for feelers. With bands it is a hoverfly."""
    legs(c, q, [[(0.08, 0.26), (0.25, 0.37), (0.29, 0.50)], [(0.10, 0.16), (0.30, 0.10), (0.38, -0.02)], [(0.08, 0.08), (0.25, -0.12), (0.29, -0.34)]], k, width=1.2)
    c.polygon(q(FLYBODY), fill="white" if bands else GREY, color="ink", width=0.9 * k)
    if bands:
        for y0, y1 in ((-0.035, 0.03), (-0.155, -0.095), (-0.275, -0.215), (-0.39, -0.335)):
            c.polygon(q(band(FLYBODY, y0, y1)), fill="ink", color=None)
    else:
        for y in (-0.08, -0.20, -0.31):
            c.path(q([(-0.13, y), (0, y - 0.02), (0.13, y)]), color="ink", width=0.5 * k)
    red = "wings" in hot
    for m in (1, -1):
        blade(c, q, (0.10, 0.20), (0.88, 0.02), 0.25, m, k, fill=SHADE if red else CLEAR)
        c.path(q(np.array([(0.10, 0.12), (0.20, 0.055)]) * [m, 1]), color="accent" if red else "ink", width=1.4 * k)
        c.polygon(q(oval(m * 0.215, 0.045, 0.036, 0.040, n=20)), fill="accent" if red else "white", color="ink", width=0.5 * k)
    c.polygon(q(oval(0, 0.21, 0.135, 0.13)), fill=MID, color="ink", width=0.9 * k)
    two(c, q, [(0.022, 0.475), (0.052, 0.545)], k, 2.4 if "feelers" in hot else 1.9, "accent" if "feelers" in hot else "ink")
    for m in (1, -1):
        c.polygon(q(closed((0.0, 0.47), (0.07, 0.49), (0.155, 0.45), (0.17, 0.39), (0.11, 0.345), (0.0, 0.35), n=6) * [m, 1]), fill=DARK, color="ink", width=0.8 * k)


WASPBODY = mirror([(0, -0.02), (0.045, -0.035), (0.15, -0.11), (0.17, -0.20), (0.13, -0.35), (0.05, -0.48), (0, -0.54)])


def wasp(c, q, k=1.0, hot=()):
    """A wasp: two pairs of wings, a narrow waist, long bent feelers, bands."""
    legs(c, q, [[(0.08, 0.26), (0.25, 0.37), (0.29, 0.50)], [(0.10, 0.16), (0.30, 0.10), (0.38, -0.02)], [(0.08, 0.08), (0.25, -0.12), (0.29, -0.34)]], k, width=1.2)
    c.polygon(q(WASPBODY), fill="white", color="ink", width=0.9 * k)
    for y0, y1 in ((-0.145, -0.095), (-0.245, -0.195), (-0.335, -0.29), (-0.425, -0.38)):
        c.polygon(q(band(WASPBODY, y0, y1)), fill="ink", color=None)
    for m in (1, -1):
        blade(c, q, (0.09, 0.15), (0.54, -0.14), 0.15, m, k, veins=1)
        blade(c, q, (0.10, 0.22), (0.86, 0.08), 0.18, m, k)
    c.polygon(q(mirror([(0, 0.345), (0.10, 0.33), (0.14, 0.24), (0.10, 0.13), (0.03, 0.07), (0, 0.06)])), fill=DARK, color="ink", width=0.9 * k)
    c.path(q([(0, 0.075), (0, -0.03)]), color="accent" if "waist" in hot else "ink", width=(3.6 if "waist" in hot else 2.2) * k)
    two(c, q, [(0.035, 0.45), (0.07, 0.58), (0.17, 0.65), (0.27, 0.64)], k, 2.2 if "feelers" in hot else 1.5, "accent" if "feelers" in hot else "ink")
    c.polygon(q(mirror([(0, 0.475), (0.09, 0.465), (0.135, 0.41), (0.09, 0.355), (0, 0.345)])), fill="white", color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.115, 0.42, 0.028, 0.05, n=20)), fill="ink", color=None)


ANTLEGS = [[(0.05, 0.16), (0.22, 0.27), (0.30, 0.43), (0.35, 0.47)], [(0.055, 0.08), (0.26, 0.08), (0.36, -0.06), (0.42, -0.10)], [(0.05, 0.0), (0.22, -0.07), (0.30, -0.30), (0.35, -0.38)]]


def ant(c, q, k=1.0, hot=()):
    """A worker ant: a waist with a knob, and feelers with a bend like an elbow."""
    legs(c, q, ANTLEGS, k, width=1.2)
    c.path(q([(0, 0.0), (0, -0.20)]), color="accent" if "waist" in hot else "ink", width=(2.4 if "waist" in hot else 1.6) * k)
    c.polygon(q(mirror([(0, -0.17), (0.09, -0.19), (0.145, -0.30), (0.11, -0.44), (0, -0.52)])), fill=GREY, color="ink", width=0.9 * k)
    for y in (-0.29, -0.39):
        c.path(q([(-0.13, y), (0, y - 0.02), (0.13, y)]), color="ink", width=0.5 * k)
    c.polygon(q(mirror([(0, 0.24), (0.065, 0.22), (0.075, 0.13), (0.045, 0.02), (0, -0.03)])), fill=GREY, color="ink", width=0.9 * k)
    c.polygon(q(oval(0, -0.105, 0.042, 0.04, n=24)), fill="accent" if "waist" in hot else GREY, color="ink", width=0.7 * k)
    two(c, q, [(0.05, 0.42), (0.20, 0.56), (0.13, 0.76)], k, 2.4 if "feelers" in hot else 1.5, "accent" if "feelers" in hot else "ink")
    c.polygon(q(mirror([(0, 0.47), (0.08, 0.475), (0.135, 0.38), (0.10, 0.26), (0, 0.23)])), fill=GREY, color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.095, 0.36, 0.018, 0.026, n=16)), fill="ink", color=None)


def termite(c, q, k=1.0, hot=()):
    """A worker termite: no waist, straight feelers like strings of beads, a pale soft body."""
    legs(c, q, [[(0.09, 0.17), (0.24, 0.25), (0.31, 0.37)], [(0.10, 0.09), (0.28, 0.08), (0.36, -0.03)], [(0.10, 0.01), (0.24, -0.08), (0.31, -0.25)]], k, width=1.2)
    body = mirror([(0, 0.25), (0.10, 0.22), (0.125, 0.10), (0.135, 0.0), (0.175, -0.16), (0.165, -0.34), (0.09, -0.48), (0, -0.52)])
    c.polygon(q(body), fill=PALE, color="ink", width=0.9 * k)
    if "waist" in hot:
        half = body[(body[:, 0] > 0) & (body[:, 1] < 0.13) & (body[:, 1] > -0.15)]
        two(c, q, half, k, 3.0, "accent")
    for y, a in ((0.15, 0.115), (0.05, 0.125), (-0.04, 0.14), (-0.13, 0.165), (-0.21, 0.175), (-0.29, 0.17), (-0.37, 0.15)):
        c.path(q([(-a * 0.93, y), (0, y - 0.015), (a * 0.93, y)]), color="ink", width=0.5 * k)
    for m in (1, -1):
        for i in range(9):
            t = i / 8
            c.polygon(q(oval(m * (0.065 + 0.17 * t), 0.47 + 0.30 * t, 0.021, n=16)), fill="accent" if "feelers" in hot else "white", color="ink", width=0.5 * k)
    c.polygon(q(oval(0, 0.36, 0.125, 0.125)), fill=PALE, color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(closed((0.0, 0.52), (0.045, 0.50), (0.05, 0.46), (0.0, 0.47), n=4) * [m, 1]), fill=GREY, color="ink", width=0.5 * k)


def moth(c, q, k=1.0, fill=PALE, spots=True):
    """A moth with its wings spread flat."""
    for m in (1, -1):
        c.polygon(q(closed((0.04, 0.02), (0.34, 0.02), (0.44, -0.14), (0.34, -0.34), (0.16, -0.40), (0.05, -0.16), n=7) * [m, 1]), fill=fill, color="ink", width=0.8 * k)
        c.polygon(q(closed((0.04, 0.20), (0.34, 0.34), (0.60, 0.38), (0.58, 0.20), (0.46, 0.02), (0.22, -0.06), (0.05, 0.04), n=7) * [m, 1]), fill=fill, color="ink", width=0.9 * k)
        if spots:
            line(c, *q(np.array([(0.46, 0.35), (0.42, 0.18), (0.34, 0.00)]) * [m, 1]), width=1.1 * k)
            line(c, *q(np.array([(0.24, 0.28), (0.22, 0.14), (0.15, 0.01)]) * [m, 1]), width=0.8 * k)
            c.polygon(q(oval(m * 0.33, 0.21, 0.035, n=18)), fill="ink", color=None)
        line(c, *q(np.array([(0.03, 0.26), (0.12, 0.40), (0.24, 0.47)]) * [m, 1]), width=1.0 * k)
    c.polygon(q(mirror([(0, 0.14), (0.06, 0.10), (0.065, -0.10), (0.03, -0.26), (0, -0.29)])), fill=GREY, color="ink", width=0.7 * k)
    c.polygon(q(oval(0, 0.16, 0.075, 0.09)), fill=GREY, color="ink", width=0.7 * k)
    c.polygon(q(oval(0, 0.27, 0.05, 0.04)), fill=DARK, color="ink", width=0.6 * k)


def dragonfly(c, q, k=1.0, hot=()):
    """A dragonfly at rest: two pairs of wings spread flat, a long hind body, two huge eyes that touch."""
    for m in (1, -1):
        for a, b, wide in (((0.05, 0.27), (0.70, 0.36), 0.13), ((0.05, 0.19), (0.66, 0.10), 0.16)):
            blade(c, q, a, b, wide, m, k)
            c.polygon(q(sh.place(oval(0, 0, 0.035, 0.011, n=14), (m * (b[0] - 0.09), b[1] + 0.05), m * (8 if b[1] > 0.3 else -8))), fill="ink", color=None)
    c.polygon(q(mirror([(0, 0.15), (0.04, 0.12), (0.028, 0.0), (0.03, -0.25), (0.035, -0.45), (0.02, -0.52), (0, -0.53)])), fill=GREY, color="ink", width=0.7 * k)
    for y in np.linspace(0.02, -0.44, 8):
        c.path(q([(-0.029, y), (0.029, y)]), color="ink", width=0.5 * k)
    c.polygon(q(oval(0, 0.23, 0.075, 0.115)), fill=GREY, color="ink", width=0.8 * k)
    for m in (1, -1):
        c.polygon(q(closed((0.0, 0.44), (0.05, 0.46), (0.115, 0.42), (0.12, 0.355), (0.07, 0.325), (0.0, 0.34), n=6) * [m, 1]), fill="accent" if "eyes" in hot else DARK, color="ink", width=0.8 * k)


def grasshopper(c, q, k=1.0, hot=()):
    """A grasshopper from the side, head at the right."""
    red = "legs" in hot
    for a in ([(0.18, -0.06), (0.10, -0.14), (0.16, -0.27)], [(0.30, -0.06), (0.36, -0.15), (0.33, -0.27)]):
        c.path(q(a), color="ink", width=1.3 * k)
    c.polygon(q(closed((-0.46, 0.0), (-0.30, 0.05), (0.10, 0.07), (0.34, 0.08), (0.34, -0.06), (0.10, -0.09), (-0.28, -0.06))), fill=PALE, color="ink", width=0.9 * k)
    c.polygon(q(closed((-0.58, 0.035), (-0.30, 0.10), (0.16, 0.12), (0.22, 0.06), (-0.10, 0.01), (-0.44, 0.0))), fill=LIGHT, color="ink", width=0.8 * k)
    c.polygon(q(closed((0.16, 0.15), (0.34, 0.14), (0.36, -0.05), (0.24, -0.08), (0.17, 0.0))), fill=MID, color="ink", width=0.8 * k)
    c.polygon(q(closed((0.34, 0.15), (0.45, 0.15), (0.49, 0.06), (0.43, -0.09), (0.36, -0.07), n=6)), fill=PALE, color="ink", width=0.9 * k)
    c.polygon(q(oval(0.43, 0.09, 0.028, 0.038, n=20)), fill="ink", color=None)
    line(c, *q([(0.46, 0.15), (0.56, 0.24), (0.68, 0.27)]), width=1.0 * k)
    col = "accent" if red else "ink"
    c.path(q([(-0.27, 0.30), (-0.38, -0.26), (-0.48, -0.27)]), color=col, width=(2.4 if red else 1.6) * k)
    c.polygon(q(closed((0.13, -0.06), (0.06, 0.04), (-0.14, 0.24), (-0.28, 0.325), (-0.26, 0.25), (-0.09, 0.06), (0.06, -0.09), n=7)), fill=RED if red else GREY, color=col, width=1.0 * k)


def cockroach(c, q, k=1.0, hot=()):
    """A cockroach from above: a flat oval with a shield that covers the head."""
    legs(c, q, [[(0.14, 0.18), (0.32, 0.30), (0.38, 0.44)], [(0.18, 0.04), (0.38, 0.02), (0.46, -0.12)], [(0.18, -0.10), (0.36, -0.22), (0.42, -0.44)]], k, width=1.4)
    for m in (1, -1):
        line(c, *q(np.array([(0.04, 0.44), (0.16, 0.60), (0.36, 0.66), (0.56, 0.60)]) * [m, 1]), width=0.9 * k)
        c.path(q(np.array([(0.05, -0.46), (0.10, -0.56)]) * [m, 1]), color="ink", width=1.6 * k)
    c.polygon(q(mirror([(0, 0.47), (0.055, 0.46), (0.07, 0.40), (0, 0.38)])), fill=DARK, color="ink", width=0.7 * k)
    c.polygon(q(mirror([(0, 0.20), (0.19, 0.18), (0.235, 0.0), (0.21, -0.28), (0.12, -0.46), (0, -0.50)])), fill=LIGHT, color="ink", width=0.9 * k)
    line(c, *q([(-0.10, 0.17), (0.02, 0.0), (0.10, -0.22), (0.10, -0.46)]), width=0.9 * k)
    for m, xs in ((1, (0.14, 0.19)), (-1, (0.06, 0.13, 0.19))):
        for x in xs:
            line(c, *q(np.array([(x * 0.7, 0.14), (x, -0.05), (x * 0.95, -0.28)]) * [m, 1]), width=0.4 * k)
    red = "shield" in hot
    c.polygon(q(mirror([(0, 0.44), (0.12, 0.42), (0.215, 0.30), (0.20, 0.19), (0, 0.155)])), fill=RED if red else MID, color="accent" if red else "ink", width=(1.6 if red else 0.9) * k)


# ------------------------------------------------------------------------------------------------ things
def ring_path(p0, centre, rx, ry, p1, first=35, last=140):
    """A path that comes from p0, goes nearly twice round the centre in smaller and smaller rings, and leaves to p1."""
    a = np.radians(np.linspace(first, last - 720, 160))
    r = np.linspace(1.0, 0.72, 160)
    ring = np.stack([centre[0] + rx * r * np.cos(a), centre[1] + ry * r * np.sin(a)], axis=1)

    def join(p, d, q, e):
        """A smooth curve from p with the slope d to q with the slope e."""
        t = np.linspace(0, 1, 40)[:, None]
        far = 0.36 * np.hypot(*(np.subtract(q, p)))
        d, e = np.array(d) / np.hypot(*d), np.array(e) / np.hypot(*e)
        return (1 - t) ** 3 * np.array(p) + 3 * t * (1 - t) ** 2 * (np.array(p) + far * d) + 3 * t**2 * (1 - t) * (np.array(q) - far * e) + t**3 * np.array(q)

    into = join(p0, (0.35, -1.0), ring[0], ring[1] - ring[0])
    out = join(ring[-1], ring[-1] - ring[-2], p1, (0.35, 1.0))
    return np.vstack([into[:-1], ring, out[1:]])


def lamp(c, x, y, s=1.0, k=1.0):
    """A small lamp on a battery, standing on the ground at (x, y)."""
    c.rounded_rect(x - 0.11 * s, y, x + 0.11 * s, y + 0.15 * s, 0.02 * s, color="ink", width=1.0 * k, fill=GREY)
    c.rounded_rect(x - 0.035 * s, y + 0.15 * s, x + 0.035 * s, y + 0.24 * s, 0.005, color="ink", width=0.8 * k, fill=DARK)
    c.polygon(closed((x - 0.05 * s, y + 0.24 * s), (x + 0.05 * s, y + 0.24 * s), (x + 0.10 * s, y + 0.36 * s), (x, y + 0.45 * s), (x - 0.10 * s, y + 0.36 * s), n=6), fill="white", color="ink", width=1.0 * k)


def leaf(c, x, y, s, angle, fill=LIGHT, k=1.0):
    q = put(x, y, s, angle)
    c.polygon(q(closed((-0.5, 0.0), (-0.22, 0.17), (0.12, 0.16), (0.5, 0.0), (0.12, -0.14), (-0.22, -0.16))), fill=fill, color="ink", width=0.7 * k)
    c.path(q([(-0.62, 0.0), (0.44, 0.0)]), color="ink", width=0.6 * k)
    for u in (-0.22, 0.0, 0.2):
        for m in (1, -1):
            c.path(q([(u, 0), (u + 0.10, 0.09 * m)]), color="ink", width=0.35 * k)


def grass(c, x0, x1, y, high, n=30, seed=4, color="muted", k=1.0):
    rs = np.random.default_rng(seed)
    for x in np.linspace(x0, x1, n):
        h, d = high * rs.uniform(0.6, 1.05), rs.uniform(-0.18, 0.18) * high
        line(c, (x, y), (x + d * 0.3, y + h * 0.6), (x + d, y + h), color=color, width=rs.uniform(0.8, 1.4) * k)


# ------------------------------------------------------------------------------------------------ a beetle from the side, cups, people
def side_beetle(c, q, k=1.0, fill=DARK, limb="ink"):
    """From the side, head at the right, feet on y = 0. About one unit long."""
    for a, b, d, e in (((-0.18, 0.16), (-0.32, 0.20), (-0.44, 0.03), (-0.52, 0.0)), ((0.04, 0.15), (-0.02, 0.20), (-0.04, 0.03), (-0.12, 0.0)),
                       ((0.24, 0.16), (0.34, 0.21), (0.40, 0.03), (0.48, 0.0))):
        c.path(q([a, b, d, e]), color=limb, width=1.3 * k)
    line(c, *q([(0.46, 0.24), (0.58, 0.32), (0.74, 0.30)]), color=limb, width=0.9 * k)
    c.polygon(q(closed((0.34, 0.14), (0.46, 0.13), (0.53, 0.18), (0.48, 0.26), (0.36, 0.28))), fill=fill, color="white", width=0.5 * k)
    c.polygon(q(closed((0.14, 0.12), (0.32, 0.12), (0.38, 0.20), (0.34, 0.32), (0.16, 0.36))), fill=fill, color="white", width=0.5 * k)
    c.polygon(q(closed((0.17, 0.12), (0.17, 0.37), (-0.06, 0.42), (-0.34, 0.34), (-0.47, 0.17), (-0.36, 0.11), (-0.10, 0.09))), fill=fill, color="white", width=0.5 * k)
    c.polygon(q(oval(0.46, 0.215, 0.018, n=12)), fill="white", color=None)


def walls(x, y, top, low, deep):
    """The line of a cup in section: from the left rim down, across the floor and up to the right rim."""
    return [(x - top, y), (x - low, y - deep), (x + low, y - deep), (x + top, y)]


def bark(c, x, y, s, angle, k=1.0):
    q = put(x, y, s, angle)
    c.polygon(q([(-0.5, 0.0), (-0.42, 0.13), (-0.10, 0.17), (0.12, 0.12), (0.46, 0.15), (0.5, 0.02), (0.20, -0.03), (-0.16, 0.01)]), fill=tint("accent", 0.30), color="ink", width=0.7 * k)
    c.path(q([(-0.34, 0.07), (0.0, 0.09), (0.36, 0.07)]), color="ink", width=0.4 * k)


def stone(c, x, y, a, b, fill=GREY):
    c.polygon(closed((x - a, y + b * 0.8), (x - a * 0.5, y + 1.9 * b), (x + a * 0.5, y + 2.0 * b), (x + a, y + b), (x + a * 0.6, y), (x - a * 0.7, y)), fill=fill, color="ink", width=0.8)


def moon(c, x, y, r, fill="white"):
    t = np.linspace(-np.pi / 2, np.pi / 2, 30)
    out = np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)
    inn = np.stack([x + 0.45 * r * np.cos(t), y + r * np.sin(t)], axis=1)
    c.polygon(np.vstack([out, inn[::-1]]), fill=fill, color=None)


def watcher(c, x, y, h, coat=PALE, edge="ink"):
    """A person who stands at (x, y), turned to the left, with a notebook in the hands. h is the height."""
    q = put(x, y, h)
    c.polygon(q([(-0.085, 0.0), (-0.075, 0.46), (0.075, 0.46), (0.095, 0.0), (0.02, 0.0), (0.005, 0.36), (-0.015, 0.0)]), fill=GREY, color=edge, width=0.8)
    for a in (-0.085, 0.02):
        c.polygon(q([(a - 0.045, 0.0), (a - 0.03, 0.028), (a + 0.075, 0.028), (a + 0.075, 0.0)]), fill="ink", color=edge, width=0.6)
    c.polygon(q(closed((-0.08, 0.42), (-0.10, 0.62), (-0.085, 0.79), (0.0, 0.83), (0.085, 0.79), (0.105, 0.62), (0.09, 0.42))), fill=coat, color=edge, width=0.8)
    c.polygon(q(oval(-0.012, 0.915, 0.062, 0.075)), fill="white", color=edge, width=0.8)
    c.polygon(q(closed((-0.055, 0.965), (0.0, 1.0), (0.058, 0.965), (0.060, 0.88), (0.035, 0.86), (0.028, 0.935))), fill="ink", color=None)
    c.polygon(q([(-0.27, 0.62), (-0.165, 0.565), (-0.135, 0.62), (-0.24, 0.68)]), fill="white", color=edge, width=0.8)
    c.path(q([(0.045, 0.76), (0.03, 0.61), (-0.15, 0.60)]), color=edge, width=4.6)
    c.path(q([(0.045, 0.76), (0.03, 0.61), (-0.15, 0.60)]), color=coat, width=3.0)
