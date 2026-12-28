"""Helpers shared by the figures of F12, Chapter 11, "Sleep". One unit of a drawing is one inch on the page.

A head from the side is one unit tall and looks to the left; `put` moves, turns, mirrors and scales it.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "F12"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
NIGHT = tint("muted", 0.86)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)

# One night, made up: the stage and its minutes, from 23:00. The shares fit the averages of Boulos and others 2019.
NIGHT_LINE = [("awake", 15), ("light", 20), ("slow", 40), ("light", 30), ("rem", 8), ("light", 22), ("slow", 30), ("light", 30), ("rem", 18), ("awake", 5),
              ("light", 32), ("slow", 14), ("light", 26), ("rem", 22), ("light", 28), ("awake", 6), ("light", 26), ("rem", 26), ("light", 17), ("awake", 5),
              ("light", 18), ("rem", 8), ("light", 4)]
_sum = {s: sum(m for t, m in NIGHT_LINE if t == s) for s in ("awake", "light", "slow", "rem")}
assert _sum == {"awake": 31, "light": 253, "slow": 84, "rem": 82} and sum(_sum.values()) == 450
assert [m for s, m in NIGHT_LINE if s == "slow"] == [40, 30, 14] and [m for s, m in NIGHT_LINE if s == "rem"] == [8, 18, 22, 26, 8]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def limb(c, pts, wide, fill="white", width=0.9):
    """An arm or a leg: a tube round a smooth line."""
    c.polygon(sh.tube(sh.spline(list(pts), 10), wide), fill=fill, color="ink", width=width)


def night(c, x0, x1, y, width=1.6, rem=3.4):
    """The line of the night between x0 and x1; y(stage) gives the height."""
    k = (x1 - x0) / 450
    t, pts, red = 0.0, [], []
    for s, m in NIGHT_LINE:
        a, b = x0 + k * t, x0 + k * (t + m)
        pts += [(a, y[s]), (b, y[s])]
        if s == "rem":
            red.append((a, b))
        t += m
    c.path(pts, color="ink", width=width)
    for a, b in red:
        c.path([(a, y["rem"]), (b, y["rem"])], color="accent", width=rem)


def clock(c, x, y, r, hour, minute=0.0, k=1.0, fill="white", marks=True, hand="ink"):
    c.circle((x, y), r, fill=fill, color="ink", width=1.1 * k)
    if marks:
        for i in range(12):
            a = np.radians(30 * i)
            d = np.array([np.sin(a), np.cos(a)])
            c.path([(x, y) + d * r * (0.76 if i % 3 == 0 else 0.84), (x, y) + d * r * 0.93], color="ink", width=0.8 * k)
    a, b = np.radians(30 * (hour + minute / 60)), np.radians(6 * minute)
    c.path([(x, y), (x + 0.48 * r * np.sin(a), y + 0.48 * r * np.cos(a))], color=hand, width=2.0 * k)
    c.path([(x, y), (x + 0.72 * r * np.sin(b), y + 0.72 * r * np.cos(b))], color=hand, width=1.2 * k)
    c.circle((x, y), 0.06 * r, fill="ink", color=None)


def sun(c, x, y, r, rays=12, width=1.1):
    for i in range(rays):
        a = 2 * np.pi * i / rays
        d = np.array([np.cos(a), np.sin(a)])
        c.path([(x, y) + d * r * 1.28, (x, y) + d * r * 1.62], color="accent", width=width)
    c.circle((x, y), r, fill=RED, color="accent", width=width)


def moon(c, x, y, r, turn=25):
    """A waxing moon: the space between a circle and a larger one that is moved to the left."""
    a = np.radians(np.linspace(-75, 75, 40))
    out = np.stack([np.cos(a), np.sin(a)], axis=1)
    p = out[-1]
    d = 0.62
    big = np.hypot(p[0] + d, p[1])
    e = np.arctan2(p[1], p[0] + d)
    b = np.linspace(e, -e, 40)
    inner = np.stack([big * np.cos(b) - d, big * np.sin(b)], axis=1)
    pts = np.vstack([out, inner[1:-1]]) - np.array([0.62, 0])
    c.polygon(sh.place(pts, (x, y), turn, r * 1.25), fill=PALE, color="ink", width=0.9)


def sack(c, x, y, s, level=1.0, k=1.0):
    """A sack of sand with its middle bottom at (x, y), s tall. level is the share that is full of sand."""
    q = put(x, y, s)
    out = closed((0.0, 0.0), (0.30, 0.02), (0.42, 0.16), (0.40, 0.42), (0.26, 0.66), (0.13, 0.76), (0.20, 0.96), (0.0, 0.92), (-0.20, 0.97), (-0.13, 0.76), (-0.27, 0.66),
                 (-0.41, 0.42), (-0.42, 0.16), (-0.30, 0.02))
    c.polygon(q(out), fill="white", color=None)
    top = 0.04 + 0.66 * level
    low = np.array([p for p in out if p[1] <= top])
    if len(low) > 3:
        r = low[low[:, 0] >= 0]
        left = low[low[:, 0] < 0]
        c.polygon(q(np.vstack([r[np.argsort(r[:, 1])], left[np.argsort(-left[:, 1])]])), fill=GREY, color=None)
    c.path(q(np.vstack([out, out[:1]])), color="ink", width=1.1 * k)
    line(c, *q([(-0.14, 0.77), (0.0, 0.74), (0.14, 0.77)]), width=1.6 * k)


def face(c, q, eye="open", k=1.0, fill="white"):
    """A head from the side, one unit tall, looking to the left."""
    p = sh.spline([(-0.12, -0.60), (-0.13, -0.45), (-0.30, -0.41), (-0.375, -0.35), (-0.37, -0.255), (-0.355, -0.215), (-0.395, -0.17), (-0.385, -0.125), (-0.475, -0.09),
                   (-0.455, -0.045), (-0.40, 0.06), (-0.405, 0.14), (-0.375, 0.29), (-0.26, 0.44), (-0.04, 0.52), (0.21, 0.48), (0.39, 0.31), (0.445, 0.09), (0.40, -0.12),
                   (0.30, -0.27), (0.265, -0.42), (0.29, -0.60)], 8)
    c.polygon(q(p), fill=fill, color=None)
    c.path(q(p), color="ink", width=1.1 * k)
    line(c, *q([(-0.355, -0.215), (-0.30, -0.225), (-0.26, -0.215)]), width=0.9 * k)
    if eye == "shut":
        line(c, *q([(-0.355, 0.045), (-0.31, 0.02), (-0.255, 0.035)]), width=1.2 * k)
    elif eye == "open":
        c.polygon(q(closed((-0.365, 0.045), (-0.32, 0.085), (-0.255, 0.05), (-0.32, 0.015), n=6)), fill="white", color="ink", width=0.8 * k)
        c.polygon(q(oval(-0.335, 0.048, 0.022, 0.030, n=16)), fill="ink", color=None)


def ear(c, q, k=1.0):
    line(c, *q([(0.05, 0.06), (0.10, 0.10), (0.15, 0.04), (0.10, -0.06), (0.06, -0.09)]), width=0.9 * k)


BRAIN = [(-0.33, 0.19), (-0.29, 0.34), (-0.08, 0.45), (0.17, 0.42), (0.33, 0.28), (0.385, 0.10), (0.31, -0.02), (0.14, 0.00), (0.02, -0.01), (-0.10, 0.02), (-0.22, 0.06)]


def brain(c, q, k=1.0):
    c.polygon(q(closed((0.12, 0.03), (0.17, -0.12), (0.20, -0.34), (0.11, -0.34), (0.07, -0.12), (0.03, 0.02), n=6)), fill=PALE, color="ink", width=0.8 * k)
    c.polygon(q(oval(0.27, -0.085, 0.105, 0.075)), fill=PALE, color="ink", width=0.8 * k)
    c.polygon(q(sh.spline(BRAIN, 8, closed=True)), fill=PALE, color="ink", width=0.9 * k)


def cup(c, x, y, s=1.0, steam=False):
    """A cup with its middle bottom at (x, y)."""
    q = put(x, y, s)
    line(c, *q([(0.10, 0.13), (0.17, 0.12), (0.16, 0.05), (0.08, 0.04)]), width=1.2)
    c.polygon(q([(-0.11, 0.16), (-0.085, 0.0), (0.085, 0.0), (0.11, 0.16)]), fill="white", color="ink", width=1.0)
    c.polygon(q(oval(0, 0.16, 0.11, 0.022, n=24)), fill=DARK, color="ink", width=0.8)
    if steam:
        for u in (-0.04, 0.04):
            line(c, *q([(u, 0.21), (u + 0.025, 0.26), (u - 0.01, 0.31), (u + 0.02, 0.36)]), width=0.8, color="muted")


def baby(c, q, k=1.0):
    """A sleeping baby on its back from the side, 1.3 long, head at the left, lying on y = 0."""
    c.polygon(q(closed((-0.28, 0.0), (-0.28, 0.20), (-0.10, 0.30), (0.20, 0.27), (0.50, 0.30), (0.72, 0.17), (0.74, 0.0), (0.2, -0.01))), fill=RED, color="ink", width=0.9 * k)
    c.polygon(q(oval(-0.44, 0.19, 0.20, 0.185)), fill="white", color="ink", width=1.0 * k)
    for x in (-0.50, -0.34):
        line(c, *q([(x - 0.04, 0.24), (x, 0.215), (x + 0.04, 0.24)]), width=1.0 * k)
    line(c, *q([(-0.445, 0.12), (-0.42, 0.105), (-0.395, 0.12)]), width=0.9 * k)
