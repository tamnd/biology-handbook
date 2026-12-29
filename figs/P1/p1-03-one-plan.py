"""P1, Chapter 3, fig:p1-03-one-plan (section 7). Root, stem and leaf of bean and of rice, cut across. A scheme with no scale."""

import numpy as np

from _p1_03 import GROUND, GROUND_LINE, PHLOEM, PHLOEM_LINE, SKIN_LINE, XYLEM_LINE, around, bundle, head, oval, tissue, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
R = 0.66
ROOT, STEM, LEAF = 1.20, 2.75, 4.40
BEAN, RICE = 2.48, 0.82
NET = tint("plastid", 0.62)


def body(c, q, key, d=0.105, holes=(), fill=GROUND):
    c.polygon(q, fill=GROUND, color=None)
    tissue(c, q, d, key, fill=fill, color=NET, width=0.4, k=0.3, holes=holes, edge=0.04, reach=1.25, clip=q)


def skin(c, q):
    c.polygon(q, color=SKIN_LINE, width=2.0)


def pipe(c, x, y, r):
    c.circle((x, y), r, fill="white", color=XYLEM_LINE, width=0.8)


def sheet(c, x, y, wide, half, bumps, key):
    """A leaf cut across: a thin sheet with swellings (place, height above, depth below, width)."""
    u = np.linspace(-1, 1, 121)
    v = u * wide / 2
    end = np.clip((1 - np.abs(u)) / 0.05, 0, 1) ** 0.5
    up, dn = np.full(121, half), np.full(121, half)
    for p, a, b, s in bumps:
        g = np.exp(-((v - p) / s) ** 2)
        up, dn = up + a * g, dn + b * g
    q = np.vstack([np.stack([x + v, y - dn * end], axis=1), np.stack([x + v, y + up * end], axis=1)[::-1]])
    body(c, q, key, d=0.075, fill=tint("plastid", 0.74))
    skin(c, q)


@figure("p1-03-one-plan", size=(W, H), aspect="equal",
        alt="Six cut faces in two rows and three columns. Top row, bean. Root: a round face with one strand in the middle, whose xylem forms a cross with four arms and "
            "four spots of phloem between them. Stem: a round face with a ring of eight bundles, phloem outside and xylem inside. Leaf: a thin sheet with one large "
            "bundle in a midrib and two small ones at each side. Bottom row, rice. Root: a round face with a ring of air channels and one strand in the middle with "
            "three large vessels and three small spots of phloem. Stem: a hollow ring with ten small bundles near the outside and ten large ones further in. Leaf: a "
            "thin ribbed sheet with one large bundle in the middle and three small ones at each side.")
def one_plan(c):
    c.view(0, W, 0, H)
    for x, words in ((ROOT, "root"), (STEM, "stem"), (LEAF, "leaf")):
        head(c, x, H - 0.12, words)
    head(c, 0.02, BEAN, "bean", pos="right")
    head(c, 0.02, RICE, "rice", pos="right")
    # bean root
    q = oval(ROOT, BEAN, R)
    strand = oval(ROOT, BEAN, 0.27)
    body(c, q, "bean-root", holes=[strand])
    skin(c, q)
    c.polygon(strand, fill="white", color=GROUND_LINE, width=0.9)
    arm = sh.spline([(0.03, -0.062), (0.12, -0.045), (0.225, -0.022), (0.24, 0.0), (0.225, 0.022), (0.12, 0.045), (0.03, 0.062)], 6)
    c.polygon(sh.union([sh.place(arm, (ROOT, BEAN), 90 * k) for k in range(4)] + [oval(ROOT, BEAN, 0.07)], 0.004), fill=tint("series1", 0.72), color=XYLEM_LINE, width=0.7)
    pipe(c, ROOT, BEAN, 0.036)
    for k in range(4):
        for r, s in ((0.085, 0.028), (0.145, 0.022), (0.195, 0.015)):
            pipe(c, *around(ROOT, BEAN, r, 90 * k), s)
        c.polygon(sh.place(oval(0, 0, 0.032, 0.055), around(ROOT, BEAN, 0.165, 45 + 90 * k), 45 + 90 * k), fill=PHLOEM, color=PHLOEM_LINE, width=0.6)
    # bean stem
    q = oval(STEM, BEAN, R)
    spots = [(around(STEM, BEAN, 0.46, 45 * k), 45 * k) for k in range(8)]
    body(c, q, "bean-stem", holes=[oval(*p, 0.13) for p, _ in spots])
    skin(c, q)
    for p, a in spots:
        bundle(c, *p, 0.23, angle=a)
    # bean leaf
    y = BEAN + 0.10
    sheet(c, LEAF, y, 1.70, 0.095, [(0, 0.03, 0.27, 0.17)], "bean-leaf")
    bundle(c, LEAF, y - 0.08, 0.27, angle=-90)
    for u in (-0.62, -0.34, 0.34, 0.62):
        bundle(c, LEAF + u, y, 0.105, angle=-90, width=0.4)
    # rice root
    q = oval(ROOT, RICE, R)
    air = []
    for k in range(12):
        t = np.linspace(30 * k + 4.5, 30 * k + 25.5, 7)
        air.append(np.vstack([[around(ROOT, RICE, 0.50, a) for a in t], [around(ROOT, RICE, 0.29, a) for a in t[::-1]]]))
    strand = oval(ROOT, RICE, 0.22)
    body(c, q, "rice-root", d=0.075, holes=[oval(ROOT, RICE, 0.50)])
    skin(c, q)
    c.shapes(air, fill="white", color=GROUND_LINE, width=0.7, layer=2, spline=False)
    c.polygon(strand, fill="white", color=GROUND_LINE, width=0.9)
    c.polygon(oval(ROOT, RICE, 0.165), fill=tint("series1", 0.72), color=XYLEM_LINE, width=0.6)
    for k in range(3):
        pipe(c, *around(ROOT, RICE, 0.085, 90 + 120 * k), 0.057)
        c.polygon(sh.place(oval(0, 0, 0.026, 0.045), around(ROOT, RICE, 0.172, 30 + 120 * k), 30 + 120 * k), fill=PHLOEM, color=PHLOEM_LINE, width=0.6)
    # rice stem
    q, hole = oval(STEM, RICE, R), oval(STEM, RICE, 0.29)
    small = [(around(STEM, RICE, 0.575, 36 * k), 36 * k) for k in range(10)]
    large = [(around(STEM, RICE, 0.42, 36 * k + 18), 36 * k + 18) for k in range(10)]
    c.polygon(q, fill=GROUND, color=None)
    tissue(c, q, 0.075, "rice-stem", color=NET, width=0.4, k=0.3, holes=[hole] + [oval(*p, 0.10) for p, _ in large] + [oval(*p, 0.07) for p, _ in small], edge=0.04, reach=1.25, clip=q)
    c.polygon(hole, fill="white", color=GROUND_LINE, width=0.9)
    skin(c, q)
    for p, a in large:
        bundle(c, *p, 0.185, angle=a)
    for p, a in small:
        bundle(c, *p, 0.105, angle=a, width=0.4)
    # rice leaf
    y = RICE + 0.05
    side = (0.32, 0.53, 0.74)
    sheet(c, LEAF, y, 1.74, 0.055, [(0, 0.04, 0.17, 0.13)] + [(m * u, 0.035, 0.035, 0.055) for u in side for m in (1, -1)], "rice-leaf")
    bundle(c, LEAF, y - 0.05, 0.20, angle=-90)
    for u in side:
        for m in (1, -1):
            bundle(c, LEAF + m * u, y, 0.11, angle=-90, width=0.4)
