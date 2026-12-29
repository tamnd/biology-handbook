"""Helpers shared by the figures of B1, Chapter 2, "Microbes come from microbes": flasks, dust, microbes, dishes and a daisy."""

import math

import numpy as np

from bhb.figlib import MAIN, tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
BROTH = tint("accent", 0.88)
CLOUDY = tint("accent", 0.66)

STRAIGHT = [(0, 0.985), (0, 1.25), (0, 1.62)]
SHORT = [(0, 0.985), (0, 1.12), (0, 1.32)]
POINT = [(0, 0.985), (0, 1.25), (0, 1.62), (0, 1.90)]
SWAN = [(0, 0.985), (0.0, 1.30), (0.16, 1.72), (0.52, 1.88), (0.90, 1.66), (1.20, 1.18), (1.56, 0.92), (1.94, 1.10), (2.12, 1.46)]
CUT = [(0, 0.985), (0.0, 1.22), (0.03, 1.46)]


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


# ------------------------------------------------------------------------------------------------ the flask
def neck_line(neck):
    return sh.resample(sh.spline(neck, 16), n=90)


def level_cut(level, angle, n=60):
    """The part of the round body (radius 0.955) under a surface that is level on the page, in the frame of the flask."""
    r = 0.955
    a = math.asin(max(-1, min(1, level / r)))
    t = np.linspace(math.pi - a, 2 * math.pi + a, n)
    p = np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
    return sh.place(p, angle=-angle)


def flask(c, x, y, s, neck=SWAN, broth="clear", level=-0.22, angle=0.0, wide=(0.17, 0.075), closed=False, jag=False, width=1.0,
          seed=1, fill="white"):
    """A round flask with its middle at (x, y) and the radius s. neck is the line of the neck in units of the radius.
    Returns a function that places points of the frame of the flask on the page."""
    q = lambda p: sh.place(p, (x, y), angle, s)      # noqa: E731
    ln = neck_line(neck)
    u = np.linspace(0, 1, len(ln))
    h = wide[0] + (wide[1] - wide[0]) * np.clip(u * 1.6, 0, 1) if neck is SWAN else np.full(len(ln), wide[0])
    if neck is POINT:
        h = wide[0] * np.clip((1 - u) / 0.42, 0.02, 1) ** 0.8
    nr = sh.normals(ln)
    right, left = ln + nr * h[:, None], ln - nr * h[:, None]
    a = math.atan2(right[0, 1], right[0, 0])
    t = np.linspace(math.pi - a, 2 * math.pi + a, 90)
    body = np.stack([np.cos(t), np.sin(t)], axis=1)
    if jag:
        left = np.vstack([left, left[-1] + (0.07, 0.10)])
        right = np.vstack([right, right[-1] + (-0.03, -0.12)])
    out = np.vstack([left[::-1], body[1:-1], right])
    c.polygon(q(out), fill=fill, color=None)
    if broth:
        c.polygon(q(level_cut(level, angle)), fill=CLOUDY if broth == "cloudy" else BROTH, color=None)
        half = math.sqrt(0.955 ** 2 - level ** 2)
        c.path(q(sh.place([(-half, level), (half, level)], angle=-angle)), color="accent", width=0.8)
    if broth == "cloudy":
        rs = sh.rng("cloud", seed)
        p = np.stack([rs.uniform(-0.9, 0.9, 700), rs.uniform(-0.92, level - 0.05, 700)], axis=1)
        p = p[np.hypot(p[:, 0], p[:, 1]) < 0.88][:150]
        c.stipple(q(sh.place(p, angle=-angle)), 0.05 * s, color="accent", layer=MAIN)
    c.path(q(out), color="ink", width=width, closed=closed)
    if jag:
        c.path(q([left[-1], left[-1] + (0.08, -0.16), left[-1] + (0.15, -0.05), right[-1]]), color="ink", width=width)
    return q


