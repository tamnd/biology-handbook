"""Helpers shared by the figures of E4, Chapter 8, "Shells, reefs and the first great loss".

Every canvas is drawn in inches, except the plots, which work in the units of the data. The animals are drawn for this
book from the descriptions that each figure program names. Hard parts, which are found, have the full tint; soft parts
and all else that is restored have the light tint or a dashed line."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "E4"
W = 5.29
LINE = 0.165
HARD = tint("membrane", 0.52)       # shell and cover: found
SHELL = tint("membrane", 0.72)
SOFT = tint("rna", 0.80)            # soft body: restored
SEA = tint("water", 0.86)
MUD = tint("muted", 0.74)
LIME = tint("muted", 0.86)
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "ordovician-genera", "extract")


def rows(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def say(c, x, y, words, pos="center", color="ink", **kw):
    for k, one in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - LINE * k), "\\strut " + one, pos=pos, color=color, **kw)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=48, turn=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0, False)


def curve(pts, n=12, closed=False):
    return sh.spline(np.array(pts, float), n=n, closed=closed)


def put(pts, x, y, s=1.0, turn=0.0, flip=False):
    return sh.place(np.asarray(pts, float), (x, y), turn, s, flip)


def both(upper):
    """A closed outline from its upper half, mirrored at the axis y = 0."""
    u = np.array(upper, float)
    return np.vstack([u, u[::-1] * np.array([1, -1])])


# ------------------------------------------------------------------------------------------------ trilobites
def trilobite(c, x, y, s, turn=0.0, rings=11, fill=HARD, width=0.8, detail=True):
    """A trilobite from above, of the length s, with its head to the right (turn = 0)."""
    q = lambda p: put(p, x, y, s, turn)                                              # noqa: E731
    x0, x1 = 0.17, -0.31
    half = lambda t: 0.275 - 0.10 * t ** 1.6                                         # noqa: E731
    axis = lambda t: 0.095 - 0.035 * t                                               # noqa: E731
    step = (x0 - x1) / rings
    tail = curve([(x1 + 0.01, 0.172), (-0.37, 0.155), (-0.44, 0.09), (-0.465, 0.0)], 8)
    c.polygon(q(both(tail)), fill=fill, color="ink", width=width)
    if detail:
        for k in range(1, 5):
            u = x1 - 0.028 * k
            v = 0.150 - 0.026 * k
            for m in (1, -1):
                c.path(q([(u + 0.02, m * 0.05), (u - 0.02, m * v)]), color="ink", width=width * 0.5)
    c.polygon(q(both(curve([(x1 + 0.01, 0.06), (-0.38, 0.045), (-0.425, 0.0)], 6))), fill=fill, color="ink", width=width * 0.7)
    for k in reversed(range(rings)):
        t = (k + 0.5) / rings
        a, b = x0 - step * k, x0 - step * (k + 1)
        h, g = half(t), axis(t)
        for m in (1, -1):
            p = curve([(a, m * g), (a - 0.002, m * (g + 0.55 * (h - g))), (a - 0.012, m * h * 0.97), (b - 0.022, m * h), (b - 0.006, m * (g + 0.55 * (h - g))), (b, m * g)], 5)
            c.polygon(q(p), fill=fill, color="ink", width=width * 0.75)
            if detail:
                c.path(q([((a + b) / 2, m * (g + 0.02)), ((a + b) / 2 - 0.008, m * h * 0.8)]), color="ink", width=width * 0.4)
        c.polygon(q(curve([(a + 0.006, 0), (a, g), (b, g), (b + 0.006, 0), (b, -g), (a, -g)], 5, True)), fill=fill, color="ink", width=width * 0.75)
    head = curve([(x0 - 0.045, 0.300), (x0 + 0.06, 0.292), (0.33, 0.235), (0.43, 0.135), (0.465, 0.0)], 10)
    inner = curve([(x0, 0.262), (x0 + 0.002, 0.13), (x0, 0.0)], 6)
    top = np.vstack([inner[::-1], head])
    c.polygon(q(both(top)), fill=fill, color="ink", width=width)
    if detail:
        c.path(q(both(curve([(x0 + 0.035, 0.265), (0.31, 0.21), (0.405, 0.12), (0.438, 0.0)], 8))), color="ink", width=width * 0.5)
    c.polygon(q(both(curve([(x0 + 0.012, 0.09), (0.27, 0.095), (0.36, 0.085), (0.402, 0.0)], 8))), fill=fill, color="ink", width=width)
    for u in (0.215, 0.255, 0.30):
        for m in (1, -1):
            c.path(q([(u, m * 0.092), (u - 0.012, m * 0.045)]), color="ink", width=width * 0.7)
    for m in (1, -1):
        c.polygon(q(put(oval(0, 0, 0.036, 0.020, 24), 0.275, m * 0.158, 1.0, -14 * m)), fill="ink", color="ink", width=0.4)


def trilobite_side(c, x, y, s, flip=False, width=0.7):
    """A trilobite that walks to the right, from the side, of the length s, with its feet at the height y."""
    q = lambda p: put(p, x, y, s, 0.0, flip)                                         # noqa: E731
    for u in np.linspace(-0.36, 0.30, 11):
        c.path(q([(u, 0.10), (u + 0.035, 0.05), (u + 0.02, 0.0)]), color="ink", width=width * 0.9)
    for m in (0.30, 0.22):
        c.spline(q([(0.44, 0.08), (0.56, 0.12 + (m - 0.22)), (0.70, m * 0.7)]), color="ink", width=width * 0.8)
    body = curve([(-0.49, 0.07), (-0.40, 0.145), (-0.15, 0.225), (0.10, 0.245), (0.30, 0.245), (0.43, 0.18), (0.48, 0.07)], 10)
    c.polygon(q(np.vstack([body, [(0.48, 0.065), (-0.49, 0.065)]])), fill=HARD, color="ink", width=width)
    for u in np.linspace(-0.33, 0.12, 9):
        t = float(np.interp(u, body[:, 0], body[:, 1]))
        c.spline(q([(u + 0.012, t - 0.005), (u, 0.13), (u - 0.022, 0.065)]), color="ink", width=width * 0.6)
    c.spline(q([(0.155, 0.243), (0.145, 0.15), (0.10, 0.065)]), color="ink", width=width * 1.1)
    c.polygon(q(oval(0.285, 0.185, 0.042, 0.03, 24)), fill="ink", color="ink", width=0.4)


def ampyx(c, x, y, s, width=0.7):
    """Ampyx from above, head to the right, with a body of the length s: no eyes, one spine in front and two that
    point back. After the fossils in Vannier and co-workers (2019)."""
    q = lambda p: put(p, x, y, s)                                                    # noqa: E731
    for m in (1, -1):
        c.path(q(curve([(0.13, m * 0.40), (-0.10, m * 0.47), (-0.60, m * 0.50), (-1.35, m * 0.43)], 10)), color="ink", width=width * 1.5)
    c.path(q([(0.45, 0.0), (1.12, 0.0)]), color="ink", width=width * 1.8)
    tail = both(curve([(-0.24, 0.36), (-0.36, 0.26), (-0.46, 0.12), (-0.50, 0.0)], 8))
    c.polygon(q(tail), fill=HARD, color="ink", width=width)
    c.path(q([(-0.24, 0.09), (-0.47, 0.03), (-0.47, -0.03), (-0.24, -0.09)]), color="ink", width=width * 0.6)
    n, x0, x1 = 6, 0.13, -0.26
    d = (x0 - x1) / n
    for k in reversed(range(n)):
        a, b = x0 - d * k, x0 - d * (k + 1)
        h = 0.40 - 0.006 * k
        c.polygon(q([(a, h), (b, h - 0.012), (b, -h + 0.012), (a, -h)]), fill=HARD, color="ink", width=width * 0.7)
    for m in (1, -1):
        c.path(q([(x0, m * 0.12), (x1, m * 0.09)]), color="ink", width=width * 0.7)
    head = both(np.vstack([[(0.13, 0.0)], curve([(0.13, 0.41), (0.24, 0.36), (0.38, 0.20), (0.47, 0.0)], 8)]))
    c.polygon(q(head), fill=HARD, color="ink", width=width)
    c.polygon(q(both(curve([(0.14, 0.09), (0.28, 0.125), (0.42, 0.09), (0.52, 0.0)], 8))), fill=SHELL, color="ink", width=width * 0.8)


# ------------------------------------------------------------------------------------------------ other animals of the sea floor
def lamp_shell(c, x, y, s, turn=0.0, flip=False, ribs=11, fill=SHELL, width=0.7):
    """A ribbed lamp shell in front view, with the straight hinge below and the edge above; s is its width."""
    q = lambda p: put(p, x, y, s, turn, flip)                                        # noqa: E731
    edge = curve([(-0.50, 0.02), (-0.49, 0.22), (-0.36, 0.48), (-0.12, 0.62), (0.12, 0.62), (0.36, 0.48), (0.49, 0.22), (0.50, 0.02)], 8)
    c.polygon(q(np.vstack([edge, [(0.10, -0.04), (0.0, -0.07), (-0.10, -0.04)]])), fill=fill, color="ink", width=width)
    for k in range(1, ribs):
        e = edge[int(k * (len(edge) - 1) / ribs)]
        c.spline(q([(e[0] * 0.10, -0.02), (e[0] * 0.62, e[1] * 0.52), (e[0] * 0.97, e[1] * 0.97)]), color="ink", width=width * 0.55)


def sea_lily(c, foot, top, s, arms=9, sway=0.05, width=0.7, step=0.055, soft=True):
    """A sea lily: a stalk of discs from foot to top and a crown of arms of the length s."""
    foot, top = np.array(foot, float), np.array(top, float)
    mid = (foot + top) / 2 + np.array([sway, 0])
    p = curve([foot, mid, top], 40)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    n = int(d[-1] / step)
    for k in range(3):
        a = math.radians((-160, -90, -20)[k])
        c.spline([foot, foot + np.array([0.5 * math.cos(a), 0.4 * math.sin(a)]) * 0.12 * s / 0.6, foot + np.array([math.cos(a), math.sin(a)]) * 0.16 * s / 0.6], color="ink", width=width * 1.3)
    for t in np.linspace(0, d[-1], n):
        q = np.array([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])])
        v = np.array([np.interp(t + 0.02, d, p[:, 0]), np.interp(t + 0.02, d, p[:, 1])]) - np.array([np.interp(t - 0.02, d, p[:, 0]), np.interp(t - 0.02, d, p[:, 1])])
        ang = math.degrees(math.atan2(v[1], v[0])) - 90
        c.polygon(put(sh.capsule(1.0, 0.5), *q, 0.095 * s / 0.6, ang), fill=HARD, color="ink", width=width * 0.6)
    x, y = top
    fan = np.linspace(-1, 1, arms)
    for f in fan:
        e = np.array([x + 0.62 * f * s, y + s * (1.02 - 0.42 * f * f)])
        a = curve([(x + 0.10 * f * s, y + 0.12 * s), (x + 0.42 * f * s, y + 0.50 * s), e], 14)
        nr = sh.normals(a)
        for k in range(8, len(a) - 1, 2):
            t = a[k] - a[k - 1]
            t = t / np.hypot(*t)
            for g in (1, -1):
                c.segment(a[k], a[k] + (nr[k] * g * 0.055 + t * 0.045) * s, color="ink", width=width * 0.45)
        c.path(a, color="ink", width=width * 1.6)
    c.polygon(np.array([(x - 0.05 * s, y - 0.01), (x - 0.15 * s, y + 0.13 * s), (x - 0.09 * s, y + 0.2 * s), (x + 0.09 * s, y + 0.2 * s), (x + 0.15 * s, y + 0.13 * s), (x + 0.05 * s, y - 0.01)]), fill=HARD, color="ink", width=width)
    c.path([(x - 0.15 * s, y + 0.13 * s), (x, y + 0.07 * s), (x + 0.15 * s, y + 0.13 * s)], color="ink", width=width * 0.6)


def moss(c, x, y, s, key="moss", width=0.7, dots=True, flip=False):
    """A branched colony of moss animals, about s high, with the rooms as dots."""
    m = -1 if flip else 1
    limbs = [([(0, 0), (0.02, 0.22), (-0.03, 0.42)], 0.17), ([(-0.02, 0.38), (-0.14, 0.60), (-0.30, 0.78)], 0.14), ([(-0.02, 0.38), (0.12, 0.62), (0.13, 0.95)], 0.14),
             ([(0.02, 0.20), (0.20, 0.36), (0.38, 0.50)], 0.13), ([(0.10, 0.60), (0.26, 0.76), (0.36, 0.92)], 0.11), ([(-0.14, 0.58), (-0.14, 0.80), (-0.10, 0.98)], 0.11)]
    out = []
    for pts, wd in limbs:
        p = curve([(m * a * s + x, b * s + y) for a, b in pts], 12)
        v = np.full(len(p), wd * s)
        v[-3:] = wd * s * np.array([0.9, 0.7, 0.35])
        out.append(sh.tube(p, v))
    u = sh.union(out, grain=0.012 * s / 0.6)
    c.polygon(u, fill=SHELL, color="ink", width=width)
    if dots:
        step = 0.055 * s / 0.6 if s > 0.5 else 0.05
        for i, a in enumerate(np.arange(x - 0.5 * s, x + 0.5 * s, step)):
            for b in np.arange(y + 0.03, y + s, step):
                b = b + (step / 2 if i % 2 else 0)
                if sh.inside(u, [(a + 0.02 * k, b + 0.02 * j) for k, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]).all():
                    c.circle((a, b), 0.0085, fill="ink", color=None, n=8)


def horn_coral(c, x, y, s, turn=0.0, width=0.7, arms=True):
    """A horn coral of the height s, its tip below."""
    q = lambda p: put(p, x, y, s, turn)                                              # noqa: E731
    if arms:
        for k, a in enumerate(np.linspace(-1, 1, 13)):
            b = 0.30 * math.sqrt(max(0, 1 - a * a))
            c.spline(q([(0.10 + 0.26 * a, 0.96 + 0.05 * b), (0.10 + 0.36 * a, 1.13 + 0.12 * b), (0.10 + 0.47 * a, 1.19 + 0.25 * b)]), color=tint("rna", 0.45), width=width * 2.2)
    left = curve([(-0.20, 0.0), (-0.17, 0.35), (-0.24, 0.70), (-0.20, 0.98)], 10)
    right = curve([(0.40, 0.98), (0.30, 0.62), (0.10, 0.25), (-0.20, 0.0)], 10)
    c.polygon(q(np.vstack([left, right])), fill=HARD, color="ink", width=width)
    for t in (0.18, 0.30, 0.44, 0.58, 0.72, 0.86):
        i, j = int(t * (len(left) - 1)), int((1 - t) * (len(right) - 1))
        a, b = left[i], right[j]
        c.spline(q([a, (a + b) / 2 + np.array([0.01, -0.035]), b]), color="ink", width=width * 0.6)
    c.polygon(q(oval(0.10, 0.98, 0.30, 0.085)), fill=SHELL, color="ink", width=width)
    for a in np.linspace(0, 2 * math.pi, 18, endpoint=False):
        c.path(q([(0.10 + 0.13 * math.cos(a), 0.98 + 0.036 * math.sin(a)), (0.10 + 0.29 * math.cos(a), 0.98 + 0.08 * math.sin(a))]), color="ink", width=width * 0.5)


def cone(c, tip, end, wide, walls=0, room=0.3, tube=False, fill=HARD, width=0.8, bands=0, outline=True):
    """A straight cone from its tip to the open end. bands: cross bands on the outside; walls: walls of a cut shell."""
    tip, end = np.array(tip, float), np.array(end, float)
    u = end - tip
    ln = np.hypot(*u)
    u = u / ln
    o = np.array([-u[1], u[0]])
    at = lambda t, v: tip + u * t * ln + o * v * wide * t / 2                         # noqa: E731
    blunt = 0.03
    if outline:
        c.polygon([at(blunt, 1), tip + u * 0.004 * ln, at(blunt, -1), at(1, -1), at(1, 1)], fill=fill, color="ink", width=width)
    for k in range(bands):
        t = 0.10 + 0.88 * k / max(bands - 1, 1)
        c.spline([at(t, 1), at(t + 0.012, 0), at(t, -1)], color="ink", width=width * 0.6)
    if walls:
        last = 1 - room
        ts = [last * (0.80 ** k) for k in range(walls)]
        for k, t in enumerate(ts):
            sag = 0.10 * wide * t / ln
            c.spline([at(t, 1), at(t - 0.7 * sag, 0.6), at(t - sag, 0), at(t - 0.7 * sag, -0.6), at(t, -1)], color="ink", width=width * 1.3)
        if tube:
            for m in (1, -1):
                c.path([at(ts[-1] * 0.7, 0.10 * m), at(last - 0.06 * wide / ln, 0.10 * m)], color="ink", width=width * 0.8)
    return at


def arms(c, x, y, s, turn=0.0, n=8, width=0.7):
    """A bunch of arms, a head with an eye and the start of the body, restored; the arms point to the right."""
    q = lambda p: put(p, x, y, s, turn)                                              # noqa: E731
    for k, a in enumerate(np.linspace(-1, 1, n)):
        p = curve([(0.10, 0.20 * a), (0.42, 0.34 * a), (0.78, 0.40 * a + 0.05 * (-1) ** k), (1.02, 0.30 * a - 0.04 * (-1) ** k)], 10)
        c.polygon(q(sh.tube(p, np.linspace(0.105, 0.02, len(p)))), fill=SOFT, color="ink", width=width * 0.7)
    h = q(curve([(-0.10, 0.40), (0.10, 0.38), (0.24, 0.24), (0.26, 0.0), (0.24, -0.24), (0.10, -0.38), (-0.10, -0.40)], 8))
    c.polygon(h, fill=SOFT, color=None)
    c.path(h, color="ink", width=width)
    c.polygon(q(oval(0.08, 0.17, 0.075, 0.075, 24)), fill="white", color="ink", width=width * 0.8)
    c.polygon(q(oval(0.09, 0.17, 0.03, 0.03, 16)), fill="ink", color=None)


def person(c, x, y, h, fill=tint("muted", 0.45)):
    """A person of the height h who stands at (x, y)."""
    q = lambda p: put(p, x, y, h)                                                    # noqa: E731
    parts = [sh.tube(curve([(m * 0.055, 0.50), (m * 0.06, 0.26), (m * 0.055, 0.02)], 8), np.linspace(0.095, 0.055, 17)) for m in (1, -1)]
    parts += [sh.tube(curve([(m * 0.10, 0.80), (m * 0.145, 0.63), (m * 0.14, 0.45)], 8), np.linspace(0.06, 0.04, 17)) for m in (1, -1)]
    for p in parts:
        c.polygon(q(p), fill=fill, color=fill, width=0.3)
    c.polygon(q(curve([(-0.11, 0.81), (0.0, 0.84), (0.11, 0.81), (0.095, 0.62), (0.10, 0.47), (0.0, 0.45), (-0.10, 0.47), (-0.095, 0.62)], 6, True)), fill=fill, color=fill, width=0.3)
    c.polygon(q(oval(0, 0.93, 0.058, 0.07)), fill=fill, color=fill, width=0.3)


def bar(c, x0, x1, y, words, tick=0.035, below=True):
    c.segment((x0, y), (x1, y), color="ink", width=1.1)
    for x in (x0, x1):
        c.segment((x, y - tick), (x, y + tick), color="ink", width=1.1)
    say(c, (x0 + x1) / 2, y + (-0.12 if below else 0.12), words)


def hash_layer(c, x0, x1, y0, y1, n, key, s=0.09):
    """A layer of broken shell pieces."""
    r = np.random.default_rng(sum(map(ord, key)))
    for k in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        a, kind, z = r.uniform(0, 360), k % 4, s * r.uniform(0.7, 1.25)
        if kind == 0:
            c.path(put(curve([(-0.5, 0), (-0.25, 0.22), (0.2, 0.25), (0.5, 0.02)], 6), x, y, z, a), color="ink", width=1.0)
        elif kind == 1:
            c.circle((x, y), 0.3 * z, fill="white", color="ink", width=0.6, n=18)
            c.circle((x, y), 0.09 * z, fill="ink", color=None, n=8)
        elif kind == 2:
            c.polygon(put(sh.capsule(1.0, 0.36), x, y, z, a), fill=SHELL, color="ink", width=0.6)
        else:
            c.polygon(put([(-0.4, -0.2), (0.4, -0.1), (0.25, 0.3), (-0.2, 0.3)], x, y, 0.8 * z, a), fill=HARD, color="ink", width=0.6)


def small_fish(c, x, y, s=1.0, width=0.7):
    """A small sign for a jawed fish with an armoured head, 0.55 s long, its head to the left."""
    body = curve([(-0.27, 0.005), (-0.17, 0.095), (0.0, 0.10), (0.14, 0.03), (0.28, 0.12), (0.22, 0.0), (0.25, -0.10), (0.13, -0.02), (-0.02, -0.08), (-0.18, -0.07)], 6, True)
    head = curve([(-0.27, 0.005), (-0.17, 0.095), (-0.06, 0.112), (-0.05, 0.0), (-0.07, -0.085), (-0.18, -0.07)], 6, True)
    c.polygon(put(body, x, y, s), fill=SOFT, color="ink", width=width)
    c.polygon(put(head, x, y, s), fill=HARD, color="ink", width=width)
    c.circle((x - 0.17 * s, y + 0.035 * s), 0.016 * s, fill="ink", color=None, n=14)
    c.path(put([(-0.27, -0.005), (-0.18, -0.025)], x, y, s), color="ink", width=width)
