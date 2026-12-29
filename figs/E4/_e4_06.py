"""Shared helpers for the figures of E4, Chapter 6, Ice and the first large bodies. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. What was found in the rock is drawn with a full line and a full tint, what is
restored with a light tint or a dashed line. The shapes rest on published descriptions, which each program names."""

from pathlib import Path

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
SIZES = Path(__file__).resolve().parents[2] / "data" / "E4" / "dickinsonia-size" / "extract" / "dickinsonia-size.csv"
LINE = 0.165                    # the distance of two lines of one label
SEA = tint("water", 0.62)
CLEAR = tint("water", 0.86)
ICE = "white"
SAND = tint("muted", 0.72)
FOUND = tint("muted", 0.45)
RESTORED = tint("membrane", 0.82)
ROCK = tint("muted", 0.35)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    """Points of a unit drawing moved to (x, y) on the page."""
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def stones(c, box, sizes, key, fill=ROCK, top=None):
    """Angular stones of all sizes without order, as in rock that ice has left. The largest are placed first."""
    r = sh.rng(key)
    x0, y0, x1, y1 = box
    put_down = []
    for a in sorted(sizes, reverse=True):
        for _ in range(400):
            x, y = r.uniform(x0 + a, x1 - a), r.uniform(y0 + a, y1 - a)
            if top is not None and y + 1.1 * a > top(x):
                continue
            if all(np.hypot(x - u, y - v) > 1.15 * (a + b) for u, v, b in put_down):
                break
        else:
            continue
        put_down.append((x, y, a))
        n = 6 + int(3 * r.uniform())
        t = np.sort(r.uniform(0, 2 * np.pi, n) * 0.25 + np.linspace(0, 2 * np.pi, n, endpoint=False) * 1.0)
        rad = a * r.uniform(0.78, 1.0, n)
        c.polygon(np.stack([x + rad * np.cos(t), y + 0.82 * rad * np.sin(t)], axis=1), fill=fill, color="ink", width=0.6)


# ------------------------------------------------------------------------------------------------ a hand, 1 = 18.5 cm
def hand(c, x, y, s, turn=0.0, flip=False, width=0.9):
    """The back of an open hand with a piece of the wrist. (x, y) is the middle of the wrist, s the length of the hand."""
    q = lambda pts: put(pts, x, y, s, turn, flip)  # noqa: E731
    palm = curve([(-0.15, -0.12), (-0.155, 0.02), (-0.2, 0.2), (-0.215, 0.4), (-0.19, 0.5), (-0.06, 0.535), (0.08, 0.525), (0.19, 0.47), (0.21, 0.36), (0.19, 0.2), (0.15, 0.03), (0.14, -0.12)], closed=True)
    fingers = [
        ([(-0.155, 0.42), (-0.19, 0.62), (-0.215, 0.85)], 0.088),       # the index finger, on the side of the thumb
        ([(-0.05, 0.44), (-0.06, 0.7), (-0.062, 0.955)], 0.092),
        ([(0.055, 0.44), (0.075, 0.66), (0.088, 0.895)], 0.088),
        ([(0.15, 0.4), (0.19, 0.58), (0.222, 0.755)], 0.076),
    ]
    parts = [palm]
    for line, wide in fingers:
        p = curve(line, n=10)
        k = np.linspace(0, 1, len(p))
        t = wide * np.interp(k, [0, 0.4, 0.62, 0.9, 1], [1.12, 1.0, 1.04, 0.86, 0.8])
        parts.append(sh.tube(p, t))
        parts.append(oval(*p[-1], 0.4 * wide, 0.46 * wide))
    p = curve([(-0.12, 0.12), (-0.24, 0.27), (-0.33, 0.41), (-0.375, 0.54)], n=10)
    parts.append(sh.tube(p, np.interp(np.linspace(0, 1, len(p)), [0, 0.45, 0.85, 1], [0.16, 0.115, 0.095, 0.08])))
    parts.append(oval(*p[-1], 0.041, 0.045))
    c.polygon(q(sh.union(parts, grain=0.006)), fill=tint("membrane", 0.9), color="ink", width=width)
    # nails and creases
    for (line, wide), a in zip(fingers, (6, 1, -4, -10), strict=True):
        u, v = line[-1]
        c.polygon(q(oval(u, v + 0.003, 0.27 * wide, 0.36 * wide, turn=a)), fill="white", color="ink", width=0.5)
        m = np.array(line[1])
        c.path(q([m + (-0.24 * wide, 0.0), m + (0.24 * wide, 0.004)]), color="ink", width=0.5)
    c.polygon(q(oval(-0.376, 0.542, 0.024, 0.032, turn=16)), fill="white", color="ink", width=0.5)
    c.path(q([(-0.29, 0.36), (-0.265, 0.385)]), color="ink", width=0.5)