def bend_dust(n=9, seed=2, spread=0.17):
    """Places of dust grains on the floor of the low bend, in the frame of the flask."""
    ln = neck_line(SWAN)
    k0 = int(np.argmin(np.where(np.arange(len(ln)) > 45, ln[:, 1], 9)))
    rs = sh.rng("dust", seed)
    out = []
    for i in range(n):
        k = int(np.clip(k0 + (i / max(n - 1, 1) - 0.5) * 2 * spread * 90, 0, 89))
        out.append(ln[k] + (0, -0.030 + 0.035 * rs.uniform(-1, 1)))
    return np.array(out)


def pool(q, up=0.30):
    """The outline of the liquid that stands in the low bend of a neck: q places the frame of the flask on the page."""
    p = q(neck_line(SWAN))
    k0 = 40 + int(np.argmin(p[40:80, 1]))
    top = p[k0, 1] + up
    a = k0 - next(i for i in range(k0) if p[k0 - i, 1] > top or i == k0 - 1)
    b = k0 + next(i for i in range(len(p) - k0) if p[k0 + i, 1] > top or k0 + i == len(p) - 1)
    ln, h = p[a:b + 1], 0.068 * float(np.hypot(*(q([(1, 0)])[0] - q([(0, 0)])[0])))
    nr = sh.normals(ln)
    r, m = ln + nr * h, ln - nr * h
    out = np.vstack([r, m[::-1]])
    out[:, 1] = np.minimum(out[:, 1], top)
    return out


def grains(c, pts, size, color=GREY, seed=1):
    """Dust grains with corners."""
    for k, p in enumerate(np.asarray(pts, float).reshape(-1, 2)):
        rs = sh.rng("grain", seed, k)
        t = np.linspace(0, 2 * math.pi, 6, endpoint=False) + rs.uniform(0, 1)
        r = size / 2 * rs.uniform(0.7, 1.2, 6)
        c.polygon(np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1), fill=color, color=None)


def flame(c, x, y, s):
    """A flame with its foot at (x, y) and the height s."""
    f = lambda k: [(x + k * a * s, y + k * b * s) for a, b in ((0, 0), (0.24, 0.12), (0.26, 0.38), (0.12, 0.66), (0.02, 1.0), (-0.10, 0.68), (-0.26, 0.40), (-0.24, 0.12))]      # noqa: E731
    c.spline(f(1), closed=True, fill=CLOUDY, color="accent", width=0.9)
    c.spline(f(0.5), closed=True, fill="white", color="accent", width=0.6)


# ------------------------------------------------------------------------------------------------ microbes
def rod(c, x, y, long, wide, angle=0.0, fill="accent", edge="ink", width=0.7):
    c.polygon(sh.place(sh.capsule(long, wide), (x, y), angle), fill=fill, color=edge, width=width)


def broken_rod(c, x, y, long, wide, angle=0.0):
    """A dead cell: pale, its outline open in two places."""
    p = sh.capsule(long, wide, n=60)
    c.polygon(sh.place(p, (x, y), angle), fill=FAINT, color=None)
    for a, b in ((3, 24), (33, 53)):
        c.path(sh.place(p[a:b], (x, y), angle), color="muted", width=0.8)


def spore(c, x, y, s, angle=0.0):
    """A spore with two thick coats."""
    c.polygon(sh.place(sh.blob(s, 0.72 * s, rough=0), (x, y), angle), fill=GREY, color="ink", width=0.8)
    c.polygon(sh.place(sh.blob(0.72 * s, 0.47 * s, rough=0), (x, y), angle), fill="white", color="ink", width=0.6)
    c.polygon(sh.place(sh.blob(0.45 * s, 0.24 * s, rough=0), (x, y), angle), fill="accent", color=None)


def coil(c, x, y, long, wide, angle=0.0, color="ink", width=1.4):
    u = np.linspace(-0.5, 0.5, 50)
    c.path(sh.place(np.stack([u * long, wide / 2 * np.sin(u * 2 * math.pi * 2.5)], axis=1), (x, y), angle), color=color, width=width)


