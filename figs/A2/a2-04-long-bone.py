"""A2, Chapter 4, fig:a2-04-long-bone (section 2). A thigh bone cut lengthwise, a block of its wall and one osteon. The outline of the bone is that of the shared body of the volume."""

import math

import numpy as np

from _a2_04 import BLOOD, BONE, BONE_DARK, MARROW, lead, osteocyte, oval, say, w
from _a2_body import outlines
from bhb.figlib import figure, tint

W, H = w(1), 3.5
S = 3.1 / 466


def at(p):
    return (np.asarray(p, float) - [32.0, 446.0]) * S + [0.02, 0.24]


def edge(ring, v):
    a, b = ring, np.roll(ring, -1, axis=0)
    hit = (a[:, 1] > v) != (b[:, 1] > v)
    a, b = a[hit], b[hit]
    return np.sort(a[:, 0] + (v - a[:, 1]) / (b[:, 1] - a[:, 1]) * (b[:, 0] - a[:, 0]))


def inside(ring, u, v):
    return int((edge(ring, v) < u).sum()) % 2 == 1


def cut_bone(c, ring):
    c.shapes([at(ring)], fill=BONE_DARK, color="ink", width=0.9)
    # the hollow of the shaft
    vs = np.linspace(545, 800, 40)
    e = np.array([(edge(ring, v)[0], edge(ring, v)[-1]) for v in vs])
    mid, half = e.mean(1), (e[:, 1] - e[:, 0]) / 2 - 7.0
    half = np.minimum(half, 9.5) * np.sqrt(np.clip(1 - (np.abs(vs - 672) / 128) ** 6, 0, 1))
    hollow = np.vstack([np.stack([mid - half, vs], axis=1), np.stack([mid + half, vs], axis=1)[::-1]])
    c.polygon(at(hollow), fill=MARROW, color="ink", width=0.6)
    # the rooms of the spongy ends
    rs = np.random.RandomState(3)
    for k, v in enumerate(np.arange(450, 912, 5.6)):
        for u in np.arange(30 + 3.2 * (k % 2), 152, 6.4):
            q = np.array([u, v]) + rs.uniform(-0.9, 0.9, 2)
            deep = all(inside(ring, *(q + 4.6 * np.array([math.cos(a), math.sin(a)]))) for a in np.arange(0, 6.2, 0.785))
            side = edge(ring, q[1])
            near = min(q[0] - side[0], side[-1] - q[0]) if len(side) else 0
            f = np.clip((q[1] - 520) / 60, 0, 1) if q[1] < 672 else np.clip((840 - q[1]) / 60, 0, 1)
            if not deep or near < 4 + 5 * f or 536 < q[1] < 812:
                continue
            c.polygon(at(q + oval(0, 0, rs.uniform(1.9, 2.6), rs.uniform(1.5, 2.2), 10, rs.uniform(0, 180))), fill=tint("rna", 0.90), color=None)


@figure("a2-04-long-bone", size=(W, H), aspect="equal",
        alt="Three pictures from left to right, each a larger view of a part of the one before. Panel a: a thigh bone cut open along its length, with spongy bone "
            "in both ends, a hollow with marrow in the shaft and a wall of compact bone. Panel b: a block of the wall with round osteons side by side, each with a "
            "dark canal in its middle. Panel c: one osteon, 0.2 millimetres wide, with a central canal that holds a vessel, rings around it, and small dark cells "
            "with fine threads between the rings.")
