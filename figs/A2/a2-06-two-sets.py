"""A2, Chapter 6, fig:a2-06-two-sets (06-the-nerves-that-need-no-order.md). The two outgoing sets of the autonomic nervous system. Skin, brain stem and cord are the shared outlines of the volume, the ways and the organs at the sides are a scheme."""

import numpy as np

from _a2_06 import MAIN, closed, head, line, oval, put, say, w
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.58
CX, S, LOW = W / 2, 2.98 / 900, 838
ROWS = (2.78, 2.02, 1.22, 0.46)
XL, XR = 0.92, W - 0.92           # the middle of the organs at the two sides


def eye(c, x, y, wide):
    c.polygon(sh.spline(np.array([(x - 0.26, y), (x, y + 0.15), (x + 0.26, y), (x, y - 0.15)]), 10, closed=True), fill="white", color="ink", width=1.0)
    c.circle((x, y), 0.125, fill=TONE["return"], color="ink", width=0.8)
    c.circle((x, y), 0.095 if wide else 0.035, fill="ink", color="ink")


def heart(c, x, y):
    q = put(x, y, 1.0)
    c.polygon(sh.spline(q((0.02, -0.22), (-0.16, -0.04), (-0.17, 0.10), (-0.08, 0.17), (0.0, 0.11), (0.08, 0.17), (0.17, 0.10), (0.16, -0.04)), 6, closed=True), fill=TONE["blood"], color="ink", width=1.0)


def gut(c, x, y):
    c.polygon(oval(x, y, 0.24, 0.19), fill=TONE["gut"], color="ink", width=1.0)
    line(c, (x - 0.16, y + 0.09), (x + 0.12, y + 0.11), (x + 0.14, y + 0.03), (x - 0.12, y + 0.02), (x - 0.13, y - 0.06), (x + 0.13, y - 0.05), (x + 0.10, y - 0.12), (x - 0.06, y - 0.12), width=1.0)


def gland(c, x, y):
    c.polygon(closed((x + 0.04, y - 0.22), (x - 0.12, y - 0.14), (x - 0.16, y), (x - 0.08, y + 0.08), (x + 0.06, y + 0.07), (x + 0.13, y - 0.04), (x + 0.07, y - 0.09), (x + 0.12, y - 0.17)), fill=TONE["filter"], color="ink", width=0.8)
    c.polygon(closed((x - 0.13, y + 0.05), (x - 0.02, y + 0.20), (x + 0.11, y + 0.06), (x - 0.01, y + 0.10)), fill=TONE["gland"], color="ink", width=1.0)


def bladder(c, x, y):
    c.polygon(closed((x, y - 0.19), (x - 0.10, y - 0.10), (x - 0.18, y + 0.04), (x - 0.10, y + 0.15), (x + 0.10, y + 0.15), (x + 0.18, y + 0.04), (x + 0.10, y - 0.10)), fill=TONE["filter"], color="ink", width=1.0)


def first(c, p):
    c.circle(tuple(p), 0.035, fill="ink", color="ink")


def second(c, p):
    c.circle(tuple(p), 0.042, fill="white", color="ink", width=1.2)


@figure("a2-06-two-sets", size=(W, H), aspect="equal",
        alt="In the middle an outline of the trunk and head with the brain stem and the spinal cord. On the left side the sympathetic set: lines leave the cord at the height of chest "
            "and upper lower back, meet a chain of small knots beside the cord, and go on to pupil, heart, gut and adrenal gland. On the right side the parasympathetic set: lines "
            "leave the brain stem and the lowest part of the cord and go to knots close to pupil, heart, gut and bladder. A key shows a filled dot for the first cell and an open dot "
            "for the second.")
