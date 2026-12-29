"""E4, Chapter 14, fig:e4-14-first-day (03-the-first-day-of-a-new-era.md). Five steps of the first day in a cut through the crater, heights exaggerated.
Our own drawing from the steps in Gulick and co-workers (2019) and Morgan and co-workers (2016)."""

import numpy as np

from _e4_14 import BROKEN, GRANITE, LIME, MELT, SEA, line, say, w
from bhb.figlib import figure

PANELS = 5
W, H = w(1), 3.55
HALF = 0.8
X = np.linspace(-HALF, HALF, 121)
DEEP = -0.62


def bump(x, at, wide, high):
    return high * np.exp(-((x - at) / wide) ** 2)


def layer(c, x, y, up, low, fill, width=0.6):
    up, low = np.broadcast_to(up, X.shape), np.broadcast_to(low, X.shape)
    keep = up - low > 0.004
    if not keep.any():
        return
    runs = np.split(np.where(keep)[0], np.where(np.diff(np.where(keep)[0]) > 1)[0] + 1)
    for r in runs:
        c.polygon([(x + X[i], y + up[i]) for i in r] + [(x + X[i], y + low[i]) for i in r[::-1]], fill=fill, color="ink", width=width)


def basin():
    """The ground after the first minutes: a wide flat hole with a ring of two humps and a rim at each side."""
    d = np.abs(X)
    ground = np.interp(d, [0, 0.18, 0.62, 0.7, 0.8], [-0.3, -0.3, -0.24, 0.02, 0.0])
    return ground + bump(d, 0.32, 0.075, 0.17)


def strip(c, x, y, step):
    d = np.abs(X)
    lime_low = np.full(X.shape, -0.17)
    if step == 1:
        hole = np.where(d < 0.34, -0.52 * (1 - (d / 0.34) ** 2), bump(d, 0.36, 0.07, 0.1))
        layer(c, x, y, np.minimum(hole, lime_low), DEEP, GRANITE)
        layer(c, x, y, hole, np.minimum(lime_low, hole), LIME)
        layer(c, x, y, np.where(d > 0.5, 0.06, -9), np.where(d > 0.5, np.maximum(hole, 0), -9), SEA)
        for side in (-1, 1):
            for a, r in ((78, 0.42), (66, 0.5), (54, 0.46), (72, 0.27), (58, 0.3)):
                t = np.radians(a)
                p = (x + side * (0.32 + r * np.cos(t) * 0.6), y + 0.1 + r * np.sin(t))
                line(c, (x + side * (0.33 + 0.12 * np.cos(t)), y + 0.1 + 0.12 * np.sin(t)), p, color="muted", width=0.7)
                c.circle(p, 0.018, fill=MELT, color=None, n=14)
        return
    if step == 2:
        ground = np.interp(d, [0, 0.45, 0.68, 0.8], [-0.12, -0.24, 0.03, 0.0]) + bump(d, 0.0, 0.2, 0.55)
        inner = np.where(d < 0.47, ground, np.minimum(lime_low - 0.06, ground))
        layer(c, x, y, inner, DEEP, GRANITE)
        layer(c, x, y, np.where(d >= 0.47, ground, -9), np.where(d >= 0.47, inner, -9), LIME)
        for side in (-1, 1):
            c.arrow((x + side * 0.17, y + 0.36), (x + side * 0.4, y + 0.06), color="accent", width=1.3)
        c.arrow((x, y - 0.45), (x, y + 0.2), color="accent", width=1.3)
        return
    ground = basin()
    inner = np.where(d < 0.5, ground, np.minimum(-0.27, ground))
    fill3 = np.where(d < 0.6, np.maximum(ground + 0.035, -0.23), ground)
    melt = np.where(d < 0.6, np.maximum(ground, fill3), ground)
    if step >= 4:
        top = np.where(d < 0.64, np.maximum(melt + 0.05, -0.05 if step == 5 else -0.12), ground)
        broken = np.maximum(melt, np.where(d < 0.64, top, ground))
        sea = np.full(X.shape, 0.07)
        if step == 5:
            sea = 0.09 + 0.05 * np.sin(9 * X + 0.6)
        layer(c, x, y, sea, np.maximum(broken, ground), SEA)
        layer(c, x, y, broken, melt, BROKEN)
    layer(c, x, y, inner, DEEP, GRANITE)
    layer(c, x, y, np.where(d >= 0.5, ground, -9), np.where(d >= 0.5, inner, -9), LIME)
    layer(c, x, y, melt, ground, MELT)
    if step == 4:
        rng = np.random.default_rng(5)
        for u, v in zip(rng.uniform(-0.5, 0.5, 16), rng.uniform(-0.06, 0.05, 16), strict=True):
            c.circle((x + u, y + v), 0.011, fill=MELT, color=None, n=10)
        for side in (-1, 1):
            c.arrow((x + side * 0.8, y + 0.19), (x + side * 0.42, y + 0.19), color="accent", width=1.3)
    if step == 5:
        c.path([(x + u, y + b) for u, b in zip(X, broken, strict=True) if abs(u) < 0.6], color="accent", width=1.8)
        c.arrow((x + 0.62, y + 0.26), (x + 0.2, y + 0.26), color="accent", width=1.3)


STEPS = [(0.9, 2.75, "1~~hole", "tens of seconds"), (2.645, 2.75, "2~~ring", "minutes"), (4.39, 2.75, "3~~glass", "tens of minutes"),
         (1.35, 0.98, "4~~sea", "hours"), (3.25, 0.98, "5~~wave", "within a day")]


@figure("e4-14-first-day", size=(W, H), aspect="equal",
        alt="Five pictures of the same place in a cut. 1: a bowl opens and rock flies up at both sides; tens of seconds. 2: the middle has risen as a peak that falls outwards; minutes. 3: a ring of "
            "two humps with a dark layer of melted rock; tens of minutes. 4: water flows in over both edges and broken rock sinks; hours. 5: a sea with a wave, and a thin layer on the "
            "broken rock; within a day.")
def first_day(c):
    c.view(0, W, 0, H)
    for k, (x, y, name, time) in enumerate(STEPS):
        strip(c, x, y, k + 1)
        say(c, x - HALF, y - 0.75, name, pos="right")
        say(c, x + HALF, y - 0.75, time, pos="left", color="accent")
    for k, (fill, name) in enumerate([(SEA, "sea"), (LIME, "limestone"), (GRANITE, "granite"), (MELT, "melt"), (BROKEN, "broken rock")]):
        y = 1.2 - 0.2 * k
        c.polygon([(4.25, y - 0.06), (4.41, y - 0.06), (4.41, y + 0.06), (4.25, y + 0.06)], fill=fill, color="ink", width=0.5)
        say(c, 4.47, y, name, pos="right")
