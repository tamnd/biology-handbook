"""Helpers shared by the figures of F12, Chapter 9, "The dog that was a wolf". One unit of a drawing is one inch on the page.

`dog` draws an animal of the dog family from the side, looking to the right, from the numbers of its kind in KINDS. In its own
box the ground is y = 0 and the top of the shoulder is y = 1, so `s` is the height of the shoulder on the page.
"""

import functools

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.45)
MID = tint("ink", 0.62)
DARK = tint("ink", 0.18)
PALE = tint("muted", 0.72)
FAINT = tint("muted", 0.88)
SHADE = tint("accent", 0.80)
RED = tint("accent", 0.42)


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


def limb(pts, wide):
    """A tube along a smooth line through the points; wide gives the width at each point."""
    p = sh.spline(list(pts), 8)
    t = np.linspace(0, 1, len(p))
    return sh.tube(p, np.interp(t, np.linspace(0, 1, len(wide)), wide))


# leg: height of the belly line, body: half length of the trunk, chest: lowest point of the chest, bulk: width of the legs,
# neck: place of the head, skull: its radius, muzzle: its length and width, ear and tail: a form, coat: depth of the fringe.
BASE = dict(body=0.50, belly=0.52, chest=0.45, bulk=1.0, head=(0.68, 1.21), skull=0.150, neck=(0.36, 0.26), muzzle=(0.19, 0.125), drop=-14, ear="up", tail="sickle",
            coat=0.0)
KINDS = {
    "village": {},
    "wolf": dict(body=0.55, belly=0.50, chest=0.43, bulk=1.05, head=(0.76, 1.11), skull=0.165, neck=(0.40, 0.32), muzzle=(0.21, 0.145), ear="up", tail="low", coat=0.022),
    "dane": dict(body=0.48, belly=0.58, chest=0.46, bulk=0.95, head=(0.64, 1.31), skull=0.130, neck=(0.34, 0.21), muzzle=(0.19, 0.145), drop=-10, ear="hang", tail="down"),
    "collie": dict(body=0.55, belly=0.47, chest=0.41, bulk=1.0, head=(0.73, 1.17), skull=0.150, neck=(0.38, 0.29), muzzle=(0.18, 0.125), ear="half", tail="plume", coat=0.03),
    "pom": dict(body=0.46, belly=0.30, chest=0.26, bulk=0.85, head=(0.50, 1.17), skull=0.23, neck=(0.62, 0.62), muzzle=(0.10, 0.13), drop=-8, ear="tiny", tail="over", coat=0.05),
    "pug": dict(body=0.58, belly=0.38, chest=0.30, bulk=1.35, head=(0.66, 1.16), skull=0.25, neck=(0.54, 0.44), muzzle=(0.05, 0.22), drop=0, ear="fold", tail="curl"),
    "fox": dict(body=0.66, belly=0.50, chest=0.44, bulk=0.75, head=(0.86, 1.10), skull=0.165, neck=(0.40, 0.31), muzzle=(0.22, 0.09), drop=-12, ear="big", tail="brush", coat=0.02),
}


