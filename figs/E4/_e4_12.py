"""Shared helpers for the figures of E4, Chapter 12, The greatest loss. The drawings are our own and simplified.

One unit of a drawing is one inch on the page. A creature is drawn with its own unit and put on the page with a scale, so
that its proportions stay the same in each figure. Parts that are found as fossils (shells, a skull, stems) have a full
line; restored parts have a light tint or a dashed line."""

import csv
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

LINE = 0.165                                       # the distance of two lines of one label
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))))
LIMESTONE = tint("muted", 0.72)
ASH = tint("membrane", 0.86)
DARK = tint("ink", 0.62)
MUD = tint("membrane", 0.72)
SEA = tint("water", 0.86)
ROCK = tint("muted", 0.8)
MELT = tint("energy", 0.25)
SHELL = tint("membrane", 0.8)
SPONGE = tint("rna", 0.72)
MICROBE = tint("plastid", 0.72)
CORAL = tint("signal", 0.8)
LILY = tint("protein", 0.72)
SOFT = tint("membrane", 0.9)
AIR = tint("water", 0.94)


def w(frac):
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """A label; a list of words gives lines under each other, the first at the height y."""
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6, color="ink"):
    c.path(list(pts), color=color, width=width)


def box(c, x0, y0, x1, y1, fill, edge=None, width=0.0):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width)


