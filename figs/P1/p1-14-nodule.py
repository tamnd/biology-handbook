"""P1, Chapter 14, fig:p1-14-nodule (section 4). From the root to the guest. The arrangement follows micrographs of Lotus (suzaki2019) and of bean and soybean (kitaeva2022)."""

import math

import numpy as np

from _p1_14 import PINK, ROOT, SOIL, STEM, lead, lumps_on, oval, ray, say, sh, taper, w
from bhb.figlib import figure, tint

PANELS = 3
W, H = w(1), 2.55
X, Y = 0.87, 1.10


def root(c):
    main = [(0.0, 1.02), (0.05, 0.45), (-0.05, -0.20), (0.03, -0.96)]
    sides = [[(0.03, 0.62), (-0.32, 0.48), (-0.76, 0.20)], [(0.04, 0.40), (0.38, 0.22), (0.78, -0.12)], [(-0.02, -0.02), (-0.34, -0.26), (-0.66, -0.66)], [(-0.04, -0.28), (0.26, -0.48), (0.54, -0.86)]]
    for r in sides:
        taper(c, r, 0.055, tip=0.4, color="ink", width=0.5)
    taper(c, main, 0.11, tip=0.35, color="ink", width=0.5)
    lumps_on(c, sides[0], ((0.45, 1, 0.095), (0.78, -1, 0.075)), 0.04)
    lumps_on(c, sides[1], ((0.42, 1, 0.095), (0.75, -1, 0.080)), 0.04)
    lumps_on(c, sides[2], ((0.50, -1, 0.085),), 0.04)
    lumps_on(c, sides[3], ((0.55, 1, 0.080),), 0.04)
    lumps_on(c, main, ((0.72, 1, 0.075),), 0.05)


def ring_cells(c, r0, r1, n, turn=0.0):
    for k in range(n):
        a0, a1 = math.radians(360 * k / n + turn), math.radians(360 * (k + 1) / n + turn)
        g = 0.10 * (a1 - a0)
        p = [(r * math.cos(a), r * math.sin(a)) for r, a in ((r0, a0 + g), (r0, a1 - g), (r1, a1 - g), (r1, a0 + g))]
        c.polygon(sh.spline(p, 3, closed=True), fill="white", color="ink", width=0.45)


def cut(c):
    R = 0.74
    c.circle((0, 0), R + 0.012, fill=ROOT, color="ink", width=1.1)
    ring_cells(c, 0.665, 0.735, 44)
    ring_cells(c, 0.585, 0.655, 38, 4)
    c.circle((0, 0), 0.580, fill="white", color="ink", width=0.5)
    rs = sh.rng("p1-14-lump")
    ring_cells(c, 0.510, 0.575, 34, 2)
    big = [np.zeros(2)] + [ray((0, 0), 60 * k, 0.200) for k in range(6)] + [ray((0, 0), 30 * k + 15, 0.395) for k in range(12)]
    for a, r, s in [(60 * k + 30, 0.115, 0.022) for k in range(6)] + [(30 * k, 0.300 if k % 2 else 0.315, 0.026) for k in range(12)] + [(30 * k, 0.465, 0.032) for k in range(12)]:
        c.circle(ray((0, 0), a, r), s, fill="white", color="ink", width=0.45)
    for p in big:
        b = sh.blob(0.091, 0.091, 0.08, rs, n=30) + p
        c.polygon(b, fill=PINK, color="ink", width=0.5)
        for _ in range(11):
            a, r = rs.uniform(0, 2 * math.pi), 0.068 * math.sqrt(rs.uniform())
            c.circle(p + r * np.array([math.cos(a), math.sin(a)]), 0.0085, fill="ink", color=None, n=8)
    for a in range(20, 380, 45):
        q = ray((0, 0), a, 0.620)
        c.circle(q, 0.052, fill="white", color="ink", width=0.7)
        for m in (0, 120, 240):
            c.circle(ray(q, m + a, 0.024), 0.013, fill="ink", color=None, n=12)


def cell(c):
    rs = sh.rng("p1-14-cell")
    out = sh.blob(0.79, 0.76, 0.05, rs, n=80, power=2.6)
    c.polygon(out, fill=PINK, color="ink", width=1.8)
    c.polygon(oval(0, 0, 0.19, 0.17), fill=tint("dna", 0.62), color="ink", width=0.9)
    c.circle((0.04, 0.02), 0.05, fill=tint("dna", 0.25), color=None)
    room = sh.offset(out, -0.075)
    done = np.zeros((0, 2))
    for k in range(9000):
        p = rs.uniform(-0.75, 0.75, 2) if k else np.array([0.10, -0.58])
        if np.hypot(*p) < 0.27 or (abs(p[0]) < 0.08 and p[1] > 0) or not sh.inside(room, np.array([p]))[0]:
            continue
        a = rs.uniform(0, 180) if k else 80.0
        core = [p + s * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for s in (-0.036, 0.0, 0.036)]
        if not len(done) or min(np.hypot(*(done - u).T).min() for u in core) > 0.094:
            done = np.vstack([done, core])
            c.polygon(sh.place(sh.capsule(0.152, 0.082), p, a), fill="white", color="ink", width=0.4)
            c.polygon(sh.place(sh.capsule(0.102, 0.036), p, a), fill="protein", color=None)


@figure("p1-14-nodule", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three panels at growing scale. Panel a: a root of a bean with side roots and seven round lumps. Panel b: one lump cut open. Outside is a layer of small clear cells with small "
            "bundles in it. Inside is a zone of large pink cells full of dots, with small clear cells between them. Panel c: one large cell of the pink zone with a nucleus in the middle "
            "and many short rods around it, each rod in a pale bag.")
def nodule(a, b, d):
    for c in (a, b, d):
        c.view(-X, X, -Y, Y)
    root(a)
    a.caption = "lumps on the root"
    cut(b)
    say(b, 0.30, 0.98, "small bundle")
    lead(b, (0.32, 0.88), (0.28, 0.61))
    say(b, 0.0, -0.98, "large pink cell")
    lead(b, (0.12, -0.87), (0.10, -0.40))
    b.caption = "one lump, cut"
    cell(d)
    say(d, 0.0, 0.98, "nucleus")
    lead(d, (0.0, 0.88), (0.0, 0.15))
    say(d, 0.0, -0.98, "rod in its bag")
    lead(d, (0.10, -0.87), (0.10, -0.62))
    d.caption = "one pink cell"