def ball(c, x, y, r, fill="white", width=0.8):
    c.circle((x, y), r, fill=fill, color="ink", width=width)


def heap(n, reach, long, wide, seed, tilt=None, gap=1.12):
    """Places and angles for up to n rods that do not touch, inside a circle of the radius reach."""
    rs = sh.rng("heap", seed)
    done = []
    for _ in range(9000):
        if len(done) == n:
            break
        r, t = (reach - long * 0.42) * math.sqrt(rs.uniform()), rs.uniform(0, 2 * math.pi)
        a = rs.uniform(0, 180) if tilt is None else tilt + rs.normal() * 14
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        m = np.array([r * math.cos(t), r * math.sin(t)])
        dots = m + np.linspace(-0.5, 0.5, 5)[:, None] * (long - wide) * u
        if all(np.hypot(*(dots[:, None] - d[None]).reshape(-1, 2).T).min() > wide * gap for _, _, d in done):
            done.append((m, a, dots))
    return [(m, a) for m, a, _ in done]


# ------------------------------------------------------------------------------------------------ dish, daisy
def dish(c, x, y, r, width=1.0):
    c.circle((x, y), r, fill="white", color="ink", width=width)
    c.circle((x, y), 0.92 * r, fill=FAINT, color="muted", width=0.6)


def colonies(c, x, y, pts, r, fill="accent", width=0.6):
    for a, b in pts:
        c.circle((x + a, y + b), r, fill=fill, color="ink", width=width)


def daisy(c, x, y, s, lump=False, prick=False):
    """A daisy with its foot at (x, y) and the height s. The lump sits in the middle of the stem."""
    q = lambda p: sh.place(p, (x, y), 0, s)      # noqa: E731
    stem = sh.spline([(0, 0), (0.015, 0.3), (-0.01, 0.55), (0, 0.80)], 10)
    c.polygon(q(sh.tube(stem, 0.034)), fill=PALE, color="ink", width=0.8)
    leaf = 0.72 * sh.spline([(0, 0), (0.09, 0.055), (0.13, 0.045), (0.19, 0.105), (0.23, 0.09), (0.33, 0.13), (0.27, 0.03), (0.21, 0.03), (0.16, -0.02), (0.09, -0.01)], 5, closed=True)
    for h, m, k in ((0.10, 1, 1.0), (0.16, -1, 0.95), (0.63, -1, 0.55), (0.30, 1, 0.62) if not (lump or prick) else (0.66, 1, 0.5)):
        c.polygon(q(leaf * k * (m, 1) + (0.012 * m, h)), fill=PALE, color="ink", width=0.7)
    if lump:
        c.polygon(q(sh.blob(0.082, 0.092, rough=0.10, rs=sh.rng("lump", 4), n=60, modes=(3, 8)) + (0.035, 0.41)), fill=CLOUDY, color="ink", width=0.9)
    if prick:
        c.path(q([(0.005, 0.385), (0.005, 0.435)]), color="ink", width=1.6)
    for k in range(13):
        a = 360 / 13 * k + 5
        c.polygon(q(sh.place(sh.blob(0.055, 0.021, rough=0) + (0.092, 0), (0, 0.86), a)), fill="white", color="ink", width=0.7)
    c.circle(q([(0, 0.86)])[0], 0.045 * s, fill=GREY, color="ink", width=0.7)


def lens(c, p, x, y, r, width=0.7):
    """A round enlarged view at (x, y) of the place p, with two thin lines."""
    d = np.array([x, y]) - np.asarray(p, float)
    far = math.hypot(*d)
    a, b = math.atan2(d[1], d[0]), math.acos(min(1, r / far))
    for m in (1, -1):
        t = a + math.pi + m * b
        c.path([p, (x + r * math.cos(t), y + r * math.sin(t))], color="muted", width=width)
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
