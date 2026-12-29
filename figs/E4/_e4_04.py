"""Shared helpers for the figures of E4, Chapter 4, The gas that changed the world. The drawings are our own and simplified.

One unit of a drawing is one inch on the page, and the past lies on the left. One colour keeps one meaning in the chapter:
    brass  pyrite, and smoke of sulfur       accent  rust, iron that has lost an electron
    water  water, sea, sulfate in drops      plastid cells that catch light, oxygen that they make
    dna    ultraviolet light                 muted   rock"""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
GOLD = "#C9971C"               # the brass colour of pyrite


def pale(k, colour=GOLD):
    """A mix of a hex colour with the share k of white."""
    return "#" + "".join(f"{round(int(colour[i:i + 2], 16) * (1 - k) + 255 * k):02X}" for i in (1, 3, 5))


LINE = 0.165                    # the distance of two lines of one label
BRASS, BRASS_EDGE = pale(0.18), "#6E500B"
QUARTZ = tint("muted", 0.82)
SAND = pale(0.72)
RUST, RUST_PALE = tint("accent", 0.35), tint("accent", 0.7)
SEA, SEA_PALE = tint("water", 0.55), tint("water", 0.8)
ROCK, ROCK_DARK = tint("muted", 0.6), tint("muted", 0.35)
GAS = tint("plastid", 0.45)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def wave(c, p, q, color="dna", high=0.03, turns=5, width=0.9):
    """A wavy arrow from p to q: light of a short wavelength."""
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    n = float(np.hypot(*d))
    v = np.array([-d[1], d[0]]) / n
    t = np.linspace(0, 1, 24 * turns)
    damp = np.clip((1 - t) / 0.18, 0, 1)
    c.path([p + d * a + v * high * b * math.sin(2 * math.pi * turns * a) for a, b in zip(t, damp, strict=True)], color=color, width=width, arrow="->")


# ------------------------------------------------------------------------------------------------ grains
def clip(poly, m, u):
    """The part of the convex polygon that lies on the side of the point m against the direction u."""
    out = []
    for k, a in enumerate(poly):
        b = poly[(k + 1) % len(poly)]
        fa, fb = float(np.dot(a - m, u)), float(np.dot(b - m, u))
        if fa <= 0:
            out.append(a)
        if (fa < 0 < fb) or (fb < 0 < fa):
            out.append(a + (b - a) * fa / (fa - fb))
    return out


def cut_corners(poly, k=0.16):
    out = []
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        out += [a + (b - a) * k, a + (b - a) * (1 - k)]
    return out


def cube(c, x, y, r, turn=0.0, soft=0.0, fill=BRASS, width=0.7, rim=0.0):
    """A grain of pyrite. soft runs from 0, a crystal with corners, to 1, a round grain. rim is the width of a skin of rust."""
    a = np.radians(turn) + np.linspace(0, 2 * math.pi, 96, endpoint=False)
    b = a - np.radians(turn)
    power = 2 + 10 * (1 - soft) ** 2.2
    rad = r * (0.9 + 0.1 * soft) / (np.abs(np.cos(b)) ** power + np.abs(np.sin(b)) ** power) ** (1 / power)
    ring = lambda s: np.stack([x + s * rad * np.cos(a), y + s * rad * np.sin(a)], axis=1)  # noqa: E731
    if rim:
        c.polygon(ring(1.0), fill=RUST, color="ink", width=width)
        if rim < 1:
            c.polygon(ring(1 - rim), fill=fill, color=BRASS_EDGE, width=0.5)
    else:
        c.polygon(ring(1.0), fill=fill, color="ink", width=width)
    if soft < 0.4 and not rim:
        for t in (-0.35, 0.0, 0.35):
            p = np.array([[-0.62, t], [0.62, t]]) * r * 0.9
            rot = np.array([[math.cos(math.radians(turn)), -math.sin(math.radians(turn))], [math.sin(math.radians(turn)), math.cos(math.radians(turn))]])
            c.path(p @ rot.T + (x, y), color=BRASS_EDGE, width=0.4)
    elif rim < 1:
        c.path(np.stack([x + (1 - rim) * 0.62 * r * np.cos(np.radians(np.linspace(105, 165, 9))), y + (1 - rim) * 0.62 * r * np.sin(np.radians(np.linspace(105, 165, 9)))], axis=1), color="white", width=1.0)