def two_sets(c):
    c.view(0, W, 0, H)
    b = Body(c, view="front", at=(CX, 0.30), s=S, about=(0, LOW))
    top = [(150, LOW), (158, 900), (140, 1000), (128, 1090), (134, 1180), (152, 1270), (168, 1340)]
    neck = [p for p in outlines("surface/skin", "front")[0][0] if p[1] > 1400 and abs(p[0]) < 200]
    right = [tuple(p) for p in neck if p[0] >= 0]
    left = [tuple(p) for p in neck if p[0] < 0]
    if right[0][1] > right[-1][1]:
        right = right[::-1]
    if left[0][1] < left[-1][1]:
        left = left[::-1]
    ring = [*top, *right, *left, *[(-u, v) for u, v in top[::-1]]]
    c.path(sh.spline(np.array([b.p(*p) for p in ring]), 3), color="muted", width=1.0, fill=TONE["skin"])
    b.draw("nerves/brain", fill="white", color="muted", width=0.7, layer=MAIN)
    b.draw("nerves/spinal-cord", fill=TONE["nerve"], width=0.8, layer=MAIN)
    c.polygon([b.p(u, v) for u, v in ((-9, 1540), (9, 1540), (11, 1620), (-11, 1620))], fill=TONE["nerve"], color="ink", width=0.8)
    head(c, XL, H - 0.13, "sympathetic")
    head(c, XR, H - 0.13, "parasympathetic")
    # sympathetic: the chain of knots and the ways through it
    chain = [b.p(-42, v) for v in (1462, 1410, 1358, 1306, 1254, 1202, 1150, 1098)]
    c.path(chain, color="ink", width=1.0)
    p = lambda u, v: b.p(u, v)            # noqa: E731
    ways = ((1390, 0, [p(-120, 1500), (XL + 0.62, ROWS[0] + 0.02), (XL + 0.30, ROWS[0])]),
            (1350, 2, [p(-120, 1350), (XL + 0.50, ROWS[1] + 0.04), (XL + 0.21, ROWS[1])]),
            (1250, 4, [p(-110, 1210), (XL + 0.56, ROWS[2] + 0.06), (XL + 0.28, ROWS[2])]))
    for v, knot, way in ways:
        c.path([p(-2, v), chain[knot]], color="ink", width=1.4)
        line(c, chain[knot], *way, color="accent", width=1.6)
        first(c, p(-1, v))
    c.path([p(-2, 1170), chain[6]], color="ink", width=1.4)
    line(c, chain[6], p(-120, 1040), (XL + 0.50, ROWS[3] + 0.16), (XL + 0.13, ROWS[3] + 0.12), color="ink", width=1.4)
    first(c, p(-1, 1170))
    for q in chain:
        second(c, q)
    c.circle(chain[6], 0.026, fill="ink", color="ink")
    # parasympathetic: long first fibres, knots close to the organ
    ends = ((1604, [p(60, 1612), p(120, 1600), (XR - 0.56, ROWS[0] + 0.02)], (XR - 0.27, ROWS[0])),
            (1566, [p(36, 1500), p(70, 1380), (XR - 0.62, ROWS[1] + 0.05), (XR - 0.36, ROWS[1])], (XR - 0.16, ROWS[1])),
            (1552, [p(26, 1480), p(50, 1330), p(120, 1140), (XR - 0.62, ROWS[2] + 0.04), (XR - 0.40, ROWS[2])], (XR - 0.22, ROWS[2])),
            (1128, [p(40, 1060), p(120, 930), (XR - 0.60, ROWS[3] + 0.02), (XR - 0.34, ROWS[3])], (XR - 0.16, ROWS[3])))
    for v, way, end in ends:
        line(c, p(1, v), *way, color="ink", width=1.4)
        line(c, way[-1], end, color="accent", width=1.8)
        second(c, way[-1])
        first(c, p(1, v))
    for x, wide in ((XL, True), (XR, False)):
        eye(c, x, ROWS[0], wide)
        heart(c, x, ROWS[1])
        gut(c, x, ROWS[2])
    gland(c, XL, ROWS[3])
    bladder(c, XR, ROWS[3])
    for y, a, z in zip(ROWS, ("pupil: wide", "heart: faster", "gut: less", "adrenal gland"), ("pupil: narrow", "heart: slower", "gut: more", "bladder"), strict=True):
        say(c, XL, y - 0.31, a)
        say(c, XR, y - 0.31, z)
    first(c, (CX - 0.92, 0.11))
    say(c, CX - 0.86, 0.10, "first cell", pos="right")
    second(c, (CX + 0.16, 0.11))
    say(c, CX + 0.22, 0.10, "second cell", pos="right")
