"""Helpers shared by the figures of A1, Chapter 9, "Roundworms and water bears". One unit of a drawing is one inch on the page, except
where a program says otherwise. The animals are drawn by hand from their body plans; no picture is copied."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
GREY = tint("ink", 0.42)
STONE = tint("ink", 0.72)
PALE = tint("muted", 0.80)
WATER = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
MID = tint("accent", 0.62)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48, power=2.0):
    return sh.blob(a, b or a, rough=0, n=n, power=power) + np.array([x, y])


def put(x, y, s, flip=False, angle=0.0):
    """A function that places points of a drawing of the length 1 with its middle at (x, y) and the length s."""
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


# ------------------------------------------------------------------------------------------------ the water bear
def leg(c, q, hip, foot, wide, fill, edge, width, claws=True, claw=0.05):
    """One short leg from the hip to the foot (in units of the body), open at the hip, with claws at its end."""
    hip, foot = np.array(hip, float), np.array(foot, float)
    d = (foot - hip) / np.linalg.norm(foot - hip)
    n = np.array([-d[1], d[0]])
    side = [hip + n * wide * 0.62, hip + 0.5 * (foot - hip) + n * wide * 0.52, foot + n * wide * 0.40, foot + d * wide * 0.22, foot - n * wide * 0.40,
            hip + 0.5 * (foot - hip) - n * wide * 0.52, hip - n * wide * 0.62]
    if claws:
        for a in (-0.42, -0.12, 0.18, 0.46):
            base = foot + d * wide * 0.12 + n * a * wide * 0.8
            tip = base + d * claw + n * a * claw * 0.9
            line(c, *q([base, base + d * claw * 0.6 + n * (a + 0.3) * claw * 0.6, tip]), color=edge, width=max(0.6, width * 0.8))
    p = sh.spline(side, 8)
    c.polygon(q(p), fill=fill, color=None)
    c.path(q(p[4:-4]), color=edge, width=width)


def bear(c, x, y, s, fill=SHADE, edge="ink", width=0.9, flip=False, angle=0.0, long=1.0, legs=1.0, claws=True, eye=True, folds=True):
    """A water bear from the side, head to the right. `long` shortens the body and `legs` the legs (1 is the walking animal)."""
    q = put(x, y, s, flip, angle)
    k = long
    body = [(-0.455 * k, -0.02), (-0.425 * k, 0.095), (-0.32 * k, 0.172), (-0.16 * k, 0.205), (0.02 * k, 0.207), (0.18 * k, 0.188), (0.31 * k, 0.148), (0.405 * k, 0.095),
            (0.468 * k, 0.045), (0.50 * k, 0.005), (0.497 * k, -0.04), (0.455 * k, -0.072), (0.37 * k, -0.095), (0.20 * k, -0.125), (0.0, -0.135), (-0.22 * k, -0.13), (-0.38 * k, -0.095)]
    c.spline(q(body), closed=True, fill=fill, color=edge, width=width)
    if folds:
        for u, a, b in ((0.30, 0.135, 0.02), (0.135, 0.18, 0.03), (-0.055, 0.19, 0.03), (-0.245, 0.175, 0.03)):
            line(c, *q([(u * k, a), (u * k - 0.022, (a + b) / 2), (u * k - 0.012, b)]), color=edge, width=width * 0.6)
    if legs > 0:
        for u, du, dv, v0 in ((0.235, 0.035, -0.165, -0.07), (0.035, 0.02, -0.175, -0.085), (-0.165, 0.0, -0.17, -0.08)):
            leg(c, q, (u * k, v0), (u * k + du * legs, v0 - 0.055 + (dv + 0.055) * legs), 0.115, fill, edge, width, claws and legs > 0.5)
        leg(c, q, (-0.375 * k, -0.045), (-0.375 * k - 0.135 * legs, -0.045 - 0.135 * legs), 0.115, fill, edge, width, claws and legs > 0.5)
    if eye:
        c.circle(q([(0.385 * k, 0.045)])[0], max(0.010, 0.013 * s), fill="ink", color=None)


def tun(c, x, y, s, fill=SHADE, edge="ink", width=0.9):
    """The dried barrel, `s` long."""
    q = put(x, y, s)
    b = sh.blob(0.5, 0.33, 0, n=64, power=2.7)
    b[:, 1] *= 1 + 0.035 * np.cos(b[:, 0] * 2 * math.pi * 5)
    c.polygon(q(b), fill=fill, color=edge, width=width)
    for u in (-0.38, -0.28, -0.18, -0.08, 0.02, 0.12, 0.22, 0.32, 0.41):
        h = 0.33 * (1 - (abs(u) / 0.5) ** 2.7) ** (1 / 2.7) * 0.88
        line(c, *q([(u + 0.015, h), (u - 0.012, 0.3 * h), (u + 0.01, -0.35 * h), (u + 0.004, -h)]), color=edge, width=width * 0.6)


# ------------------------------------------------------------------------------------------------ worms
def worm(c, pts, wide, fill=GREY, edge=None, width=0.7, blunt=1.3, tail=2.2):
    """A smooth worm along the curve through pts: the first point is the tail, the last is the head."""
    p = sh.resample(sh.spline(pts, 12), n=240)
    t = np.linspace(0, 1, len(p))
    long = float(np.linalg.norm(np.diff(p, axis=0), axis=1).sum())
    tip = np.clip((1 - t) * long / (wide * blunt), 0, 1)
    half = wide * np.clip(np.minimum(t * tail, 1) ** 0.7, 0.08, 1) * np.clip(1 - (1 - tip) ** 2.4, 0.02, 1) ** 0.5
    c.polygon(sh.tube(p, half), fill=fill, color=edge or fill, width=width if edge else 0.3)
    return p


def s_worm(c, x, y, s, wide=0.075, fill=GREY, edge=None, width=0.7, tall=0.15, angle=0.0, flip=False):
    """A roundworm bent like the letter S."""
    t = np.linspace(0, 1, 13)
    p = np.stack([t - 0.5, tall * np.sin(2 * math.pi * t * 1.12 + 0.15)], axis=1)
    return worm(c, put(x, y, s, flip, angle)(p), wide * s, fill, edge, width)


def wheel_animal(c, x, y, s, fill=PALE, edge="ink", width=0.8, angle=0.0):
    """A rotifer of moss: a foot, a body like a trumpet and two wheels of fine hairs at the top. s is its height."""
    q = put(x, y, s, angle=angle)
    c.spline(q([(-0.035, -0.50), (0.035, -0.50), (0.035, -0.36), (0.06, -0.24), (0.13, -0.06), (0.135, 0.10), (0.10, 0.24), (0.15, 0.33), (-0.15, 0.33), (-0.10, 0.24), (-0.135, 0.10),
                (-0.13, -0.06), (-0.06, -0.24), (-0.035, -0.36)]), closed=True, fill=fill, color=edge, width=width)
    for m in (-1, 1):
        for k in range(9):
            a = math.radians(-20 + 27.5 * k)
            e = np.array([m * 0.115, 0.35])
            d = np.array([math.cos(a) * m, math.sin(a) * 0.75])
            line(c, *q([e + 0.09 * d, e + 0.15 * d + np.array([0.015, 0.0])]), color=edge, width=max(0.5, width * 0.7))
        c.polygon(sh.place(sh.blob(0.105, 0.055, 0, n=30), q([(m * 0.115, 0.36)])[0], angle, s), fill=fill, color=edge, width=width)
    c.polygon(sh.place(sh.blob(0.045, 0.06, 0, n=24), q([(0.0, 0.14)])[0], angle, s), fill="white", color=edge, width=width * 0.7)
    for v in (-0.12, -0.26, -0.37):
        h = {-0.12: 0.105, -0.26: 0.05, -0.37: 0.03}[v]
        c.path(q([(-h, v), (h, v)]), color=edge, width=width * 0.6)


def earthworm(c, x, y, s, color=GREY):
    t = np.linspace(0, 1, 60)
    p = np.stack([t - 0.5, 0.055 * np.sin(2 * math.pi * t)], axis=1)
    wide = 0.105 * np.clip(np.minimum(t * 9, (1 - t) * 7) ** 0.5, 0.25, 1)
    wide[(t > 0.66) & (t < 0.78)] *= 1.18
    q = put(x, y, s)
    c.polygon(q(sh.tube(p, wide)), fill=color, color=color, width=0.3)
    nr = sh.normals(p)
    for k in range(3, 58, 3):
        if not 39 < k < 47:
            c.path(q([p[k] + nr[k] * wide[k] / 2, p[k] - nr[k] * wide[k] / 2]), color="white", width=0.5)


def hair_worm(c, x, y, s, color=GREY, width=1.3):
    """A horsehair worm in loops."""
    q = put(x, y, s)
    line(c, *q([(-0.50, -0.02), (-0.30, 0.19), (-0.06, 0.10), (-0.10, -0.15), (-0.30, -0.12), (-0.24, 0.08), (0.04, 0.17), (0.26, 0.04), (0.20, -0.17), (0.04, -0.10), (0.16, 0.10),
                (0.36, 0.13), (0.50, -0.05)]), color=color, width=width)


# ------------------------------------------------------------------------------------------------ other animals
def snail(c, x, y, s, color=GREY):
    q = put(x, y, s)
    c.spline(q([(-0.5, -0.24), (-0.32, -0.12), (0.18, -0.12), (0.34, 0.02), (0.45, 0.02), (0.49, -0.10), (0.40, -0.24)]), closed=True, fill=color, color=color, width=0.3)
    for u, v in ((0.44, 0.20), (0.53, 0.15)):
        line(c, *q([(0.41, 0.0), (u, v)]), color=color, width=1.0)
        c.circle(q([(u, v)])[0], 0.02 * s, fill=color, color=None)
    c.circle(q([(-0.06, 0.08)])[0], 0.27 * s, fill=color, color="white", width=0.8)
    t = np.linspace(0, 4.4 * math.pi, 60)
    r = 0.235 * (1 - t / (4.9 * math.pi))
    c.spline(q(np.stack([-0.06 + r * np.cos(t - 1.2), 0.08 + r * np.sin(t - 1.2)], axis=1)), color="white", width=0.9)


def beetle(c, x, y, s, color=GREY):
    """From above, with the head to the right."""
    q = put(x, y, s)
    for m in (1, -1):
        for a in ([(0.20, 0.12), (0.30, 0.24), (0.42, 0.27)], [(0.02, 0.14), (0.0, 0.27), (-0.08, 0.33)], [(-0.12, 0.14), (-0.20, 0.26), (-0.34, 0.31)]):
            line(c, *q([(u, m * v) for u, v in a]), color=color, width=1.2)
        line(c, *q([(0.44, m * 0.04), (0.53, m * 0.10), (0.62, m * 0.09)]), color=color, width=0.8)
    c.polygon(sh.place(sh.blob(0.33, 0.165, 0, n=40, power=2.5), q([(-0.17, 0)])[0], 0, s), fill=color, color=color, width=0.3)
    c.polygon(sh.place(sh.blob(0.105, 0.15, 0, n=30, power=3), q([(0.27, 0)])[0], 0, s), fill=color, color="white", width=0.6)
    c.polygon(sh.place(sh.blob(0.075, 0.09, 0, n=30), q([(0.415, 0)])[0], 0, s), fill=color, color="white", width=0.5)
    c.path(q([(0.15, 0), (-0.49, 0)]), color="white", width=0.7)


def velvet_worm(c, x, y, s, fill=GREY, edge=None, width=0.7, pairs=15, arch=0.035):
    """From the side: a soft body with many stub legs and two feelers, head to the right."""
    q = put(x, y, s)
    edge = edge or fill
    t = np.linspace(0, 1, 50)
    p = np.stack([t - 0.5, arch * np.sin(math.pi * t * 2.0)], axis=1)
    for k in range(pairs):
        u = 0.07 + 0.80 * k / (pairs - 1)
        a = np.array([u - 0.5, arch * math.sin(math.pi * u * 2.0)])
        c.polygon(q(sh.tube(np.array([a, a + (0.004, -0.05), a + (0.010, -0.088)]), np.array([0.042, 0.034, 0.024]))), fill=fill, color=edge, width=width)
    for b, u, v in ((0.435, 0.455, 0.125), (0.465, 0.535, 0.115)):
        line(c, *q([(b, 0.015), (0.4 * b + 0.6 * u - 0.01, 0.07), (u, v)]), color=edge, width=max(1.1, 1.5 * s))
    wide = 0.078 * np.clip(np.minimum(t * 8, (1 - t) * 14 + 0.45), 0.25, 1) ** 0.6
    c.polygon(q(sh.tube(p, wide)), fill=fill, color=edge, width=width)
    return q


def priapulid(c, x, y, s, fill=GREY, edge=None, width=0.7, rough=True, angle=0.0):
    """Head up: a wide front end with rings of small knobs, a ringed trunk and a bushy tail. s is the length of the whole."""
    q = put(x, y, s, angle=angle)
    e = edge or fill
    for k in range(9):
        a = math.radians(-150 + 15 * k)
        line(c, *q([(0, -0.27), (0.12 * math.cos(a), -0.27 + 0.13 * math.sin(a)), (0.21 * math.cos(a) * 0.9, -0.27 + 0.24 * math.sin(a))]), color=e, width=max(1.0, 1.8 * s))
    c.spline(q([(-0.07, -0.29), (-0.115, -0.16), (-0.12, 0.05), (-0.10, 0.18), (0.10, 0.18), (0.12, 0.05), (0.115, -0.16), (0.07, -0.29)]), closed=True, fill=fill, color=e, width=width)
    if rough:
        for v in np.linspace(-0.22, 0.14, 11):
            c.path(q([(-0.105, v), (0.0, v - 0.012), (0.105, v)]), color=edge or "white", width=0.45)
    c.spline(q([(-0.10, 0.165), (-0.135, 0.28), (-0.13, 0.40), (-0.07, 0.48), (0.07, 0.48), (0.13, 0.40), (0.135, 0.28), (0.10, 0.165)]), closed=True, fill=fill, color=e, width=width)
    if rough:
        dots = [(u * (0.115 if v < 0.42 else 0.085), v) for v in np.linspace(0.21, 0.45, 6) for u in np.linspace(-0.9, 0.9, 7)]
        c.stipple(q(dots), 0.022 * s, color=edge or "white", layer=2)


def mud_dragon(c, x, y, s, fill=GREY, edge=None, width=0.7, spines=True):
    """From above, head to the right: eleven plates behind a round head with rings of spines."""
    q = put(x, y, s)
    e = edge or fill
    n = 11
    us = np.linspace(-0.40, 0.26, n + 1)
    half = np.array([0.072, 0.095, 0.112, 0.122, 0.128, 0.13, 0.13, 0.128, 0.122, 0.112, 0.10, 0.088])
    if spines:
        for m in (1, -1):
            line(c, *q([(-0.39, m * 0.045), (-0.47, m * 0.075), (-0.56, m * 0.085)]), color=e, width=1.1)
            for k in range(1, n, 2):
                c.path(q([(us[k], m * half[k]), (us[k] - 0.05, m * (half[k] + 0.035))]), color=e, width=0.8)
        for r, L in ((0.0, 0.07), (0.05, 0.06), (0.09, 0.05)):
            for a in np.linspace(-80, 80, 8):
                t = math.radians(a)
                b = np.array([0.345 - r, 0.0]) + 0.095 * np.array([math.cos(t), math.sin(t)])
                d = np.array([math.cos(t * 1.15) * 0.35 + 0.1, math.sin(t * 1.15)])
                line(c, *q([b, b + L * d * 0.6 + (0.012, 0), b + L * d + (-0.015, 0)]), color=e, width=0.7)
    c.polygon(q([(0.40, 0.035), (0.455, 0.018), (0.455, -0.018), (0.40, -0.035)]), fill=fill, color=e, width=width)
    c.polygon(q(oval(0.32, 0, 0.10, 0.085)), fill=fill, color=e, width=width)
    for k in range(n):
        a, b = us[k], us[k + 1]
        c.polygon(q([(a, -half[k] * 1.02), (b, -half[k + 1] * 0.95), (b, half[k + 1] * 0.95), (a, half[k] * 1.02)]), fill=fill, color=edge or "white", width=width)


def cricket(c, x, y, s, fill=PALE, edge="ink", width=0.8, flip=False):
    """From the side, head to the right."""
    q = put(x, y, s, flip)
    line(c, *q([(0.34, 0.10), (0.52, 0.27), (0.80, 0.34)]), color=edge, width=0.7)
    line(c, *q([(0.34, 0.10), (0.56, 0.21), (0.84, 0.22)]), color=edge, width=0.7)
    for a in ([(0.20, -0.06), (0.30, -0.16), (0.26, -0.27), (0.34, -0.29)], [(0.08, -0.07), (0.06, -0.18), (-0.02, -0.27), (0.06, -0.29)]):
        c.path(q(a), color=edge, width=1.1)
    line(c, *q([(-0.48, 0.02), (-0.62, 0.08), (-0.74, 0.10)]), color=edge, width=0.8)
    c.spline(q([(-0.50, 0.0), (-0.40, 0.10), (-0.10, 0.14), (0.14, 0.13), (0.14, -0.08), (-0.10, -0.11), (-0.40, -0.07)]), closed=True, fill=fill, color=edge, width=width)
    c.spline(q([(-0.44, 0.07), (-0.20, 0.145), (0.12, 0.14), (0.10, 0.06), (-0.16, 0.045)]), closed=True, fill="white", color=edge, width=width * 0.8)
    c.polygon(q(oval(0.18, 0.03, 0.085, 0.115, power=2.6)), fill=fill, color=edge, width=width)
    c.polygon(q(oval(0.32, 0.03, 0.085, 0.105)), fill=fill, color=edge, width=width)
    c.circle(q([(0.345, 0.06)])[0], 0.022 * s, fill="ink", color=None)
    c.spline(q([(0.02, -0.06), (-0.10, 0.03), (-0.30, 0.20), (-0.36, 0.22), (-0.34, 0.15), (-0.16, -0.05), (-0.02, -0.11)]), closed=True, fill=fill, color=edge, width=width)
    c.path(q([(-0.345, 0.19), (-0.30, -0.27), (-0.38, -0.29)]), color=edge, width=1.2)


# ------------------------------------------------------------------------------------------------ moss and water
def moss(c, x, y, a, b, seed="moss", down=False, color="ink", fill=tint("ink", 0.62), gap=None, shoots=70):
    """A cushion of moss: a dome of the half width a and the height b on the line y, with leafy shoots. gap=(u0, u1) leaves a piece out."""
    rs = sh.rng("a1-09", seed)
    m = -1 if down else 1
    t = np.linspace(0, math.pi, 41)
    dome = np.stack([-a * np.cos(t), b * np.sin(t) ** 0.7], axis=1)
    if gap:
        u0, u1, v = gap
        dome = np.array([p for p in dome if p[0] <= u0] + [(u0 + 0.02, v), (u1 - 0.02, v)] + [p for p in dome if p[0] >= u1])
    c.polygon(dome * (1, m) + (x, y), fill=fill, color=color, width=0.5)
    inside = []
    d = math.sqrt(1.6 * a * b / shoots)
    for j in range(int(b / d) + 2):
        for u in np.arange(-a + d * (0.3 + 0.5 * (j % 2)), a * 0.98, d):
            u, v = u + rs.uniform(-0.2, 0.2) * d, (j + 0.55 + rs.uniform(-0.2, 0.2)) * d
            top = b * max(0.0, 1 - (u / a) ** 2) ** 0.35
            if gap and gap[0] - 0.03 < u < gap[1] + 0.03:
                top = gap[2] + 0.02
            if v < top:
                inside.append((u, v))
    # the shoots at the edge of the dome
    for u in np.linspace(-0.9, 0.9, int(2 * a / d * 1.6)) * a:
        if not (gap and gap[0] - 0.03 < u < gap[1] + 0.03):
            inside.append((u, b * (1 - (u / a) ** 2) ** 0.35))
    for u, v in sorted(inside, key=lambda p: -p[1]):
        k = 0.075 * rs.uniform(0.8, 1.2)
        lean = 0.35 * u / a
        base = np.array([u, v - k * 0.5])
        tip = base + k * np.array([lean, 1.0])
        c.path((np.array([base, tip])) * (1, m) + (x, y), color=color, width=0.5)
        for f, sg in ((0.3, 1), (0.3, -1), (0.65, 1), (0.65, -1)):
            g = base + f * (tip - base)
            c.path(np.array([g, g + k * 0.42 * np.array([sg * 0.75 + lean, 0.55])]) * (1, m) + (x, y), color=color, width=0.45)


def drop(c, x, y, s=0.05):
    c.spline(np.array([(0, 1.5), (0.55, 0.3), (0.5, -0.5), (0, -0.8), (-0.5, -0.5), (-0.55, 0.3)]) * s + (x, y), closed=True, fill=PALE, color="ink", width=0.6)