# ------------------------------------------------------------------------------------------------ Dickinsonia, 1 = its length
def edge(t, wide=0.86):
    """The rim of Dickinsonia at the angle t from the front (0) to the back (pi), on the right side."""
    e = np.sin(t)
    return np.stack([0.5 * wide * np.sign(e) * np.abs(e) ** 0.94 * (1 - 0.05 * np.cos(t)), 0.5 * np.cos(t)], axis=-1)


def units(n=30, wide=0.86):
    """The lines between the units on the right side, from the midline to the rim: narrower and narrower to the back."""
    k = np.linspace(0, 1, n + 1)
    mid = 0.33 - 0.80 * (1 - (1 - k) ** 1.5) * 0.985
    ang = np.radians(16 + (178.5 - 16) * (1 - (1 - k) ** 1.28))
    lines = []
    for m, a in zip(mid, ang, strict=True):
        p, r = np.array([0.0, m]), edge(a, wide)
        # each line leaves the midline nearly square and then turns to the rim
        q = p + np.array([0.55 * r[0], 0.22 * (r[1] - m)])
        u = np.linspace(0, 1, 16)[:, None]
        lines.append((1 - u) ** 2 * p + 2 * u * (1 - u) * q + u ** 2 * r)
    return lines


def dickinsonia(c, x, y, s, turn=0.0, n=30, wide=0.86, fill=FOUND, width=0.9, fine=0.45, mark_last=None, mark_front=None, dash="solid"):
    q = lambda pts: put(pts, x, y, s, turn)  # noqa: E731
    t = np.linspace(0, np.pi, 60)
    right = edge(t, wide)
    rim = np.concatenate([right, (right * [-1, 1])[::-1]])
    c.polygon(q(rim), fill=fill, color="ink", width=width)
    lines = units(n, wide)
    flip = np.array([-1.0, 1.0])
    if mark_front:
        f = [p for p in right if p[1] > lines[0][-1][1]]
        c.polygon(q(np.concatenate([lines[0] * flip, np.array(f[::-1]) * flip, np.array(f), lines[0][::-1]])), fill=mark_front, color=None)
    if mark_last:
        for a, b in zip(lines[-6:-1], lines[-5:], strict=True):
            for f in (1, flip):
                c.polygon(q(np.concatenate([a * f, (b * f)[::-1]])), fill=mark_last, color=None)
    for p in lines[:-1]:
        c.path(q(p), color="ink", width=fine)
        c.path(q(p * flip), color="ink", width=fine)
    c.path(q([(0, 0.33), (0, -0.485)]), color="ink", width=width)
    c.path(q(np.concatenate([rim, rim[:1]])), color="ink", width=width, dash=dash)


