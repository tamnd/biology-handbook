"""A1, Chapter 14, fig:a1-14-spine (02-a-row-of-bones-that-bends.md). The bends of a fish and of a running cat, and one joint of a mammal."""

import numpy as np

from _a1_14 import CLEAR, CODE, SKIN, curve, lead, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4


def beads(c, pts, n, wide):
    """A backbone as a row of short bars along a curve."""
    p = sh.resample(curve(pts), n=n + 1)
    c.path(curve(pts), color="accent", width=1.0)
    nr = sh.normals(p)
    for a, d in zip(p[1:-1], nr[1:-1], strict=True):
        c.segment(a - d * wide / 2, a + d * wide / 2, color="accent", width=1.6)


def fish(c):
    line = curve([(0.62, 2.98), (0.63, 2.7), (0.7, 2.35), (0.74, 1.98), (0.67, 1.6), (0.52, 1.28), (0.44, 1.04)])
    k = np.linspace(0, 1, len(line))
    wide = np.interp(k, [0, 0.08, 0.2, 0.42, 0.7, 0.9, 1], [0.12, 0.27, 0.36, 0.38, 0.2, 0.08, 0.05])
    for d in (-1, 1):
        root = line[int(0.27 * len(line))] + np.array([0.15 * d, 0])
        c.polygon(curve([root + (0, 0.05), root + (0.2 * d, -0.1), root + (0.17 * d, -0.22), root + (0, -0.08)], n=6), fill=tint("membrane", 0.86), color="ink", width=0.7)
    c.polygon(sh.tube(curve([(0.45, 1.1), (0.38, 0.92), (0.36, 0.72)]), np.linspace(0.05, 0.02, 25)), fill=tint("membrane", 0.86), color="ink", width=0.7)
    c.polygon(sh.tube(line, wide), fill=SKIN, color="ink", width=0.9)
    for d in (-1, 1):
        c.circle((0.62 + 0.1 * d, 2.89), 0.022, fill="ink", color=None, n=14)
    beads(c, [(0.635, 2.72), (0.7, 2.35), (0.74, 1.98), (0.67, 1.6), (0.52, 1.28), (0.45, 1.08)], 17, 0.09)
    c.arrow((0.26, 0.95), (0.03, 0.95), color="muted", width=1.6)
    c.arrow((0.56, 0.95), (0.8, 0.95), color="muted", width=1.6)
    say(c, 0.6, 0.45, ["fish, from above:", "side to side"])


def cat(c, spine, head, legs, tail, ears):
    limb = lambda g: sh.tube(curve(g), np.interp(np.linspace(0, 1, 12 * (len(g) - 1) + 1), [0, 0.4, 1], [0.15, 0.085, 0.05]))  # noqa: E731
    for g in legs[2:]:
        c.polygon(limb(g), fill=tint("membrane", 0.45), color="ink", width=0.8)
    parts = [sh.tube(curve(spine), np.interp(np.linspace(0, 1, 12 * (len(spine) - 1) + 1), [0, 0.15, 0.4, 0.75, 1], [0.2, 0.25, 0.2, 0.26, 0.17]))]
    parts += [limb(g) for g in legs[:2]]
    parts += [oval(*head, 0.125, 0.105), oval(head[0] + 0.1, head[1] - 0.035, 0.055, 0.045), sh.tube(curve(tail), 0.045)]
    parts += [np.array(e, float) + np.array(head) for e in ears]
    c.polygon(sh.union(parts, grain=0.009), fill=SKIN, color="ink", width=0.9)
    c.circle((head[0] + 0.05, head[1] + 0.02), 0.014, fill="ink", color=None, n=12)


EARS = [[(-0.08, 0.06), (-0.09, 0.19), (0.0, 0.09)], [(0.0, 0.08), (0.035, 0.18), (0.075, 0.06)]]