def oval(x, y, a, b=0.0, n=40, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    """Points of a unit drawing moved to (x, y) on the page."""
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def table(folder, name):
    with open(os.path.join(DATA, folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bar(c, x, y, long, words, below=True):
    """A scale bar that starts at (x, y)."""
    c.path([(x, y), (x + long, y)], color="ink", width=1.6)
    say(c, x + long / 2, y + (-0.12 if below else 0.12), words)


# ---------------------------------------------------------------------------------- shells and other sea animals

def claraia(c, x, y, s, turn=0.0, flip=False, fine=True, fill=SHELL, width=0.7, rays=0.4):
    """A shell of Claraia, s wide: flat, nearly round, with a straight hinge, a beak in front of the middle and rays."""
    t = np.linspace(np.radians(128), np.radians(412), 60)
    rim = np.stack([0.5 * np.cos(t), 0.47 * np.sin(t) - 0.02], axis=1)
    pts = np.vstack([rim, [(0.31, 0.35), (-0.3, 0.35)]])
    c.polygon(put(pts, x, y, s, turn, flip), fill=fill, color="ink", width=width)
    beak = np.array([-0.08, 0.35])
    if rays:
        for k in np.linspace(5, 54, 21 if fine else 7):
            q = rim[int(k)]
            c.path(put([beak + (q - beak) * u for u in (0.24, 0.97)], x, y, s, turn, flip), color="membrane", width=rays)
    for u in ((0.35, 0.55, 0.75, 0.9) if fine else ()):
        c.path(put(beak + (rim[4:56] - beak) * u, x, y, s, turn, flip), color="membrane", width=rays)


def brachiopod(c, x, y, s, turn=0.0, flip=False, fill=SHELL, width=0.6):
    """A brachiopod from the front, s wide: a wide hinge, a fold in the middle, ribs that spread."""
    top = [(-0.5, 0.2), (-0.12, 0.28), (0, 0.34), (0.12, 0.28), (0.5, 0.2)]
    low = [(0.46, -0.05), (0.3, -0.24), (0.13, -0.3), (0, -0.25), (-0.13, -0.3), (-0.3, -0.24), (-0.46, -0.05)]
    c.polygon(put(np.vstack([top, curve(low, 5)]), x, y, s, turn, flip), fill=fill, color="ink", width=width)
    for q in low:
        c.path(put([(q[0] * 0.2, 0.2), (q[0] * 0.92, q[1] * 0.92)], x, y, s, turn, flip), color="membrane", width=0.4)


def sea_lily(c, x, y, high, sway=0.1, seed=1):
    """A sea lily that stands on the floor at (x, y): a stem of small discs, a cup and open arms."""
    top = np.array([x + sway * high, y + 0.62 * high])
    stem = curve([(x, y), (x + 0.1 * sway * high, y + 0.3 * high), top], 10)
    c.path(stem, color="protein", width=2.4)
    c.path(stem, color=LILY, width=1.5)
    for p in sh.resample(stem, n=max(int(high * 22), 6)):
        c.path([(p[0] - 0.016, p[1]), (p[0] + 0.016, p[1])], color="protein", width=0.4)
    cup = 0.055 * high
    for a in (-66, -46, -28, -10, 10, 28, 46, 66):
        t = np.radians(90 - a)
        d = np.array([np.cos(t), np.sin(t)])
        side = np.array([np.sign(a) * 0.05 * high, 0])
        base = top + d * cup * 0.8
        arm = curve([base, base + d * 0.17 * high + side * 0.5, base + d * 0.31 * high + side * 0.2 + (0, 0.03 * high)], 10)
        c.path(arm, color="protein", width=0.9)
        nrm = sh.normals(arm)
        for k in range(3, len(arm), 2):
            v = nrm[k] * 0.03 * high
            back = (arm[k] - arm[k - 1])
            back = back / (np.hypot(*back) or 1) * 0.02 * high
            c.path([arm[k] + v + back, arm[k], arm[k] - v + back], color="protein", width=0.35)
    c.polygon(put([(-0.5, 0.9), (0.5, 0.9), (0.8, 0.2), (0.25, -0.9), (-0.25, -0.9), (-0.8, 0.2)], top[0], top[1], cup),
              fill=LILY, color="protein", width=0.6)


def horn_coral(c, x, y, high, lean=0.25, flip=False):
    """A horn coral, a curved cone with its narrow end in the mud and tentacles at the wide top."""
    mid = curve([(0, 0), (0.03, 0.4), (lean, 0.85)], 12)
    wide = np.linspace(0.1, 0.46, len(mid))
    end, d = mid[-1], mid[-1] - mid[-2]
    d = d / np.hypot(*d)
    n = np.array([-d[1], d[0]])
    for u in np.linspace(-0.2, 0.2, 7):
        c.path(put([end + n * u, end + n * u * 1.5 + d * 0.27], x, y, high, 0, flip), color="signal", width=0.9)
    c.polygon(put(sh.tube(mid, wide), x, y, high, 0, flip), fill=CORAL, color="ink", width=0.7)
    for k in range(2, len(mid) - 1, 2):
        t = mid[k + 1] - mid[k]
        t = np.array([-t[1], t[0]]) / np.hypot(*t) * wide[k] * 0.48
        c.path(put([mid[k] + t, mid[k] - t], x, y, high, 0, flip), color="ink", width=0.35)


def lace(c, x, y, high):
    """A fan of bryozoans like lace: branches that are joined by small bars."""
    a = np.radians(np.linspace(38, 142, 12))
    low = 0.12
    edge = high * (1 + 0.05 * np.sin(9 * a))
    ring = [np.stack([x + edge * r * np.cos(a), y + edge * r * np.sin(a)], axis=1) for r in np.linspace(low, 1, 10)]
    c.polygon(np.vstack([ring[-1], ring[0][::-1]]), fill=tint("wall", 0.82), color=None, width=0)
    for k in range(len(a)):
        c.path([r[k] for r in ring], color="wall", width=0.8)
    for k, r in enumerate(ring[1:]):
        c.path(r, color="wall", width=0.8 if k == 8 else 0.4)


def snail(c, x, y, s, flip=False, foot=True):
    """A snail with a high coiled shell, s long."""
    if foot:
        c.polygon(put(curve([(-0.42, 0), (0.45, 0), (0.62, 0.06), (0.56, 0.17), (0.3, 0.18), (-0.1, 0.12)], 6, True), x, y, s, 0, flip),
                  fill=SOFT, color="ink", width=0.5)
        c.path(put([(0.55, 0.15), (0.64, 0.27)], x, y, s, 0, flip), color="ink", width=0.5)
    whorl = [((0.16, 0.27), 0.22), ((-0.08, 0.36), 0.165), ((-0.26, 0.44), 0.115), ((-0.39, 0.5), 0.07), ((-0.47, 0.54), 0.035)]
    for (u, v), r in reversed(whorl):
        c.polygon(put(oval(u, v, r, r * 0.92, turn=-25), x, y, s, 0, flip), fill=SHELL, color="ink", width=0.6)
    c.polygon(put(oval(0.25, 0.2, 0.09, 0.12, turn=20), x, y, s, 0, flip), fill=tint("ink", 0.55), color="ink", width=0.4)


def trilobite(c, x, y, long, turn=0.0):
    """A trilobite from above, `long` long: a head shield, rings in three lobes and a tail shield."""
    body = curve([(-0.5, 0), (-0.36, 0.23), (0, 0.3), (0.3, 0.33), (0.48, 0.18), (0.52, 0), (0.48, -0.18), (0.3, -0.33), (0, -0.3),
                  (-0.36, -0.23)], 6, True)
    c.polygon(put(body, x, y, long, turn), fill=tint("ink", 0.72), color="ink", width=0.7)
    for u in np.linspace(-0.28, 0.12, 7):
        v = 0.3 - 0.35 * max(-u - 0.05, 0)
        c.path(put([(u - 0.05, v * 0.9), (u, 0.1), (u, -0.1), (u - 0.05, -v * 0.9)], x, y, long, turn), color="ink", width=0.4)
    c.path(put([(0.19, 0.31), (0.17, 0), (0.19, -0.31)], x, y, long, turn), color="ink", width=0.7)
    for m in (1, -1):
        c.path(put([(-0.44, 0.05 * m), (0.18, 0.11 * m)], x, y, long, turn), color="ink", width=0.4)
        c.polygon(put(oval(0.32, 0.17 * m, 0.05, 0.035), x, y, long, turn), fill="ink", color=None, width=0)
    c.polygon(put(oval(0.34, 0, 0.12, 0.085), x, y, long, turn), fill=tint("ink", 0.55), color="ink", width=0.4)


def sponges(c, x, y, wide, seed=3):
    """A mound of limestone sponges: a few lumpy cups with openings, joined by crusts."""
    base = curve([(-0.5, 0), (-0.43, 0.2), (-0.2, 0.32), (0.1, 0.36), (0.36, 0.24), (0.5, 0)], 8)
    c.polygon(put(np.vstack([base, [(-0.5, 0)]]), x, y, wide), fill=tint("rna", 0.55), color="ink", width=0.7)
    for u, v, a, b, t in ((-0.3, 0.27, 0.11, 0.2, 14), (0.29, 0.27, 0.1, 0.19, -14), (-0.1, 0.38, 0.12, 0.23, 4), (0.12, 0.36, 0.1, 0.2, -5)):
        cup = sh.place(sh.blob(a, b, rough=0.06, rs=sh.rng("sponge", seed, u), n=40), (u, v), t)
        c.polygon(put(cup, x, y, wide), fill=SPONGE, color="ink", width=0.7)
        up = np.array([-np.sin(np.radians(t)), np.cos(np.radians(t))])
        c.polygon(put(oval(*(np.array([u, v]) + up * b * 0.8), a * 0.5, a * 0.22, turn=t), x, y, wide), fill=tint("rna", 0.1), color="ink", width=0.4)
        for k in (-0.55, -0.15, 0.25):
            m = np.array([u, v]) + up * b * k
            r = np.array([up[1], -up[0]]) * a * 0.82 * np.sqrt(1 - k * k)
            c.path(put(curve([m - r, m - up * 0.022, m + r], 6), x, y, wide), color="rna", width=0.45)


def microbe_mound(c, x, y, wide, high, layers=7):
    """A low dome built by microbes, with fine layers."""
    t = np.linspace(0, np.pi, 40)
    for k in range(layers, 0, -1):
        q = k / layers
        bump = 1 + 0.05 * np.sin(7 * t + k)
        pts = np.stack([x + wide / 2 * (0.4 + 0.6 * q) * np.cos(t), y + high * q * np.sin(t) ** 0.8 * bump], axis=1)
        c.polygon(pts, fill=MICROBE if k % 2 else tint("plastid", 0.86), color="plastid", width=0.5)


def branching_coral(c, x, y, high, color="rna"):
    """A stony coral with branches."""
    def grow(p, a, long, wide, n):
        q = p + long * np.array([np.cos(a), np.sin(a)])
        c.path([p, q], color="ink", width=wide + 1.0)
        tips.append((p, q, wide))
        if n:
            for d in (0.42, -0.4):
                grow(q, a + d, long * 0.74, wide * 0.76, n - 1)
    tips = []
    grow(np.array([x, y], float), np.pi / 2, high * 0.36, high * 11, 3)
    for p, q, wide in tips:
        c.path([p, q], color=tint(color, 0.5), width=wide)
        c.circle(q, wide / 72 / 2, fill=tint(color, 0.5), color=None, width=0, n=16)


def fish(c, x, y, long, fill=tint("water", 0.6), flip=False):
    body = curve([(-0.32, 0.02), (-0.1, 0.15), (0.25, 0.15), (0.5, 0), (0.25, -0.13), (-0.1, -0.12), (-0.32, -0.02)], 6)
    tail = [(-0.3, 0), (-0.52, 0.19), (-0.44, 0), (-0.52, -0.19)]
    c.polygon(put(tail, x, y, long, 0, flip), fill=fill, color="ink", width=0.6)
    c.polygon(put([(-0.12, 0.13), (0.02, 0.27), (0.14, 0.15)], x, y, long, 0, flip), fill=fill, color="ink", width=0.5)
    c.polygon(put(body, x, y, long, 0, flip), fill=fill, color="ink", width=0.7)
    c.circle(put([(0.34, 0.035)], x, y, long, 0, flip)[0], 0.028 * long, fill="ink", color=None, width=0, n=16)
    c.path(put(curve([(0.2, 0.12), (0.15, 0), (0.2, -0.1)], 5), x, y, long, 0, flip), color="ink", width=0.5)


def sea_reptile(c, x, y, long):
    """An early relative of the ichthyosaurs, a sketch: a long body, a narrow snout, four paddles, a bent tail."""
    fill = tint("water", 0.55)
    for p in ([(0.16, -0.05), (0.08, -0.2), (0.17, -0.17), (0.25, -0.05)], [(-0.12, -0.05), (-0.2, -0.16), (-0.12, -0.14), (-0.04, -0.05)]):
        c.polygon(put(p, x, y, long), fill=fill, color="ink", width=0.5)
    body = curve([(0.52, 0.0), (0.38, 0.04), (0.28, 0.085), (0.1, 0.1), (-0.1, 0.085), (-0.3, 0.045), (-0.42, 0.02), (-0.5, -0.07), (-0.38, -0.04),
                  (-0.25, -0.03), (0.0, -0.075), (0.2, -0.07), (0.34, -0.02)], 6, True)
    c.polygon(put(body, x, y, long), fill=fill, color="ink", width=0.7)
    c.circle(put([(0.3, 0.035)], x, y, long)[0], 0.018 * long, fill="ink", color=None, width=0, n=16)


def shrimp(c, x, y, long):
    fill = tint("energy", 0.8)
    body = [(0.32, 0.1), (0.1, 0.15), (-0.12, 0.12), (-0.28, -0.02), (-0.34, -0.2)]
    for u in np.linspace(-0.12, 0.22, 6):
        c.path(put([(u, 0.04), (u + 0.05, -0.16)], x, y, long), color="ink", width=0.45)
    for v in (0.02, 0.1):
        c.path(put(curve([(0.36, 0.13), (0.58, 0.2 + v), (0.72, 0.1 + v)], 6), x, y, long), color="ink", width=0.4)
    c.polygon(put(sh.tube(curve(body, 8), np.linspace(0.17, 0.09, 33)), x, y, long), fill=fill, color="ink", width=0.6)
    c.polygon(put([(-0.32, -0.16), (-0.46, -0.3), (-0.34, -0.3), (-0.24, -0.27)], x, y, long), fill=fill, color="ink", width=0.5)
    for u, v in ((0.13, 0.14), (0.0, 0.14), (-0.12, 0.11), (-0.21, 0.04)):
        c.path(put([(u, v + 0.075), (u + 0.02, v - 0.075)], x, y, long), color="ink", width=0.35)
    c.circle(put([(0.33, 0.13)], x, y, long)[0], 0.02 * long, fill="ink", color=None, width=0, n=16)


# ---------------------------------------------------------------------------------- an animal with two tusks

SKULL = [(70.2, 27.0), (68.9, 33.0), (69.6, 39.0), (74.0, 41.6), (79.5, 41.8), (83.6, 39.8), (86.4, 35.5), (88.6, 30.0), (89.8, 25.6), (89.4, 23.4),
         (86.6, 24.0), (84.0, 25.2), (79.0, 25.4), (74.0, 25.6)]
JAW = [(71.2, 26.0), (72.6, 23.0), (77.0, 20.6), (83.0, 19.6), (87.0, 20.6), (88.6, 23.2), (85.6, 23.2), (82.0, 24.4), (76.0, 24.8)]


def skull(c, x, y, s, fill=tint("muted", 0.88), width=0.8):
    """The skull of Lystrosaurus from the right side, 21 units long; (x, y) is the place of the point (0, 0)."""
    c.polygon(put(curve([(84.6, 25.6), (84.9, 21.0), (84.0, 16.6), (86.2, 20.5), (86.9, 25.0)], 6, True), x, y, s), fill="white", color="ink", width=width * 0.9)
    c.polygon(put(curve(JAW, 5, True), x, y, s), fill=fill, color="ink", width=width)
    c.polygon(put(curve(SKULL, 5, True), x, y, s), fill=fill, color="ink", width=width)
    c.polygon(put(oval(81.4, 35.2, 2.7, 2.9), x, y, s), fill=tint("ink", 0.35), color="ink", width=width * 0.7)
    c.polygon(put(oval(86.0, 31.0, 0.9, 1.3, turn=20), x, y, s), fill=tint("ink", 0.35), color="ink", width=width * 0.6)
    c.polygon(put(oval(74.4, 33.2, 2.9, 4.0, turn=8), x, y, s), fill=tint("ink", 0.7), color="ink", width=width * 0.7)


def lystrosaurus(c, x, y, s):
    """Lystrosaurus from the side, 90 units long: the skull with a full line, the body restored in outline."""
    def leg(*pts, wide):
        return sh.tube(curve(pts, 8), np.interp(np.linspace(0, 1, 8 * (len(pts) - 1) + 1), np.linspace(0, 1, len(wide)), wide))
    far = [leg((30, 22), (35, 13), (31, 5), (36, 2.2), wide=[12, 8, 4.6, 4.2]), leg((61, 22), (69, 14), (66, 5), (71, 2.2), wide=[10, 7, 4.6, 4.2])]
    for q in far:
        c.polygon(put(q, x, y, s), fill=tint("membrane", 0.8), color="membrane", width=0.6, dash="dashed")
    parts = [sh.place(sh.blob(27, 12.2, rough=0, n=60), (40, 29.5), 3), leg((56, 31), (66, 34), (73, 34), wide=[20, 15, 14]),
             leg((18, 30), (9, 26), (1, 19), wide=[12, 6, 1.2]),
             leg((20, 26), (23, 15), (16, 5), (22, 2.4), wide=[16, 10, 5, 4.6]), leg((57, 26), (64, 15), (59, 5), (65, 2.4), wide=[14, 8.5, 5, 4.6])]
    c.polygon(put(sh.union(parts, 0.5, 0.8), x, y, s), fill=tint("membrane", 0.88), color="membrane", width=0.9, dash="dashed")
    skull(c, x, y, s)


# ---------------------------------------------------------------------------------- other things

def hand(c, x, y, long, turn=0.0, flip=False):
    """A hand seen from the back, `long` from the wrist to the tip of the middle finger; (x, y) is the wrist."""
    def f(*p, wide):
        return sh.tube(curve(p, 8), np.interp(np.linspace(0, 1, 8 * (len(p) - 1) + 1), [0, 0.9, 1], [wide, wide * 0.85, wide * 0.5]))
    parts = [oval(0.0, 0.29, 0.2, 0.25), sh.tube(curve([(0, 0.25), (0, 0.05), (0, -0.14)], 8), np.linspace(0.34, 0.26, 17)),
             f((-0.13, 0.4), (-0.15, 0.65), (-0.165, 0.9), wide=0.095), f((-0.04, 0.42), (-0.045, 0.7), (-0.05, 1.0), wide=0.1),
             f((0.05, 0.42), (0.065, 0.68), (0.08, 0.94), wide=0.095), f((0.13, 0.38), (0.165, 0.58), (0.2, 0.77), wide=0.08),
             f((-0.1, 0.15), (-0.25, 0.32), (-0.36, 0.55), wide=0.115)]
    c.polygon(put(sh.union(parts, 0.012, 1.5), x, y, long, turn, flip), fill=tint("rna", 0.75), color="ink", width=0.8)
    for u, v in ((-0.165, 0.86), (-0.05, 0.955), (0.079, 0.9), (0.197, 0.735)):
        c.polygon(put(oval(u, v, 0.026, 0.04), x, y, long, turn, flip), fill=tint("rna", 0.9), color="ink", width=0.35)


def thermometer(c, x, y, high, level=0.7):
    r = 0.085 * high
    c.polygon(sh.tube(np.array([(x, y), (x, y + high)]), np.array([r * 1.3, r * 1.3])), fill="white", color="ink", width=0.7)
    c.circle((x, y), r * 1.25, fill=tint("energy", 0.2), color="ink", width=0.7, n=30)
    c.path([(x, y), (x, y + high * level)], color=tint("energy", 0.2), width=r * 0.75 * 72)
    for k in range(4):
        yy = y + high * (0.3 + 0.18 * k)
        c.path([(x + r * 0.65, yy), (x + r * 1.5, yy)], color="ink", width=0.5)


def layers(c, x0, x1, y0, y1, n, color="muted", width=0.5, bend=0.0):
    """n thin lines across a bed."""
    for k in range(1, n + 1):
        y = y0 + (y1 - y0) * k / (n + 1)
        c.path(curve([(x0, y), ((x0 + x1) / 2, y + bend), (x1, y)], 8), color=color, width=width)
