"""A2, Chapter 4, fig:a2-04-three-bones (section 1). A whole bone, a bone without its mineral and a bone without its collagen."""

import math

import numpy as np

from _a2_04 import BONE, GREY, PALE, long_bone, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import MAIN

W, H = w(1), 2.75
S = 0.62
T = np.linspace(0, 2 * math.pi, 73)


def turned(p):
    return p[:, ::-1] * [1, 1]


def inset(c, ropes, crystals):
    o, r = np.array([0.0, 1.62]), 0.52
    c.circle(o, r, fill="white", color=None)
    for k, y in enumerate(np.linspace(-0.40, 0.40, 5)):
        h = math.sqrt(max(r * r - (abs(y) + 0.05) ** 2, 0.01)) + 0.03
        xs = np.linspace(-h, h, 40)
        ys = y + 0.02 * np.sin(6 * xs + k)
        p = np.stack([xs, ys], axis=1) + o
        if ropes:
            c.shapes([sh.tube(p, 0.075)], fill=tint("accent", 0.55), color="accent", width=0.5, spline=False, layer=MAIN, clip=o + r * np.stack([np.cos(T), np.sin(T)], axis=1))
        if crystals and k < 4:
            for x in np.arange(-h + 0.06, h - 0.03, 0.115):
                q = o + [x + 0.03 * (k % 2), y + 0.10]
                if math.hypot(*(q - o)) < r - 0.06:
                    c.polygon(np.array([(-0.04, -0.016), (0.03, -0.024), (0.045, 0.014), (-0.03, 0.024)]) + q, fill=GREY, color="ink", width=0.3)
    c.circle(o, r, color="ink", width=0.9)


def stands(c):
    for m in (-1, 1):
        c.polygon([(m * S - 0.09, 0), (m * S + 0.09, 0), (m * S + 0.05, 0.42), (m * S - 0.05, 0.42)], fill=PALE, color="ink", width=0.7)
    c.segment((-0.8, 0), (0.8, 0), width=0.8)


@figure("a2-04-three-bones", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three bones of the same form in three panels. Panel a, whole: a straight bone that holds a weight on its middle, with a small inset of ropes with "
            "crystals between them. Panel b, without mineral: the bone hangs down in a curve, with an inset of ropes and no crystals. Panel c, without collagen: "
            "the bone has broken into pieces, with an inset of crystals and no ropes.")
def three(a, b, d):
    for c in (a, b, d):
        c.view(-0.84, 0.84, 0, 2.16)
        stands(c)
    flat = turned(long_bone(0, -0.76, 0.76, 0.055, 0.12))
    a.polygon(flat + [0, 0.53], fill=BONE, color="ink", width=1.0)
    a.polygon([(-0.15, 0.59), (0.15, 0.59), (0.11, 0.88), (-0.11, 0.88)], fill=GREY, color="ink", width=0.8)
    a.circle((0, 0.93), 0.05, color="ink", width=1.4)
    inset(a, True, True)
    a.caption = "whole"

    line = sh.spline([(-0.76, 0.44), (-0.62, 0.545), (-0.42, 0.44), (-0.18, 0.22), (0.0, 0.17), (0.18, 0.22), (0.42, 0.44), (0.62, 0.545), (0.76, 0.44)], 10)
    b.polygon(bent(flat, line), fill=BONE, color="ink", width=1.0)
    inset(b, True, False)
    b.caption = "without mineral"

    for lo, hi, dx, dy, ang in ((-0.80, -0.34, 0.02, 0.53, 4), (0.36, 0.80, -0.02, 0.53, -5), (-0.33, -0.04, 0.02, 0.10, 14), (-0.03, 0.18, 0.02, 0.10, -22), (0.19, 0.35, 0.03, 0.08, 35)):
        p = piece(flat, lo, hi)
        m = p.mean(0)
        d.polygon(sh.place(p - m, m + [dx, dy], ang), fill=BONE, color="ink", width=0.9)
    rs = np.random.RandomState(4)
    for x, y in zip(rs.uniform(-0.42, 0.42, 14), rs.uniform(0.02, 0.07, 14), strict=True):
        d.circle((x, y), 0.012, fill="ink", color=None)
    inset(d, False, True)
    d.caption = "without collagen"


def bent(p, line):
    """The bone p along a bent line of the same length."""
    q = sh.resample(line, n=200)
    nr = sh.normals(q)
    if nr[100][1] < 0:
        nr = -nr
    t = np.clip((p[:, 0] + 0.76) / 1.52 * 199, 0, 199)
    f = lambda a: np.stack([np.interp(t, np.arange(200), a[:, i]) for i in (0, 1)], axis=1)      # noqa: E731
    return f(q) + f(nr) * p[:, 1:2]


def piece(p, lo, hi):
    """The part of the bone between two places, with rough ends."""
    top = [(x, y) for x, y in p if lo < x < hi and y > 0]
    low = [(x, y) for x, y in p if lo < x < hi and y <= 0]
    top.sort()
    low.sort(reverse=True)
    r = [] if hi >= 0.76 else [(hi + 0.03, 0.03), (hi - 0.03, 0.0), (hi + 0.02, -0.03)]
    s = [] if lo <= -0.76 else [(lo - 0.02, -0.03), (lo + 0.03, 0.0), (lo - 0.03, 0.03)]
    return np.array(top + r + low + s)
