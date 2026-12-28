"""Helpers shared by the figures of F12, Chapter 5, "A pot on the window". One unit of a drawing is one inch on the page.

The window is at the left in each drawing, so the light comes from the left. A leaf is drawn from its foot (0, 0) to its tip (1, 0), and `put` moves,
turns and scales it. Forms after living plants: basil has pairs of egg-shaped leaves, each pair crossed over the one below; the golden pothos has
heart-shaped leaves one by one on a trailing stem.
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


# ------------------------------------------------------------------------------------------------ leaves and plants
EGG = [(0, 0), (0.16, 0.17), (0.42, 0.27), (0.72, 0.19), (0.92, 0.07), (1.0, 0.0)]
HEART = [(0.06, 0.0), (-0.05, 0.12), (0.02, 0.29), (0.24, 0.36), (0.52, 0.28), (0.80, 0.11), (1.0, 0.0)]


def leaf(c, at, angle, s, fill=LEAF, form=None, width=0.6, veins=2):
    """One leaf with its foot at `at`, its tip towards `angle` and the length s."""
    half = np.array(form or EGG)
    up = sh.spline(half, 6)
    out = np.vstack([up, (up * [1, -1])[::-1][1:-1]])
    q = put(at, s, angle)
    c.polygon(q(out), fill=fill, color="ink", width=width)
    c.path(q([(half[0][0], 0), (0.90, 0)]), color=STEM, width=0.7)
    for k in range(veins):
        x = 0.24 + 0.24 * k
        for m in (1, -1):
            c.path(q([(x, 0), (x + 0.16, m * 0.13)]), color=STEM, width=0.4)


def basil(c, stem, s=0.42, pairs=4, droop=0.0, yellow=0, start=0.30, hang=False):
    """A basil: a stem through the points `stem`, with pairs of leaves. `droop` turns the leaves down by so many degrees; with
    `hang` they all hang."""
    p = curve(stem, 101)
    stroke(c, p, color=STEM, width=2.2)
    todo = []
    for k in range(pairs):
        i = int(round(100 * (start + (0.97 - start) * k / max(pairs - 1, 1))))
        t = p[min(i + 3, 100)] - p[max(i - 3, 0)]
        a = np.degrees(np.arctan2(t[1], t[0]))
        size = s * (1.0 - 0.16 * k)
        spread = 78 - 11 * k + droop
        todo.append((k, p[i], a, size, spread))
    for k, at, a, size, spread in todo:
        if hang:
            for m in (1, -1):
                leaf(c, at, -90 + m * (38 - 6 * k), size, fill=LEAF if k % 2 else LEAF2)
            continue
        for m in (1, -1):
            down = k == 0 and yellow and m == -1
            leaf(c, at, a + m * (spread + (34 if down else 0)), size * (0.92 if down else 1), fill=YELLOW if down else (LEAF if k % 2 else LEAF2))
        if k:
            for m in (1, -1):
                leaf(c, at, a + m * (spread * 0.42), size * 0.55, fill=LEAF2 if k % 2 else LEAF, veins=1)
    if hang:
        return
    leaf(c, p[100], np.degrees(np.arctan2(*(p[100] - p[95])[::-1])), s * 0.34, fill=LEAF2, veins=0)


def pot(c, x, y, top=0.62, base=0.44, high=0.56, rim=0.12, saucer=True):
    """A closed clay pot; (x, y) is the middle of its foot. Gives the height of the rim."""
    if saucer:
        c.polygon([(x - base * 0.72, y), (x + base * 0.72, y), (x + base * 0.86, y + 0.07), (x - base * 0.86, y + 0.07)], fill=POT_DARK, color="ink", width=0.7)
        y += 0.03
    c.polygon([(x - base / 2, y), (x + base / 2, y), (x + top / 2, y + high), (x - top / 2, y + high)], fill=POT, color="ink", width=0.9)
    c.polygon([(x - top / 2 - 0.04, y + high - rim), (x + top / 2 + 0.04, y + high - rim), (x + top / 2 + 0.04, y + high), (x - top / 2 - 0.04, y + high)],
              fill=POT_DARK, color="ink", width=0.9)
    return y + high


def cut_pot(c, x, y, top, base, high, wall=0.06, hole=True, fill=SOIL):
    """A pot cut open. Gives the inner outline as (left foot, right foot, right top, left top)."""
    b, t = base / 2, top / 2
    inner = [(x - b, y + wall), (x + b, y + wall), (x + t, y + high), (x - t, y + high)]
    if fill:
        c.polygon(inner, fill=fill, color=None)
    for m in (1, -1):
        c.polygon([(x + m * b, y + wall), (x + m * t, y + high), (x + m * (t + 0.05), y + high), (x + m * (t + 0.05), y + high + 0.03), (x + m * (t + wall + 0.05), y + high + 0.03),
                   (x + m * (t + wall + 0.05), y + high - 0.13), (x + m * (t + wall - 0.015), y + high - 0.13), (x + m * (b + wall), y)], fill=POT_DARK, color="ink", width=0.8)
        g = 0.09 if hole else 0.0
        c.polygon([(x + m * g, y), (x + m * (b + wall), y), (x + m * b, y + wall), (x + m * g, y + wall)], fill=POT_DARK, color="ink" if hole else None, width=0.8)
    if not hole:
        c.path([(x - b - wall, y), (x + b + wall, y)], color="ink", width=0.8)
        c.path([(x - b, y + wall), (x + b, y + wall)], color="ink", width=0.8)
    return inner


def roots(c, x, y, wide, down, key, n=6, color=ROOT, width=2.0, edge="ink", short=1.0):
    """A spray of n main roots from (x, y), as wide as `wide` and as low as `down`, with side roots."""
    rs = sh.rng("roots", key)
    lines = []
    for k in range(n):
        f = (k + 0.5) / n * 2 - 1
        d = down * (1 - 0.35 * abs(f)) * short * rs.uniform(0.85, 1.0)
        end = (x + f * wide / 2 * short, y - d)
        mid = (x + f * wide * 0.36 * short + rs.uniform(-0.03, 0.03), y - d * 0.48)
        p = curve([(x + 0.02 * f, y), (x + f * wide * 0.17, y - d * 0.17), mid, end], 41)
        lines.append((p, width))
        for i in (12, 19, 26, 33):
            m = 1 if (i + k) % 2 else -1
            g = p[i]
            L = 0.17 * short * rs.uniform(0.7, 1.1) * down
            e = g + np.array([m * L * 0.8, -L * 0.8])
            lines.append((curve([g, g + np.array([m * L * 0.45, -L * 0.25]), e], 13), width * 0.55))
    if edge:
        for p, wd in lines:
            stroke(c, p, color=edge, width=wd + 0.9)
    for p, wd in lines:
        stroke(c, p, color=color, width=wd)
    return lines


def crumbs(x, y, base, top, high, key, r=(0.055, 0.10), gap=0.02, tries=6000):
    """Round crumbs that lie in a pot with the inner foot `base`, the inner top `top` and the height `high`: (x, y, r) of each."""
    rs = sh.rng("crumbs", key)
    out = []
    for i in range(tries):
        rad = r[1] - (r[1] - r[0]) * min(1.0, i / (0.55 * tries))
        py = rs.uniform(y + rad + 0.01, y + high - rad - 0.01)
        half = (base + (top - base) * (py - y) / high) / 2 - rad - 0.02
        px = x + rs.uniform(-half, half)
        if all((px - a) ** 2 + (py - b) ** 2 >= (rad + q + gap) ** 2 for a, b, q in out):
            out.append((px, py, rad))
    return out


def crumb(c, x, y, r, i, wet=0.0, fill=CRUMB):
    rs = sh.rng("crumb", i)
    if wet:
        c.polygon(sh.blob(r + wet, r + wet, rough=0.05, rs=sh.rng("crumb", i), n=20) + [x, y], fill=WET, color=None)
    c.polygon(sh.blob(r, r, rough=0.09, rs=rs, n=18) + [x, y], fill=fill, color=None)


def drop(c, x, y, s=0.08):
    p = sh.spline([(0, 1.1), (0.42, 0.25), (0.5, -0.2), (0.3, -0.55), (0, -0.66), (-0.3, -0.55), (-0.5, -0.2), (-0.42, 0.25)], 5, closed=True)
    c.polygon(p * s + [x, y], fill=WATER, color=None)


def sun(c, x, y, r=0.16, rays=10):
    for k in range(rays):
        a = 2 * np.pi * k / rays
        c.path([(x + 1.35 * r * np.cos(a), y + 1.35 * r * np.sin(a)), (x + 1.85 * r * np.cos(a), y + 1.85 * r * np.sin(a))], color=SUN, width=1.6)
    c.polygon(oval(x, y, r), fill=SUN, color=None)


def soil(c, x, y, base, top, high, key, coat=0.018, water=None, r=(0.05, 0.095), gap=0.045):
    """Crumbs in a pot, each with a coat of water of the thickness `coat`; `water` fills the room between them."""
    ground = [(x - base / 2, y), (x + base / 2, y), (x + top / 2, y + high), (x - top / 2, y + high)]
    c.polygon(ground, fill=water or "white", color=None)
    for i, (px, py, rad) in enumerate(crumbs(x, y, base, top, high, key, r, gap)):
        crumb(c, px, py, rad, i, wet=coat)
    return ground


def light(c, x, y, n=3, gap=0.22, length=0.5, tilt=-0.10, width=2.2):
    """Arrows of light from the left, one above the other."""
    for k in range(n):
        c.path([(x, y - k * gap), (x + length, y - k * gap + tilt)], color=SUN, width=width, arrow="->")