def cats(c):
    x, y = 1.72, 2.55
    s = np.array([x, y])
    spine = [s + p for p in ((0.12, 0.12), (0.35, 0.17), (0.68, 0.13), (1.0, 0.16), (1.24, 0.3))]
    cat(c, spine, s + (1.37, 0.37), [[s + p for p in q] for q in (
        ((0.18, 0.05), (0.14, -0.12), (0.0, -0.24), (-0.12, -0.38)), ((1.0, 0.1), (1.14, -0.1), (1.3, -0.2), (1.46, -0.32)),
        ((0.14, 0.06), (0.05, -0.1), (-0.12, -0.17), (-0.26, -0.3)), ((1.06, 0.1), (1.22, -0.06), (1.42, -0.1), (1.58, -0.18)))],
        [s + p for p in ((0.1, 0.16), (-0.08, 0.27), (-0.26, 0.24), (-0.36, 0.3))], EARS)
    beads(c, [s + p for p in ((0.12, 0.17), (0.35, 0.215), (0.68, 0.175), (1.0, 0.205), (1.2, 0.31))], 17, 0.07)
    x, y = 1.86, 1.38
    s = np.array([x, y])
    spine = [s + p for p in ((0.12, 0.0), (0.22, 0.2), (0.48, 0.32), (0.78, 0.24), (1.0, 0.3))]
    cat(c, spine, s + (1.13, 0.33), [[s + p for p in q] for q in (
        ((0.14, 0.02), (0.3, -0.12), (0.26, -0.28), (0.5, -0.42)), ((0.93, 0.16), (0.94, -0.06), (0.78, -0.2), (0.66, -0.36)),
        ((0.16, 0.04), (0.38, -0.06), (0.42, -0.2), (0.68, -0.28)), ((0.86, 0.16), (0.8, -0.02), (0.6, -0.1), (0.42, -0.24)))],
        [s + p for p in ((0.1, 0.02), (-0.06, -0.02), (-0.2, 0.08), (-0.34, 0.08))], EARS)
    beads(c, [s + p for p in ((0.1, 0.04), (0.2, 0.24), (0.48, 0.37), (0.78, 0.29), (0.98, 0.34))], 17, 0.07)
    c.path([(2.14, 1.94), (2.14, 2.32)], color="muted", width=1.6, arrow="<->")
    say(c, 2.5, 0.45, ["cat, from the side:", "up and down"])


def joint(c):
    x, y = 4.42, 1.75
    q = lambda pts: np.asarray(pts, float) + np.array([x, y])  # noqa: E731
    c.polygon(q([(-0.78, 0.24), (0.8, 0.24), (0.8, 0.44), (-0.78, 0.44)]), fill=CLEAR, color="muted", width=0.7, dash="densely dashed")
    for k, m in ((0, -0.42), (1, 0.42)):
        # the arch with its spine and the two ends of the joint above the disc
        c.polygon(q(curve([(m - 0.27, 0.2), (m - 0.24, 0.42), (m - 0.4, 0.5), (m - 0.44, 0.62), (m - 0.3, 0.66), (m - 0.18, 0.62), (m - 0.1, 1.1), (m + 0.12, 1.12), (m + 0.14, 0.62),
                           (m + 0.3, 0.56), (m + 0.42, 0.46), (m + 0.3, 0.4), (m + 0.12, 0.42), (m + 0.08, 0.2)], closed=True, n=6)), fill=SKIN, color="ink", width=0.9)
    for m in (-0.42, 0.42):
        c.polygon(q(put_box(m, 0.02, 0.32, 0.24)), fill=SKIN, color="ink", width=0.9)
    c.polygon(q(put_box(0.0, 0.02, 0.095, 0.235)), fill=tint("accent", 0.7), color="ink", width=0.9)
    c.polygon(q(put_box(0.0, 0.02, 0.05, 0.13)), fill="accent", color=None)
    return x, y


def put_box(x, y, a, b):
    return sh.blob(a, b, rough=0, n=48, power=5) + np.array([x, y])


@figure("a1-14-spine", size=(W, H), aspect="equal",
        alt="Left, a fish from above with its backbone in a curve like a flat S and arrows at the tail to the left and the right. Middle, a running cat twice: the back stretched with the"
            " legs apart, and the back arched with the legs under the belly; an arrow at the loins points up and down. Right, two vertebrae of a mammal from the side with a disc between"
            " them; the disc has a ring and a soft core, and small joints between the arches touch above it.")
def spine(c):
    c.view(0, W, 0, H)
    fish(c)
    cats(c)
    x, y = joint(c)
    say(c, 4.42, 3.18, "joint of the arches")
    lead(c, (4.42, 3.08), (4.42, 2.28))
    say(c, 3.62, 0.98, "disc", pos="right")
    lead(c, (3.95, 1.05), (4.36, 1.56))
    say(c, 4.42, 0.98, "core")
    lead(c, (4.42, 1.08), (4.42, 1.68))
    say(c, 5.24, 0.98, "body", pos="left")
    lead(c, (5.0, 1.08), (4.92, 1.6))
    say(c, 4.42, 0.45, ["tunnel for the", "spinal cord"])
    lead(c, (3.86, 0.42), (3.56, 0.42), (3.56, 2.09), (3.7, 2.09))
