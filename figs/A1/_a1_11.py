"""Helpers shared by the figures of A1, Chapter 11, "Insects at a glance". One unit of a drawing is one inch on the page.

Each animal is drawn from points in its own box, about one unit long, and `put` moves, turns and scales it. An animal from
the side looks to the right, and an animal from above has its head at the top.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)
CLEAR = tint("muted", 0.93)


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


def curve(pts, n=80):
    """A smooth line through the points with n equal steps."""
    p = sh.spline(list(pts), 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def part(p, a, b):
    """The piece of an even line between the shares a and b of its length."""
    n = len(p) - 1
    return p[int(round(a * n)):int(round(b * n)) + 1]


# ------------------------------------------------------------------------------------------------ the ladybird
def ladybird_side(c, q, k=1.0, legs=True):
    """The adult from the side, 1 long, head at the right, feet at y = -0.12. k scales the widths of the lines."""
    if legs:
        for x, d in ((-0.16, -0.07), (0.08, 0.02), (0.27, 0.08)):
            line(c, *q([(x, 0.04), (x + d * 0.5 + 0.02, -0.05), (x + d, -0.12), (x + d + 0.05, -0.12)]), width=1.5 * k)
    line(c, *q([(0.47, 0.16), (0.56, 0.20), (0.62, 0.17)]), width=1.0 * k)
    c.polygon(q(closed((0.40, 0.03), (0.52, 0.05), (0.54, 0.14), (0.46, 0.20), (0.36, 0.16))), fill=DARK, color="ink", width=0.7 * k)
    c.polygon(q(closed((0.26, 0.0), (0.42, 0.02), (0.46, 0.16), (0.36, 0.28), (0.24, 0.30))), fill=DARK, color="ink", width=0.7 * k)
    c.polygon(q(closed((0.385, 0.10), (0.43, 0.12), (0.42, 0.20), (0.37, 0.22), n=5)), fill="white", color=None)
    c.polygon(q(closed((-0.50, -0.01), (-0.44, 0.18), (-0.28, 0.34), (-0.04, 0.41), (0.16, 0.37), (0.28, 0.25), (0.31, 0.08), (0.27, 0.0), (0.0, -0.03), (-0.30, -0.04))),
              fill=RED, color="ink", width=0.9 * k)
    for x, y, r in ((0.09, 0.22, 0.065), (-0.16, 0.12, 0.07), (-0.26, 0.26, 0.055)):
        c.polygon(q(oval(x, y, r, r * 0.95)), fill="ink", color=None)


def spotted_lid(c, q, m, turn, k=1.0):
    """One lid of the ladybird from above, turned out round its front corner by `turn` degrees."""
    p = closed((0.02, 0.0), (0.20, 0.02), (0.32, -0.14), (0.34, -0.36), (0.22, -0.60), (0.03, -0.72), (0.0, -0.40), (0.0, -0.10))
    f = lambda v: q(sh.place(v, (0.03, 0.0), turn) * [m, 1])
    c.polygon(f(p), fill=RED, color="ink", width=0.9 * k)
    for x, y in ((0.19, -0.18), (0.10, -0.42), (0.24, -0.40)):
        c.polygon(f(oval(x, y, 0.058)), fill="ink", color=None)


def ladybird_open(c, q, k=1.0):
    """The ladybird from above with its lids swung out and its wings spread, body 1 long, head at the top."""
    for m in (1, -1):
        for a, b in (((0.14, 0.34), (0.34, 0.50)), ((0.20, 0.16), (0.48, 0.10)), ((0.18, -0.02), (0.40, -0.26))):
            line(c, *q(np.array([a, b, (b[0] + 0.04, b[1] - 0.05)]) * [m, 1]), width=1.3 * k)
        wing = closed((0.12, 0.10), (0.40, 0.10), (0.92, 0.02), (1.22, -0.16), (1.18, -0.34), (0.86, -0.44), (0.50, -0.36), (0.18, -0.14)) * [m, 1]
        c.polygon(q(wing), fill=CLEAR, color="ink", width=0.8 * k)
        for v in ([(0.14, 0.05), (0.60, 0.0), (1.12, -0.18)], [(0.14, 0.0), (0.56, -0.12), (0.98, -0.34)], [(0.16, -0.06), (0.42, -0.20), (0.62, -0.36)]):
            line(c, *q(np.array(v) * [m, 1]), width=0.5 * k)
        line(c, *q(np.array([(0.05, 0.56), (0.12, 0.64), (0.19, 0.63)]) * [m, 1]), width=1.0 * k)
    c.polygon(q(mirror([(0, 0.24), (0.20, 0.18), (0.27, -0.04), (0.23, -0.28), (0.10, -0.46), (0, -0.49)])), fill=GREY, color="ink", width=0.9 * k)
    for y, a in ((0.02, 0.265), (-0.10, 0.26), (-0.21, 0.24), (-0.32, 0.19)):
        c.path(q([(-a, y), (0, y - 0.03), (a, y)]), color="ink", width=0.5 * k)
    f = lambda v: q(np.asarray(v, float) + np.array([0, 0.26]))
    for m in (1, -1):
        spotted_lid(c, f, m, 74, k)
    c.polygon(q(oval(0, 0.53, 0.13, 0.09)), fill=DARK, color="ink", width=0.7 * k)
    c.polygon(q(mirror([(0, 0.49), (0.18, 0.47), (0.27, 0.36), (0.22, 0.25), (0, 0.21)])), fill=DARK, color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.19, 0.39, 0.045, 0.055, n=20)), fill="white", color=None)


def grub(c, q, k=1.0):
    """The larva of the ladybird from the side, 1 long, head at the right."""
    for x, d in ((0.12, -0.05), (0.22, 0.02), (0.32, 0.08)):
        for e in (0.0, 0.035):
            line(c, *q([(x + e, -0.02), (x + d * 0.6 + e, -0.11), (x + d + e, -0.17), (x + d + e + 0.03, -0.17)]), width=1.3 * k)
    x = np.linspace(-0.5, 0.40, 60)
    t = (x + 0.5) / 0.9
    wide = 0.05 + 0.24 * np.sin(np.pi * np.clip(t, 0, 1) ** 0.85) ** 0.75 * (0.7 + 0.3 * t)
    y = 0.02 + 0.02 * np.sin(np.pi * t)
    c.polygon(q(sh.tube(np.stack([x, y], axis=1), wide)), fill=GREY, color="ink", width=0.9 * k)
    for u in np.linspace(-0.40, 0.30, 9):
        h = float(np.interp(u, x, wide)) / 2
        c.path(q([(u, 0.03 - h * 0.98), (u - 0.015, 0.03), (u, 0.03 + h * 0.98)]), color="ink", width=0.5 * k)
        line(c, *q([(u + 0.04, 0.03 + h), (u + 0.03, 0.03 + h + 0.035)]), width=0.8 * k)
    for u in (-0.04, 0.14):
        c.polygon(q(oval(u, 0.09, 0.04, 0.03, n=20)), fill=RED, color="ink", width=0.4 * k)
    c.polygon(q(oval(0.44, 0.02, 0.075, 0.065)), fill=DARK, color="ink", width=0.8 * k)
    line(c, *q([(0.49, 0.05), (0.545, 0.07)]), width=0.9 * k)


def round_pupa(c, q, k=1.0):
    """The pupa of the ladybird from the side, 1 long, fixed with its left end to the ground y = -0.2."""
    c.polygon(q(closed((-0.50, -0.20), (-0.42, -0.04), (-0.36, -0.20), n=6)), fill=DARK, color="ink", width=0.6 * k)
    c.polygon(q(closed((-0.44, -0.12), (-0.34, 0.12), (-0.10, 0.27), (0.18, 0.27), (0.40, 0.13), (0.47, -0.06), (0.36, -0.17), (0.0, -0.19), (-0.30, -0.18))),
              fill=RED, color="ink", width=0.9 * k)
    for x, a, b in ((-0.30, -0.17, 0.15), (-0.20, -0.18, 0.21), (-0.09, -0.19, 0.265)):
        line(c, *q([(x, a), (x - 0.035, (a + b) / 2), (x + 0.02, b)]), width=0.6 * k)
    c.polygon(q(closed((0.02, 0.10), (0.18, 0.07), (0.20, -0.08), (0.08, -0.16), (-0.03, -0.06))), fill=tint("accent", 0.62), color="ink", width=0.7 * k)
    for x, y in ((-0.25, 0.04), (-0.13, 0.10), (0.24, 0.16), (0.34, 0.03)):
        c.polygon(q(oval(x, y, 0.035, n=20)), fill="ink", color=None)


def egg_group(c, q, n=7, k=1.0):
    """Upright eggs of the ladybird, one step of 0.2 apart, standing on y = 0."""
    for i in range(n):
        x = 0.17 * (i - (n - 1) / 2)
        c.polygon(q(closed((x, 0.0), (x + 0.065, 0.12), (x + 0.055, 0.28), (x, 0.38), (x - 0.055, 0.28), (x - 0.065, 0.12), n=5)), fill=SHADE, color="ink", width=0.7 * k)


# ------------------------------------------------------------------------------------------------ the shield bug
def bug_eggs(c, q, k=1.0):
    """A group of round eggs from above, as on the underside of a leaf."""
    for j, n in enumerate((3, 4, 3)):
        for i in range(n):
            c.polygon(q(oval(0.2 * (i - (n - 1) / 2), 0.175 * (1 - j), 0.095, n=30)), fill=PALE, color="ink", width=0.8 * k)
            c.polygon(q(oval(0.2 * (i - (n - 1) / 2), 0.175 * (1 - j), 0.05, n=24)), fill="white", color="ink", width=0.4 * k)


def bug_legs(c, q, k=1.0, s=1.0):
    for m in (1, -1):
        for a, b, d in (((0.16, 0.20), (0.36, 0.34), (0.40, 0.46)), ((0.22, 0.06), (0.44, 0.06), (0.54, -0.04)), ((0.20, -0.08), (0.42, -0.18), (0.48, -0.36))):
            line(c, *q(np.array([a, b, d]) * [m * s, s]), width=1.3 * k)
        line(c, *q(np.array([(0.05, 0.42), (0.14, 0.55), (0.28, 0.62)]) * [m * s, s]), width=1.1 * k)


def shield_bug(c, q, k=1.0):
    """The adult from above, 1 long, head at the top."""
    bug_legs(c, q, k)
    c.polygon(q(mirror([(0, 0.48), (0.07, 0.46), (0.11, 0.36), (0.10, 0.28), (0, 0.27)])), fill=PALE, color="ink", width=0.8 * k)
    c.polygon(q(mirror([(0, 0.20), (0.26, 0.14), (0.31, -0.06), (0.26, -0.30), (0.13, -0.47), (0, -0.50)])), fill=PALE, color="ink", width=0.9 * k)
    c.polygon(q(mirror([(0, -0.12), (0.16, -0.18), (0.20, -0.30), (0.12, -0.45), (0, -0.49)])), fill=GREY, color="ink", width=0.7 * k)
    c.polygon(q(mirror([(0, 0.33), (0.12, 0.32), (0.32, 0.17), (0.24, 0.11), (0, 0.10)])), fill=PALE, color="ink", width=0.9 * k)
    c.polygon(q(mirror([(0, 0.10), (0.16, 0.10), (0.06, -0.16), (0, -0.24)])), fill="white", color="ink", width=0.8 * k)


def nymph(c, q, k=1.0):
    """The young bug from above: round, with no pads."""
    bug_legs(c, q, k, 0.9)
    c.polygon(q(mirror([(0, 0.42), (0.07, 0.40), (0.11, 0.32), (0.08, 0.24), (0, 0.23)])), fill=GREY, color="ink", width=0.8 * k)
    c.polygon(q(oval(0, -0.06, 0.29, 0.31)), fill=PALE, color="ink", width=0.9 * k)
    c.polygon(q(mirror([(0, 0.28), (0.14, 0.24), (0.24, 0.10), (0, 0.05)])), fill=GREY, color="ink", width=0.7 * k)
    for y in (-0.06, -0.17):
        c.polygon(q(oval(0, y, 0.08, 0.035, n=24)), fill=GREY, color=None)


def padded(c, q, k=1.0):
    """The young bug in its last skin, with two short wing pads in the accent."""
    bug_legs(c, q, k, 0.96)
    c.polygon(q(mirror([(0, 0.45), (0.07, 0.43), (0.11, 0.34), (0.09, 0.26), (0, 0.25)])), fill=PALE, color="ink", width=0.8 * k)
    c.polygon(q(mirror([(0, 0.16), (0.24, 0.10), (0.32, -0.10), (0.25, -0.32), (0.11, -0.43), (0, -0.45)])), fill=PALE, color="ink", width=0.9 * k)
    for y, a in ((-0.20, 0.30), (-0.29, 0.26), (-0.37, 0.18)):
        c.path(q([(-a, y), (0, y - 0.03), (a, y)]), color="ink", width=0.5 * k)
    for m in (1, -1):
        c.polygon(q(closed((0.09, 0.10), (0.27, 0.12), (0.31, -0.02), (0.25, -0.16), (0.16, -0.06), n=6) * [m, 1]), fill=RED, color="ink", width=0.8 * k)
    c.polygon(q(mirror([(0, 0.30), (0.12, 0.29), (0.29, 0.14), (0.22, 0.09), (0, 0.08)])), fill=PALE, color="ink", width=0.9 * k)


# ------------------------------------------------------------------------------------------------ a beetle without lids
def bare_beetle(c, q, k=1.0, fill=PALE):
    """A beetle from above with its lids and wings taken away: head, three segments of thorax, eight of the abdomen. 1 long."""
    for m in (1, -1):
        for a, b, d, e in (((0.10, 0.24), (0.27, 0.36), (0.33, 0.49), (0.37, 0.53)), ((0.13, 0.11), (0.33, 0.12), (0.41, 0.0), (0.46, -0.04)),
                           ((0.12, 0.0), (0.31, -0.10), (0.36, -0.32), (0.40, -0.40))):
            line(c, *q(np.array([a, b, d, e]) * [m, 1]), width=1.5 * k)
        line(c, *q(np.array([(0.05, 0.45), (0.11, 0.54), (0.20, 0.62), (0.29, 0.64)]) * [m, 1]), width=1.0 * k)
        c.polygon(q(closed((0.01, 0.52), (0.05, 0.49), (0.05, 0.45), (0.0, 0.46), n=4) * [m, 1]), fill=GREY, color="ink", width=0.5 * k)
    c.polygon(q(mirror([(0, 0.48), (0.07, 0.47), (0.105, 0.40), (0.08, 0.33), (0, 0.32)])), fill=fill, color="ink", width=0.9 * k)
    for m in (1, -1):
        c.polygon(q(oval(m * 0.09, 0.41, 0.025, 0.035, n=20)), fill="ink", color=None)
    c.polygon(q(mirror([(0, 0.02), (0.15, 0.01), (0.21, -0.12), (0.20, -0.28), (0.12, -0.44), (0, -0.50)])), fill=fill, color="ink", width=0.9 * k)
    for y, a in RINGS:
        c.path(q([(-a, y), (0, y - 0.012), (a, y)]), color="ink", width=0.5 * k)
    c.polygon(q(mirror([(0, 0.20), (0.14, 0.19), (0.18, 0.11), (0.17, 0.02), (0.10, -0.02), (0, -0.02)])), fill=fill, color="ink", width=0.9 * k)
    c.path(q([(-0.18, 0.10), (0.18, 0.10)]), color="ink", width=0.6 * k)
    c.polygon(q(mirror([(0, 0.34), (0.12, 0.33), (0.16, 0.26), (0.13, 0.19), (0, 0.18)])), fill=fill, color="ink", width=0.9 * k)


RINGS = [(-0.075, 0.195), (-0.135, 0.21), (-0.195, 0.212), (-0.255, 0.205), (-0.315, 0.187), (-0.375, 0.158), (-0.435, 0.115)]


# ------------------------------------------------------------------------------------------------ caterpillar and moth pupa
def caterpillar(c, line_, wide=0.3, first=0.0, last=1.0, rings=12, k=1.0, face=True, fill=PALE):
    """A caterpillar on an even line from the head (start) to the rear, or its piece between two shares of its length."""
    p = np.asarray(line_, float)
    t = np.linspace(0, 1, len(p))
    ww = wide * (0.80 + 0.28 * np.sin(np.pi * np.clip(t, 0.02, 0.98)) ** 0.6)
    nr = sh.normals(p)
    if nr[len(p) // 2][1] < 0:
        nr = -nr
    at = lambda u: int(round(np.clip(u, 0, 1) * (len(p) - 1)))
    for j in range(rings):
        u = (j + 0.5) / rings
        if not first <= u <= last:
            continue
        i = at(u)
        low, up = p[i] - nr[i] * ww[i] * 0.46, p[i] + nr[i] * ww[i] * 0.5
        if j in (0, 1, 2):
            line(c, low, low + (-0.02 * wide, -0.16 * wide), low + (0.06 * wide, -0.30 * wide), width=1.4 * k)
        if j in (5, 6, 7, 8, 11):
            c.polygon(oval(low[0], low[1] - 0.05 * wide, 0.13 * wide, 0.20 * wide, n=24), fill=fill, color="ink", width=0.8 * k)
        for d in (-0.13, 0.05):
            c.path([up, up + np.array([d * wide, 0.28 * wide])], color="ink", width=0.5 * k)
    a, b = at(first), at(last)
    c.polygon(sh.tube(p[a:b + 1], ww[a:b + 1]), fill=fill, color="ink", width=0.9 * k)
    for j in range(1, rings):
        if first + 0.02 < j / rings < last - 0.02:
            i = at(j / rings)
            c.path([p[i] - nr[i] * ww[i] * 0.5, p[i] + nr[i] * ww[i] * 0.5], color="ink", width=0.5 * k)
    if face and first == 0:
        c.polygon(oval(*(p[0] + np.array([-0.10 * wide, 0])), 0.36 * wide, 0.42 * wide), fill=GREY, color="ink", width=0.8 * k)


def moth_pupa(c, x0, x1, y, wide=0.34, first=0.0, last=1.0, k=1.0, fill=RED):
    """The pupa of a moth, lying, with its head at the left (x0) and its rear at the right (x1), or a piece of it."""
    u = np.linspace(0, 1, 90)
    r = wide / 2 * np.where(u < 0.34, np.sqrt(np.clip(1 - ((0.34 - u) / 0.34) ** 2, 0, 1)), 1 - ((np.clip(u, 0.34, 1) - 0.34) / 0.66) ** 1.7)
    keep = (u >= first) & (u <= last)
    x = x0 + (x1 - x0) * u
    f = lambda v: float(np.interp(v, u, r))
    p = np.vstack([np.stack([x, y + r], axis=1)[keep], np.stack([x, y - r], axis=1)[keep][::-1]])
    c.polygon(p, fill=fill, color="ink", width=0.9 * k)
    for v in np.linspace(0.44, 0.92, 8):
        if first < v < last - 0.02:
            c.path([(x0 + (x1 - x0) * v, y - f(v)), (x0 + (x1 - x0) * (v + 0.015), y), (x0 + (x1 - x0) * v, y + f(v))], color="ink", width=0.6 * k)
    if first < 0.05:
        e = min(last, 0.62)
        line(c, *[(x0 + (x1 - x0) * v, y + o) for v, o in ((0.12, 0.04 * wide), (0.28, -0.02 * wide), (0.42, -0.14 * wide), (min(e, 0.50), -0.30 * wide))], width=0.7 * k)


# ------------------------------------------------------------------------------------------------ small pictures for trees and maps
def tip_legs(c, q, xs, d=0.12, k=1.0, col=GREY):
    for x in xs:
        c.path(q([(x, -0.03), (x - 0.03, -0.03 - d * 0.6), (x + 0.03, -0.03 - d)]), color=col, width=0.9 * k)


def shrimp(c, q, k=1.0):
    p = curve([(-0.46, -0.10), (-0.30, 0.06), (0.0, 0.10), (0.30, 0.04)], 40)
    for x in np.linspace(-0.28, 0.24, 9):
        c.path(q([(x, 0.02), (x - 0.05, -0.15)]), color=GREY, width=0.9 * k)
    c.polygon(q(sh.tube(p, np.linspace(0.07, 0.17, 40))), fill=GREY, color=None)
    for b in ((0.62, 0.16), (0.62, 0.02)):
        line(c, *q([(0.30, 0.06), (0.46, 0.10), b]), color=GREY, width=0.8 * k)
    c.path(q([(-0.46, -0.10), (-0.58, -0.14)]), color=GREY, width=2.0 * k)


def tiptail(c, q, k=1.0):
    """A springtail from the side."""
    tip_legs(c, q, (0.0, 0.10, 0.20), 0.14, k)
    c.polygon(q(sh.tube(curve([(-0.40, 0.0), (0.0, 0.04), (0.20, 0.03)], 30), np.linspace(0.12, 0.17, 30))), fill=GREY, color=None)
    c.polygon(q(oval(0.31, 0.05, 0.09, 0.08)), fill=GREY, color=None)
    line(c, *q([(0.36, 0.10), (0.46, 0.20), (0.56, 0.18)]), color=GREY, width=1.0 * k)
    line(c, *q([(-0.30, -0.04), (-0.18, -0.15), (-0.36, -0.20), (-0.50, -0.18)]), color=GREY, width=1.2 * k)


def silverfish(c, q, k=1.0):
    """From above, head at the right."""
    p = np.stack([np.linspace(-0.36, 0.36, 40), np.zeros(40)], axis=1)
    for m in (1, -1):
        for x, d in ((0.05, -0.05), (0.15, 0.0), (0.24, 0.05)):
            c.path(q([(x, 0), (x + d, m * 0.17)]), color=GREY, width=0.9 * k)
        line(c, *q([(0.36, m * 0.02), (0.50, m * 0.07), (0.66, m * 0.05)]), color=GREY, width=0.8 * k)
        line(c, *q([(-0.36, 0), (-0.48, m * 0.05), (-0.60, m * 0.13)]), color=GREY, width=0.8 * k)
    c.path(q([(-0.36, 0), (-0.64, 0)]), color=GREY, width=0.8 * k)
    c.polygon(q(sh.tube(p, np.linspace(0.05, 0.20, 40))), fill=GREY, color=None)


def mayfly(c, q, k=1.0):
    tip_legs(c, q, (0.10, 0.18, 0.26), 0.12, k)
    c.polygon(q(closed((0.12, 0.05), (-0.10, 0.34), (-0.02, 0.44), (0.18, 0.40), (0.24, 0.06), n=6)), fill="white", color=GREY, width=1.0 * k)
    line(c, *q([(0.16, 0.06), (0.06, 0.40)]), color=GREY, width=0.5 * k)
    c.polygon(q(sh.tube(curve([(-0.26, 0.09), (0.0, 0.03), (0.30, 0.03)], 30), np.linspace(0.05, 0.13, 30))), fill=GREY, color=None)
    for a in (0.30, 0.20, 0.12):
        line(c, *q([(-0.26, 0.09), (-0.42, 0.06 + a * 0.5), (-0.60, a)]), color=GREY, width=0.7 * k)


def dragonfly(c, q, k=1.0):
    """From above, head at the right."""
    for m in (1, -1):
        for a, b in (((0.20, 0.0), (0.30, 0.46)), ((0.10, 0.0), (-0.06, 0.45))):
            a, b = np.array(a), np.array(b)
            t = np.linspace(0, 1, 20)[:, None]
            c.polygon(q(sh.tube(a + (b - a) * t, 0.05 + 0.10 * np.sin(np.pi * t[:, 0] * 0.8)) * [1, m]), fill="white", color=GREY, width=0.9 * k)
    c.path(q([(-0.58, 0), (0.10, 0)]), color=GREY, width=2.4 * k)
    c.polygon(q(oval(0.17, 0, 0.12, 0.075)), fill=GREY, color=None)
    c.polygon(q(oval(0.33, 0, 0.055, 0.09)), fill=GREY, color=None)


def grasshopper(c, q, k=1.0):
    tip_legs(c, q, (0.12, 0.24), 0.16, k)
    c.polygon(q(sh.tube(curve([(-0.44, 0.02), (0.0, 0.03), (0.28, 0.05)], 30), np.linspace(0.07, 0.17, 30))), fill=GREY, color=None)
    c.polygon(q(closed((0.29, 0.13), (0.40, 0.10), (0.38, -0.06), (0.29, -0.03), n=5)), fill=GREY, color=None)
    line(c, *q([(0.36, 0.11), (0.48, 0.20), (0.60, 0.20)]), color=GREY, width=0.8 * k)
    c.path(q([(0.04, -0.02), (-0.24, 0.24)]), color=GREY, width=2.6 * k)
    c.path(q([(-0.24, 0.24), (-0.34, -0.19), (-0.42, -0.19)]), color=GREY, width=1.1 * k)


def tip_bug(c, q, k=1.0):
    """A shield bug from the side with its needle under the head."""
    tip_legs(c, q, (-0.10, 0.06, 0.20), 0.14, k)
    c.polygon(q(closed((-0.42, 0.0), (-0.16, 0.16), (0.14, 0.18), (0.30, 0.08), (0.40, 0.02), (0.30, -0.04), (0.0, -0.05), (-0.30, -0.04))), fill=GREY, color=None)
    c.path(q([(0.36, 0.0), (0.28, -0.16)]), color=GREY, width=1.2 * k)
    line(c, *q([(0.38, 0.04), (0.48, 0.12), (0.58, 0.08)]), color=GREY, width=0.8 * k)


def wasp(c, q, k=1.0):
    tip_legs(c, q, (0.08, 0.16, 0.24), 0.15, k)
    for a, b in (((0.10, 0.10), (-0.34, 0.34)), ((0.06, 0.08), (-0.26, 0.20))):
        t = np.linspace(0, 1, 20)[:, None]
        a, b = np.array(a), np.array(b)
        c.polygon(q(sh.tube(a + (b - a) * t, 0.03 + 0.09 * np.sin(np.pi * t[:, 0] * 0.8))), fill="white", color=GREY, width=0.8 * k)
    c.polygon(q(closed((0.0, 0.03), (-0.14, 0.10), (-0.32, 0.06), (-0.50, -0.08), (-0.30, -0.08), (-0.12, -0.05), n=6)), fill=GREY, color=None)
    for x in (-0.14, -0.26):
        c.path(q([(x, -0.06), (x - 0.02, 0.09)]), color="white", width=1.1 * k)
    c.polygon(q(oval(0.14, 0.03, 0.12, 0.085)), fill=GREY, color=None)
    c.polygon(q(oval(0.32, 0.03, 0.065, 0.075)), fill=GREY, color=None)
    line(c, *q([(0.36, 0.08), (0.46, 0.16), (0.58, 0.10)]), color=GREY, width=1.0 * k)


def tip_beetle(c, q, k=1.0):
    tip_legs(c, q, (-0.10, 0.08, 0.24), 0.14, k)
    c.polygon(q(closed((-0.44, -0.02), (-0.30, 0.16), (-0.02, 0.22), (0.16, 0.16), (0.18, -0.04), (-0.20, -0.05))), fill=GREY, color=None)
    c.polygon(q(closed((0.20, 0.15), (0.32, 0.10), (0.33, -0.03), (0.20, -0.04), n=5)), fill=GREY, color=None)
    c.polygon(q(oval(0.38, 0.03, 0.06, 0.055)), fill=GREY, color=None)
    line(c, *q([(0.42, 0.06), (0.50, 0.13), (0.60, 0.12)]), color=GREY, width=1.0 * k)


def moth(c, q, k=1.0):
    """From above with open wings, head at the top."""
    for m in (1, -1):
        c.polygon(q(closed((0.03, 0.10), (0.42, 0.28), (0.52, 0.16), (0.36, -0.02), (0.05, -0.02), n=6) * [m, 1]), fill=GREY, color="white", width=0.5 * k)
        c.polygon(q(closed((0.03, 0.0), (0.32, -0.02), (0.34, -0.18), (0.18, -0.26), (0.04, -0.10), n=6) * [m, 1]), fill=GREY, color="white", width=0.5 * k)
        line(c, *q(np.array([(0.02, 0.17), (0.08, 0.26), (0.17, 0.32)]) * [m, 1]), color=GREY, width=0.9 * k)
    c.polygon(q(oval(0, -0.02, 0.055, 0.20)), fill=GREY, color="white", width=0.5 * k)


def tip_fly(c, q, k=1.0):
    """From above, head at the top, with one pair of wings and two knobs."""
    for m in (1, -1):
        for a, b in (((0.08, 0.12), (0.30, 0.30)), ((0.08, 0.04), (0.30, -0.02)), ((0.06, -0.02), (0.22, -0.26))):
            c.path(q(np.array([a, b]) * [m, 1]), color=GREY, width=0.9 * k)
    for m in (1, -1):
        t = np.linspace(0, 1, 20)[:, None]
        a, b = np.array([0.08, 0.08]), np.array([0.44, -0.22])
        c.polygon(q(sh.tube(a + (b - a) * t, 0.04 + 0.15 * np.sin(np.pi * t[:, 0] * 0.8)) * [m, 1]), fill="white", color=GREY, width=0.9 * k)
    c.polygon(q(oval(0, -0.13, 0.095, 0.16)), fill=GREY, color=None)
    c.polygon(q(oval(0, 0.07, 0.10, 0.10)), fill=GREY, color=None)
    c.polygon(q(oval(0, 0.21, 0.10, 0.06)), fill=GREY, color=None)


def join(c, node, *kids, width=1.2):
    """A fork of a tree that lies on its side: a post at the node and a line to each child."""
    ys = [v for _, v in kids]
    c.segment((node[0], min(ys)), (node[0], max(ys)), color="ink", width=width)
    for x1, v in kids:
        c.segment((node[0], v), (x1, v), color="ink", width=width)