# ------------------------------------------------------------------------------------------------ Kimberella from above, 1 = its length, front up
def kimberella(c, x, y, s, turn=0.0, fill=RESTORED, inner=None, width=0.9, neck=True, dash="solid"):
    q = lambda pts: put(pts, x, y, s, turn)  # noqa: E731
    t = np.linspace(0, 2 * np.pi, 361)[:-1]
    half = 0.21 * (1 + 0.10 * np.cos(t))
    ruff = 1 + 0.045 * np.sin(26 * t)
    outer = np.stack([half * ruff * np.sin(t), -0.13 + 0.37 * ruff * np.cos(t)], axis=1)
    if neck:
        c.polygon(q(curve([(-0.05, 0.18), (-0.055, 0.3), (-0.045, 0.42), (0.0, 0.47), (0.045, 0.42), (0.055, 0.3), (0.05, 0.18)], closed=True)), fill=fill, color="ink", width=width, dash=dash)
    c.polygon(q(outer), fill=fill, color="ink", width=width)
    for a in t[::14]:
        d = np.array([np.sin(a), np.cos(a)])
        c.path(q([np.array([0.155 * d[0], -0.13 + 0.3 * d[1]]), np.array([0.19 * d[0], -0.13 + 0.345 * d[1]])]), color="ink", width=0.4)
    shell = np.stack([0.135 * (1 + 0.1 * np.cos(t)) * np.sin(t), -0.13 + 0.275 * np.cos(t)], axis=1)
    c.polygon(q(shell), fill=inner or tint("membrane", 0.55), color="ink", width=width * 0.9)
    c.path(q(curve([(0.0, 0.08), (0.004, -0.12), (0.0, -0.34)])), color="ink", width=0.6)


def rake(c, x, y, s, turn=0.0, n=5, spread=62, gap=0.38, width=0.8, color="ink"):
    """One fan of paired scratches: n pairs that run together towards the animal at (x, y)."""
    for a in np.linspace(-spread / 2, spread / 2, n):
        for d in (-2.2, 2.2):
            t = np.radians(90 + turn + a + d)
            u = np.array([np.cos(t), np.sin(t)])
            c.path([np.array([x, y]) + gap * s * u, np.array([x, y]) + s * u], color=color, width=width)


# ------------------------------------------------------------------------------------------------ Charnia, 1 = the length of the frond
def frond_edge(v, wide=0.36):
    """Half of the width of the frond at the height v from 0 to 1."""
    return 0.5 * wide * np.interp(v, [0, 0.06, 0.18, 0.36, 0.55, 0.75, 0.9, 0.97, 1.0], [0.1, 0.42, 0.8, 1.0, 0.95, 0.68, 0.34, 0.14, 0.02])


def frond(c, x, y, s, turn=0.0, n=17, wide=0.36, fill=FOUND, width=0.8, fine=0.35, ribs=7, bend=0.0, last=None):
    """A frond of Charnia with its foot at (x, y): branches left and right in turn on a zigzag line, each with small branches."""
    def warp(p):
        p = np.asarray(p, float)
        return np.stack([p[..., 0] + bend * p[..., 1] ** 2, p[..., 1]], axis=-1)

    q = lambda pts: put(warp(pts), x, y, s, turn)  # noqa: E731
    base = lambda k: 0.98 * (1 - (1 - k / n) ** 1.45)  # noqa: E731
    for side in (1, -1):
        shift = 0.0 if side == 1 else 0.5
        rows = []
        for k in range(n + 1):
            b = base(min(k + shift, n))
            tip = min(1.0, b + 0.2 * (1 - b) ** 0.75 + 0.02)
            u = np.linspace(0, 1, 14)
            r = frond_edge(tip, wide)
            xs = side * r * u
            ys = b + (tip - b) * (0.55 * u + 0.45 * u ** 2.2)
            rows.append(np.stack([xs, ys], axis=1))
        foot = np.stack([side * frond_edge(np.linspace(0, rows[0][-1][1], 14), wide), np.linspace(0, rows[0][-1][1], 14)], axis=1)
        c.polygon(q(np.concatenate([foot, rows[0][::-1], [[0, 0]]])), fill=fill, color="ink", width=width * 0.8)
        for k, (a, b) in enumerate(zip(rows[:-1], rows[1:], strict=True)):
            bulge = np.array([[side * 0.012 * (1 - k / n), 0.004]])
            c.polygon(q(np.concatenate([a, (a[-1:] + b[-1:]) / 2 + bulge, b[::-1]])), fill=last if last and k >= n - 3 else fill, color="ink", width=width * 0.8)
            for j in range(1, ribs):
                f = j / ribs
                i = f * (len(a) - 1)
                lo, hi = int(i), min(int(i) + 1, len(a) - 1)
                p = a[lo] + (a[hi] - a[lo]) * (i - lo)
                i2 = min(len(a) - 1, i + 1.6)
                lo, hi = int(i2), min(int(i2) + 1, len(a) - 1)
                r = b[lo] + (b[hi] - b[lo]) * (i2 - lo)
                c.path(q([p, r]), color="ink", width=fine)