@functools.lru_cache(maxsize=None)
def shape_of(kind):
    """The parts of an animal in its own box: far legs, outline, tail, ears, eye, nose, and lines."""
    k = {**BASE, **KINDS[kind]}
    b, belly, chest, z = k["body"], k["belly"], k["chest"], k["bulk"]
    trunk = closed((b * 0.62, 1.0), (0.05, 0.955), (-b * 0.62, 0.965), (-b * 0.98, 0.85), (-b * 1.02, 0.68), (-b * 0.62, belly + 0.06), (-0.05, belly), (b * 0.45, chest),
                   (b * 0.92, chest + 0.12), (b * 1.04, 0.74), (b * 0.90, 0.93))
    fx, rx = b * 0.70, -b * 0.80

    def front(d):
        return [limb([(fx + d, 0.72), (fx - 0.01 + d, 0.42), (fx + 0.005 + d, 0.22), (fx + d, 0.05)], (0.20 * z, 0.115 * z, 0.085 * z, 0.08 * z)),
                limb([(fx - 0.01 + d, 0.035), (fx + 0.075 + d, 0.03)], (0.07 * z, 0.06 * z))]

    def rear(d):
        return [limb([(rx + 0.06 + d, 0.76), (rx + 0.10 + d, 0.50), (rx - 0.03 + d, 0.27), (rx - 0.005 + d, 0.05)], (0.36 * z**0.5, 0.20 * z, 0.09 * z, 0.08 * z)),
                limb([(rx - 0.01 + d, 0.035), (rx + 0.08 + d, 0.03)], (0.07 * z, 0.06 * z))]

    hx, hy = k["head"]
    r = k["skull"]
    n0, n1 = k["neck"]
    neck = limb([(b * 0.60, 0.80), ((b * 0.75 + hx) / 2, (0.90 + hy) / 2), (hx - 0.02, hy - 0.01)], (n0 * 1.15, n0 * 0.95, n1))
    skull = oval(hx, hy, r * 1.08, r)
    m, mw = k["muzzle"]
    d = np.radians(k["drop"])
    way = np.array([np.cos(d), np.sin(d)])
    start = np.array([hx + r * 0.45, hy - r * 0.30])
    tip = start + way * (m + r * 0.55)
    snout = limb([tuple(start), tuple((start + tip) / 2), tuple(tip)], (r * 1.35, (r * 1.2 + mw) / 2, mw))
    body = [trunk, *front(0), *rear(0), neck, skull, snout]
    if kind == "pom":
        body += [oval(0.24, 0.72, 0.40, 0.42), oval(-0.22, 0.68, 0.34, 0.34)]
    if kind == "collie":
        body += [closed((0.30, 0.86), (0.62, 0.92), (0.64, 0.66), (0.50, 0.44), (0.28, 0.40))]
    tails = {"sickle": ([(-b * 0.92, 0.88), (-b * 1.25, 1.02), (-b * 1.36, 1.24), (-b * 1.12, 1.38)], (0.11, 0.095, 0.075, 0.035)),
             "low": ([(-b * 0.90, 0.88), (-b * 1.18, 0.74), (-b * 1.26, 0.52), (-b * 1.24, 0.30)], (0.11, 0.17, 0.17, 0.05)),
             "down": ([(-b * 0.92, 0.90), (-b * 1.17, 0.74), (-b * 1.24, 0.52), (-b * 1.38, 0.38)], (0.10, 0.07, 0.05, 0.025)),
             "plume": ([(-b * 0.90, 0.88), (-b * 1.20, 0.70), (-b * 1.34, 0.44), (-b * 1.58, 0.36)], (0.10, 0.19, 0.20, 0.05)),
             "over": ([(-b * 0.86, 0.80), (-b * 1.12, 1.08), (-b * 0.80, 1.32), (-b * 0.30, 1.24)], (0.16, 0.34, 0.38, 0.12)),
             "curl": ([(-b * 0.92, 0.88), (-b * 1.12, 1.02), (-b * 0.96, 1.17), (-b * 0.78, 1.06), (-b * 0.90, 0.99)], (0.12, 0.11, 0.10, 0.08, 0.05)),
             "brush": ([(-b * 0.90, 0.88), (-b * 1.25, 0.76), (-b * 1.62, 0.58), (-b * 2.05, 0.52)], (0.12, 0.24, 0.29, 0.05))}
    tail = limb(*tails[k["tail"]])
    ears = {"up": [(-0.75, 0.62), (-0.62, 2.05), (0.30, 0.86)], "big": [(-0.85, 0.55), (-0.62, 2.35), (0.34, 0.86)], "tiny": [(-0.45, 0.80), (-0.10, 1.62), (0.34, 0.86)]}
    e = k["ear"]
    if e in ears:
        p = np.array(ears[e]) * r + (hx, hy)
        near = sh.soften(sh.resample(p, 40, closed=True), 2)
        far = near + (0.42 * r, 0.02)
    elif e == "half":
        near = closed((hx - 0.80 * r, hy + 0.60 * r), (hx - 0.62 * r, hy + 1.45 * r), (hx - 0.15 * r, hy + 1.62 * r), (hx + 0.32 * r, hy + 1.10 * r), (hx + 0.02 * r, hy + 1.22 * r),
                      (hx + 0.05 * r, hy + 0.80 * r), n=5)
        far = near + (0.45 * r, 0.02)
    elif e == "hang":
        near = closed((hx - 0.62 * r, hy + 0.80 * r), (hx + 0.02 * r, hy + 0.62 * r), (hx + 0.02 * r, hy - 0.30 * r), (hx - 0.36 * r, hy - 0.95 * r), (hx - 0.72 * r, hy - 0.10 * r), n=6)
        far = None
    else:
        near = closed((hx - 0.70 * r, hy + 0.86 * r), (hx - 0.08 * r, hy + 0.80 * r), (hx + 0.02 * r, hy + 0.20 * r), (hx - 0.40 * r, hy + 0.02 * r), n=6)
        far = None
    out = sh.union(body, 0.008, 1.6)
    if k["coat"]:
        out = fringe(out, k["coat"], 0.11, lambda p: p[1] > 0.32 and p[0] < hx + 0.2 * r)
        tail = fringe(tail, k["coat"], 0.11, lambda p: True)
    nose = oval(*(tip + way * mw * 0.30 + (0, mw * 0.16)), mw * 0.24 if kind != "pug" else 0.035, mw * 0.20 if kind != "pug" else 0.03, n=20)
    eye = oval(hx + r * 0.48, hy + r * 0.22, r * 0.12 + 0.004, r * 0.12 + 0.004, n=16)
    mouth = [tuple(tip + way * mw * 0.28 - (0, mw * 0.18)), tuple(start + way * m * 0.62 - (0, mw * 0.26)), tuple(start + way * m * 0.30 - (0, mw * 0.12))]
    return dict(far=[sh.union(front(0.10), 0.01, 1.2), sh.union(rear(0.13), 0.01, 1.2)], body=out, tail=tail, near=near, farear=far, nose=nose, eye=eye, mouth=mouth, head=(hx, hy, r),
                b=b, belly=belly, chest=chest)