def ring8(c, x, y, r, width=0.6):
    """Eight sulfur atoms in a ring."""
    a = np.linspace(0, 2 * math.pi, 9)
    c.path(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), color=BRASS_EDGE, width=width)
    for t in a[:-1]:
        c.circle((x + r * math.cos(t), y + r * math.sin(t)), 0.36 * r, fill=BRASS, color=BRASS_EDGE, width=0.4, n=16)


def drop(c, x, y, r, fill=SEA, width=0.6):
    t = np.linspace(0, 2 * math.pi, 40)
    c.polygon(np.stack([x + r * np.sin(t) * np.sin(t / 2) ** 1.4, y + 1.25 * r * np.cos(t)], axis=1), fill=fill, color="water", width=width)


def person(c, x, y, high, fill="ink"):
    """A standing person of the given height, feet at y."""
    h = high
    c.circle((x, y + 0.93 * h), 0.068 * h, fill=fill, color=fill, width=0.3, n=30)
    body = [(-0.115, 0.80), (-0.05, 0.84), (0.05, 0.84), (0.115, 0.80), (0.135, 0.47), (0.095, 0.46), (0.078, 0.68), (0.075, 0.44), (0.07, 0.0), (0.012, 0.0), (0.0, 0.42), (-0.012, 0.0), (-0.07, 0.0), (-0.075, 0.44), (-0.078, 0.68), (-0.095, 0.46), (-0.135, 0.47)]
    c.polygon([(x + a * h, y + b * h) for a, b in body], fill=fill, color=fill, width=0.5)


def pair(c, x, y, r, turn=0.0, fill=tint("plastid", 0.45), width=0.7):
    """Two round cells side by side in one coat."""
    d = np.array([math.cos(math.radians(turn)), math.sin(math.radians(turn))]) * 0.92 * r
    c.polygon(oval(x, y, 2.35 * r, 1.5 * r, turn=turn), fill=tint("plastid", 0.86), color="muted", width=0.4)
    for s in (-1, 1):
        c.circle((x + s * d[0], y + s * d[1]), r * 0.88, fill=fill, color="ink", width=width, n=36)


def tub(c, x, y, wide, high, level, tap=0.05, drains=((0.0, 0.05),)):
    """A bath tub in section, its floor at y, filled to the share `level`. drains gives places and widths of streams below."""
    a, t = wide / 2, 0.055
    outer = [(-a - 0.07, high), (-a, high - 0.02), (-a + 0.04, 0.22), (-a + 0.2, 0.0), (a - 0.2, 0.0), (a - 0.04, 0.22), (a, high - 0.02), (a + 0.07, high)]
    inner = curve(outer, n=8)
    if level > 0:
        top = max(level * high, 0.03)
        low = [p for p in inner if p[1] <= top]
        c.polygon([(x + p[0], y + p[1]) for p in low], fill=GAS, color=None)
        c.segment((x + low[0][0], y + top), (x + low[-1][0], y + top), color="plastid", width=1.0)
    c.path([(x + p[0], y + p[1]) for p in inner], color="ink", width=2.6)
    for dx, wd in drains:
        c.polygon(rect(x + dx - 0.09, y - 0.03, x + dx + 0.09, y + 0.03), fill="white", color="white", width=0.4)
        for s in (-1, 1):
            c.segment((x + dx + 0.1 * s, y + 0.02), (x + dx + 0.1 * s, y - 0.16), color="ink", width=1.6)
        c.polygon(rect(x + dx - wd / 2, y - 0.34, x + dx + wd / 2, y + 0.02), fill=GAS, color=None)
        c.arrow((x + dx, y - 0.2), (x + dx, y - 0.42), color="plastid", width=1.4)
    # the tap
    xt = x - a + 0.42
    c.path([(x - a - 0.02, y + high + 0.32), (xt - 0.05, y + high + 0.32), (xt, y + high + 0.27), (xt, y + high + 0.17)], color="ink", width=4.2)
    c.segment((x - a + 0.16, y + high + 0.32), (x - a + 0.16, y + high + 0.45), color="ink", width=1.8)
    c.segment((x - a + 0.07, y + high + 0.45), (x - a + 0.25, y + high + 0.45), color="ink", width=2.4)
    c.polygon(rect(xt - tap / 2, y + max(level * high, 0.03), xt + tap / 2, y + high + 0.16), fill=GAS, color=None)