# ------------------------------------------------------------------------------------------------ the planet
def globe(c, x, y, r, ice=90.0, land=True, width=1.0, sea=SEA, tilt=0.0):
    """A globe from the side; ice is the latitude down to which the ice reaches (90 = none, 0 = all white)."""
    c.circle((x, y), r, fill="white" if ice <= 0 else sea, color=None, n=120)
    if 0 < ice < 90:
        for f in (1, -1):
            t = np.radians(np.linspace(ice, 180 - ice, 60))
            cap = np.stack([x + r * np.cos(t), y + f * r * np.sin(t)], axis=1)
            u = np.linspace(-1, 1, 30)
            low = np.stack([x + r * np.cos(np.radians(ice)) * u, y + f * r * (np.sin(np.radians(ice)) - 0.05 * (1 - u ** 2))], axis=1)
            c.polygon(np.concatenate([cap, low]), fill="white", color="ink", width=0.6)
    if land:
        for pts in ([(-0.62, 0.12), (-0.4, 0.3), (-0.12, 0.26), (0.02, 0.08), (-0.1, -0.16), (-0.36, -0.2), (-0.56, -0.08)], [(0.22, -0.05), (0.42, 0.12), (0.66, 0.06), (0.7, -0.16), (0.5, -0.32), (0.28, -0.24)]):
            p = np.array(curve(pts, closed=True)) * r + [x, y]
            c.polygon(p, fill=tint("muted", 0.9) if ice <= 0 else tint("muted", 0.5), color="ink" if ice > 0 else "muted", width=0.6)
    c.circle((x, y), r, fill=None, color="ink", width=width, n=120)


def person(c, x, y, s, color="ink"):
    """A walker with a hat and a stick, 1.7 m = s, the feet at (x, y)."""
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    for pts, t in (([(-0.02, 0.5), (-0.07, 0.25), (-0.1, 0.0)], 0.085), ([(0.02, 0.5), (0.09, 0.27), (0.08, 0.0)], 0.085)):
        c.polygon(q(sh.tube(curve(pts, n=6), t)), fill=color, color=color, width=0.2)
    c.polygon(q(curve([(-0.09, 0.47), (-0.1, 0.7), (-0.07, 0.83), (0.05, 0.83), (0.09, 0.68), (0.075, 0.47)], closed=True)), fill=color, color=color, width=0.2)
    c.polygon(q(sh.tube(curve([(0.05, 0.78), (0.13, 0.64), (0.22, 0.6)], n=6), 0.05)), fill=color, color=color, width=0.2)
    c.polygon(q(oval(0.0, 0.915, 0.055, 0.07)), fill=color, color=color, width=0.2)
    c.polygon(q(curve([(-0.13, 0.945), (0.0, 0.93), (0.14, 0.94), (0.06, 0.965), (0.04, 1.02), (-0.04, 1.02), (-0.06, 0.965)], closed=True, n=5)), fill=color, color=color, width=0.2)
    c.path(q([(0.225, 0.68), (0.25, 0.0)]), color=color, width=max(0.6, 1.6 * s))