def long_bone_cut(c):
    c.view(0, 5.29, 0, 3.48)
    ring = outlines("skeleton/femur", "front", "left")[0][0]
    cut_bone(c, ring)
    for v, u, words in ((890, 128, "spongy bone"), (598, 84, "marrow"), (556, 97, "compact bone")):
        y = at((0, v))[1]
        lead(c, at((u, v)), (0.86, y))
        say(c, 0.88, y, words, pos="right")
    # the block of the wall
    o = np.array([2.86, 1.62])
    ex, ey, h = np.array([0.72, 0.24]), np.array([-0.62, 0.26]), 0.86
    top = lambda a, b: o + np.asarray(a)[..., None] * ex + np.asarray(b)[..., None] * ey      # noqa: E731
    down = np.array([0, -h])
    box = [o, o + ex, o + ex + ey, o + ey]
    m = at((108, 725))
    c.polygon(np.array([m + q for q in ((-0.035, -0.05), (0.035, -0.05), (0.035, 0.05), (-0.035, 0.05))]), color="accent", width=1.3)
    c.path([m + [0.04, 0.05], box[3]], color="accent", width=0.7)
    c.path([m + [0.04, -0.05], box[3] + down], color="accent", width=0.7)
    c.polygon([o, o + ex, o + ex + down, o + down], fill=BONE_DARK, color="ink", width=0.8)
    c.polygon([o, o + ey, o + ey + down, o + down], fill=BONE, color="ink", width=0.8)
    c.polygon(box, fill=tint("membrane", 0.88), color="ink", width=0.8)
    for e in (ex, ey):                                                  # the faces show canals cut lengthwise
        for k in (0.2, 0.5, 0.8):
            for d in (-0.145, 0.145):
                p = o + (k + d) * e
                c.segment(p, p + down, color=tint("ink", 0.45), width=0.4)
            a, b = o + (k - 0.026) * e, o + (k + 0.026) * e
            c.polygon([a, b, b + down, a + down], fill="ink", color=None)
    p, q = o + 0.2 * ex + [0, -0.55], o + 0.5 * ex + [0, -0.48]
    c.path([p, q], color="ink", width=1.4)
    t = np.linspace(0, 2 * math.pi, 41)
    for i in (0.2, 0.5, 0.8):
        for j in (0.2, 0.5, 0.8):
            for r in (0.145, 0.105, 0.065):
                c.polygon(top(i + r * np.cos(t), j + r * np.sin(t)), fill=BONE if (i, j) != (0.8, 0.5) else tint("accent", 0.80), color="ink", width=0.4)
            c.polygon(top(i + 0.03 * np.cos(t), j + 0.03 * np.sin(t)), fill="ink", color=None)
    c.polygon(top(0.8 + 0.145 * np.cos(t), 0.5 + 0.145 * np.sin(t)), color="accent", width=1.3)
    # one osteon
    m, r = np.array([4.42, 1.74]), 0.80
    a = top(0.8 + 0.145 * np.cos(t), 0.5 + 0.145 * np.sin(t))
    c.path([a[np.argmax(a[:, 1])], m + r * np.array([math.cos(1.95), math.sin(1.95)])], color="accent", width=0.7)
    c.path([a[np.argmin(a[:, 1])], m + r * np.array([math.cos(3.75), math.sin(3.75)])], color="accent", width=0.7)
    radii = np.linspace(r, 0.18, 7)
    for k, q in enumerate(radii):
        c.circle(m, q, fill=BONE if k % 2 else tint("membrane", 0.88), color="ink", width=0.5)
    c.circle(m, r, color="accent", width=1.3)
    c.circle(m, 0.16, fill="white", color="ink", width=0.8)
    c.circle(m, 0.095, fill=BLOOD, color="ink", width=0.6)
    for k, n in ((4, 5), (2, 9), (0, 13)):
        q = (radii[k] + radii[k + 1]) / 2 if k else radii[1]
        for i in range(n):
            u = 0.35 + 0.4 * k + 2 * math.pi * i / n
            osteocyte(c, *(m + q * np.array([math.cos(u), math.sin(u)])), 0.052, u + math.pi / 2, arms=5)
    lead(c, m + [0.04, 0.05], (4.62, 2.72))
    say(c, 4.62, 2.80, "vessel")
    c.segment((m[0] - r, 0.76), (m[0] + r, 0.76), width=1.6)
    say(c, m[0], 0.62, r"0.2 mm")
    say(c, 2.86, 2.36, "osteons")
    lead(c, (2.86, 2.27), top(0.5, 0.8) + [0, 0.02])
    for x, words in ((0.42, "(a)"), (2.86, "(b)"), (4.42, "(c)")):
        say(c, x, 0.08, words)