def fringe(p, size, step, where):
    """An outline with a coat: soft tufts of uneven size along the parts for which `where` holds."""
    n = max(int(sh.length(p, True) / step), 8)
    q = sh.resample(p, 6 * n, closed=True)
    t = sh.normals(q, True)
    rs = sh.rng("coat", n)
    high = rs.uniform(0.5, 1.0, n)
    tuft = np.array([0.0, 0.25, 0.55, 0.9, 1.0, 0.35])
    d = np.array([size * high[i // 6] * tuft[i % 6] for i in range(len(q))]) * [1.0 if where(v) else 0.0 for v in q]
    if sh.area(q) < 0:
        d = -d
    return q + t * d[:, None]


def dog(c, q, kind="village", fill=GREY, k=1.0, far=None, white=False):
    """Draw it. q puts its box on the page, fill is the colour of the coat, k scales the lines."""
    a = shape_of(kind)
    dim = far or DARK
    for p in a["far"]:
        c.polygon(q(p), fill=dim, color="ink", width=0.6 * k)
    if a["farear"] is not None:
        c.polygon(q(a["farear"]), fill=dim, color="ink", width=0.6 * k)
    front_tail = kind in ("pom", "pug")
    if not front_tail:
        c.polygon(q(a["tail"]), fill=fill, color="ink", width=0.8 * k)
    c.polygon(q(a["body"]), fill=fill, color="ink", width=0.8 * k)
    if front_tail:
        c.polygon(q(a["tail"]), fill=fill, color="ink", width=0.8 * k)
    if white:
        c.polygon(q(closed((0.42, 1.02), (0.58, 1.00), (0.64, 0.80), (0.60, 0.60), (0.53, 0.50), (0.47, 0.72))), fill="white", color=None)
    c.polygon(q(a["near"]), fill=fill if kind != "pug" else dim, color="ink", width=0.7 * k)
    c.polygon(q(a["eye"]), fill="ink", color=None)
    c.polygon(q(a["nose"]), fill="ink", color=None)
    if kind != "pug":
        line(c, *q(a["mouth"]), width=0.6 * k)
    b = a["b"]
    line(c, *q([(b * 0.50, 0.74), (b * 0.52, 0.60), (b * 0.60, a["chest"] + 0.02)]), width=0.5 * k)
    line(c, *q([(-b * 0.44, 0.72), (-b * 0.40, 0.58), (-b * 0.52, 0.45)]), width=0.5 * k)


def tip_top(kind):
    """The highest point of the kind in its own box."""
    a = shape_of(kind)
    return max(a["body"][:, 1].max(), a["near"][:, 1].max(), a["tail"][:, 1].max())


def cut_head(c, q, skin, ear, air, wide, folds, palate, soft, thick, tongue, nose, fold=False, k=1.0):
    """One head cut in the middle: skin, way of the air (white), folds, hard and soft palate, tongue."""
    if not fold:
        c.polygon(q(closed(*ear, n=6)), fill=GREY, color="ink", width=0.9 * k)
    p = sh.spline(skin, 8)
    c.polygon(q(p), fill=PALE, color="ink", width=1.2 * k)
    if fold:
        c.polygon(q(closed(*ear, n=6)), fill=GREY, color="ink", width=0.9 * k)
    c.polygon(q(limb(air, wide)), fill="white", color="ink", width=0.8 * k)
    for f in folds:
        line(c, *q(f), width=1.0 * k, color="ink")
    c.polygon(q(closed(*tongue, n=6)), fill=MID, color="ink", width=0.7 * k)
    c.polygon(q(limb(palate, (0.05, 0.05))), fill="ink", color=None)
    c.polygon(q(limb(soft, thick)), fill=RED, color="ink", width=0.9 * k)
    c.polygon(q(closed(*nose, n=5)), fill="ink", color=None)
    c.polygon(q([(0.0, -0.005), (0.9, -0.005), (0.9, -0.16), (0.0, -0.16)]), fill="white", color=None)
    c.segment(*q([(0.0, 0.0), (0.76, 0.0)]), color="ink", width=1.2 * k)


LONG_NOSE = dict(
    skin=[(0.0, 0.0), (0.02, 0.60), (0.16, 1.22), (0.42, 1.52), (0.74, 1.52), (0.98, 1.34), (1.14, 1.17), (1.60, 1.10), (1.98, 1.05), (2.12, 0.96), (2.10, 0.82), (1.98, 0.74),
    (1.90, 0.60), (1.50, 0.50), (1.12, 0.38), (0.86, 0.20), (0.76, 0.0)],
    ear=[(0.16, 1.30), (0.12, 1.86), (0.24, 1.90), (0.50, 1.50)],
    air=[(2.13, 0.92), (1.90, 0.925), (1.50, 0.935), (1.14, 0.93), (0.86, 0.84), (0.62, 0.60), (0.48, 0.30), (0.42, 0.01)],
    wide=(0.06, 0.14, 0.23, 0.24, 0.24, 0.20, 0.17, 0.17),
    folds=[[(1.24, 0.98), (1.50, 0.985), (1.80, 0.96)], [(1.24, 0.90), (1.50, 0.90), (1.80, 0.905)]],
    palate=[(1.98, 0.80), (1.60, 0.785), (1.18, 0.775)], soft=[(1.18, 0.775), (1.02, 0.74), (0.88, 0.65)], thick=(0.05, 0.075, 0.05),
    tongue=[(1.88, 0.70), (1.50, 0.71), (1.12, 0.66), (0.92, 0.52), (1.06, 0.45), (1.40, 0.56), (1.76, 0.62)],
    nose=[(1.99, 1.06), (2.13, 1.00), (2.14, 0.945), (2.02, 0.965)],
)
SHORT_NOSE = dict(
    skin=[(0.0, 0.0), (0.02, 0.60), (0.12, 1.22), (0.38, 1.54), (0.76, 1.58), (1.06, 1.42), (1.17, 1.20), (1.20, 1.08), (1.27, 1.02), (1.28, 0.90), (1.24, 0.80), (1.31, 0.70),
    (1.24, 0.52), (1.02, 0.38), (0.84, 0.20), (0.76, 0.0)],
    ear=[(0.20, 1.34), (0.17, 1.10), (0.27, 0.92), (0.38, 1.08), (0.50, 1.38), (0.38, 1.44)],
    air=[(1.29, 0.98), (1.18, 0.98), (1.02, 0.96), (0.86, 0.88), (0.64, 0.64), (0.48, 0.32), (0.42, 0.01)],
    wide=(0.035, 0.09, 0.16, 0.20, 0.17, 0.13, 0.13),
    folds=[[(0.94, 1.00), (1.04, 1.01), (1.14, 0.99)], [(0.93, 0.94), (1.04, 0.955), (1.15, 0.955)], [(0.98, 0.90), (1.08, 0.91)]],
    palate=[(1.20, 0.87), (1.10, 0.84), (1.02, 0.81)], soft=[(1.03, 0.81), (0.86, 0.72), (0.68, 0.56), (0.55, 0.40)], thick=(0.08, 0.16, 0.16, 0.09),
    tongue=[(1.22, 0.76), (1.06, 0.72), (0.90, 0.58), (0.76, 0.42), (0.92, 0.36), (1.10, 0.50), (1.20, 0.62)],
    nose=[(1.18, 1.10), (1.27, 1.05), (1.30, 1.00), (1.20, 1.01)], fold=True,
)
