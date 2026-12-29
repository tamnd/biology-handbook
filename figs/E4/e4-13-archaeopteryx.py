"""E4, Chapter 13, fig:e4-13-archaeopteryx (05-feathers-before-the-first-birds.md). Archaeopteryx from the side with its skeleton, wings half open. Restored in
outline after published descriptions of the Berlin specimen; the pose is ours."""

import numpy as np

from _e4_13 import CLEAR, CODE, SKIN, bar, box, curve, lead, limb, merge, oval, say, sh, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6
DARK = "ink"


def quill(c, a, b, wide, fill="white"):
    a, b = np.array(a, float), np.array(b, float)
    k = np.linspace(0, 1, 14)
    d = b - a
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    p = a + d * k[:, None] + n * (0.05 * np.hypot(*d) * np.sin(np.pi * k))[:, None]
    c.polygon(sh.tube(p, np.interp(k, [0, 0.2, 0.75, 0.95, 1], [0.03, 0.8 * wide, wide, 0.6 * wide, 0.02])), fill=fill, color="ink", width=0.5)
    c.path(p, color="ink", width=0.5)


def stick(c, pts, wide):
    for p, q in zip(pts, pts[1:], strict=False):
        p, q = np.array(p, float), np.array(q, float)
        k = np.linspace(0, 1, 9)
        c.polygon(sh.tube(p + (q - p) * k[:, None], wide * (1 + 0.6 * np.abs(2 * k - 1) ** 3)), fill=DARK, color="white", width=0.3)


def mark(c, x, y, old):
    if old:
        box(c, x - 0.045, x + 0.045, y - 0.045, y + 0.045, "accent", "ink", 0.6)
    else:
        c.circle((x, y), 0.052, fill="ink", color="ink", width=0.6, n=24)


@figure("e4-13-archaeopteryx", size=(W, H), aspect="equal",
        alt="A small feathered animal from the side with its skeleton drawn dark. Square marks: teeth, three free fingers with claws, long tail of bones. Round marks: feathers with a vane, wishbone, long arms.")
def old_wing(c):
    c.view(0, W, 0, H)
    hip, shoulder = np.array([2.35, 1.42]), np.array([3.12, 1.62])
    tail = curve([hip, (1.95, 1.4), (1.5, 1.32), (1.05, 1.27), (0.62, 1.27)], 8)
    # tail feathers
    for t in np.linspace(0.12, 1.0, 13):
        k = int(t * (len(tail) - 1))
        for d in (1, -1):
            quill(c, tail[k], tail[k] + np.array([-0.4 - 0.12 * t, 0.15 * d * (1.1 - 0.75 * t)]), 0.085, CLEAR)
    # the wing of the far side
    # hind leg of the far side
    c.polygon(limb([(2.5, 1.4), (2.78, 1.08), (2.52, 0.78), (2.66, 0.5)], [0.3, 0.17, 0.08, 0.05]), fill=SKIN, color="ink", width=0.7)
    # wing: arm goes up and back, hand forward
    elbow, wrist = np.array([2.72, 1.98]), np.array([3.2, 2.5])
    hand = np.array([3.34, 2.78])
    for t in np.linspace(0, 1, 9):
        root = elbow + (wrist - elbow) * t
        quill(c, root, root + np.array([-1.12 - 0.22 * t, 0.12 + 0.42 * t]), 0.13, CLEAR)
    for t in np.linspace(0, 1, 9):
        root = wrist + (hand - wrist) * t
        quill(c, root, root + np.array([-1.5 + 0.55 * t, 0.42 + 0.22 * t]) * (1 - 0.12 * t), 0.115, CLEAR)
    # body
    body = limb([(1.9, 1.38), (2.2, 1.4), (2.55, 1.42), (2.95, 1.5), (3.2, 1.62), (3.4, 1.86), (3.5, 2.1), (3.62, 2.25)], [0.1, 0.34, 0.52, 0.6, 0.5, 0.27, 0.2, 0.2])
    head = curve([(3.5, 2.2), (3.56, 2.36), (3.72, 2.42), (3.88, 2.36), (4.08, 2.24), (4.1, 2.19), (3.9, 2.15), (3.68, 2.12), (3.55, 2.1)], closed=True)
    leg = limb([(2.4, 1.42), (2.62, 1.05), (2.3, 0.78), (2.38, 0.5)], [0.36, 0.2, 0.09, 0.05])
    c.polygon(merge([body, head, leg], 0.012), fill=SKIN, color="ink", width=0.9)
    upper = limb([(3.12, 1.68), (2.72, 1.98), (3.2, 2.5), (3.34, 2.76)], [0.26, 0.17, 0.1, 0.07], n=8)
    c.polygon(upper, fill=SKIN, color="ink", width=0.8)
    # skeleton
    for k in range(3, len(tail), 1):
        a, b = tail[k - 1], tail[k]
        c.polygon(sh.tube(np.stack([a + 0.12 * (b - a), b - 0.12 * (b - a)]), np.full(2, 0.05 - 0.00085 * k)), fill=DARK, color=None)
    back = curve([hip, (2.7, 1.58), (3.05, 1.72), (3.24, 1.82), (3.38, 1.98), (3.46, 2.14), (3.56, 2.24)], 5)
    for a, b in zip(back, back[1:], strict=False):
        c.polygon(sh.tube(np.stack([a + 0.1 * (b - a), b - 0.1 * (b - a)]), np.full(2, 0.05)), fill=DARK, color=None)
    for k in range(5):
        x = 2.66 + 0.085 * k
        c.spline([(x, 1.57 + 0.035 * k), (x - 0.03, 1.42), (x + 0.02, 1.3 + 0.012 * k)], color="ink", width=0.8)
    c.polygon(curve([(2.18, 1.44), (2.36, 1.52), (2.56, 1.5), (2.4, 1.4), (2.36, 1.38), (2.2, 1.18), (2.3, 1.38)], closed=True), fill=DARK, color=None)
    c.spline([(3.08, 1.66), (3.2, 1.45), (3.32, 1.7)], color="ink", width=2.4)
    skull = [(3.54, 2.2), (3.6, 2.33), (3.72, 2.37), (3.86, 2.32), (4.06, 2.22), (3.84, 2.22), (3.62, 2.18)]
    c.polygon(curve(skull, closed=True), fill="white", color="ink", width=1.0)
    c.circle((3.71, 2.28), 0.045, fill=SKIN, color="ink", width=0.8, n=20)
    c.path([(3.6, 2.15), (3.85, 2.165), (4.05, 2.185)], color="ink", width=1.6)
    for x in np.linspace(3.84, 4.02, 6):
        c.polygon([(x - 0.013, 2.222), (x + 0.013, 2.222), (x, 2.19)], fill="ink", color=None)
    stick(c, [(2.4, 1.42), (2.62, 1.05), (2.3, 0.78), (2.38, 0.5)], 0.045)
    for d in (0.16, 0.2, 0.17):
        pass
    for a, b in ((0.2, 0.43), (0.24, 0.47), (0.17, 0.4)):
        c.spline([(2.38, 0.5), (2.38 + a * 0.6, b + 0.02), (2.38 + a, b)], color="ink", width=1.3)
    c.path([(2.38, 0.5), (2.28, 0.44)], color="ink", width=1.3)
    stick(c, [shoulder, elbow], 0.055)
    stick(c, [elbow + (0.02, -0.02), wrist + (0.02, -0.02)], 0.03)
    stick(c, [elbow + (-0.03, 0.03), wrist + (-0.03, 0.02)], 0.035)
    for d, e, f in (((3.42, 2.6), (3.55, 2.62), (3.58, 2.56)), ((3.36, 2.8), (3.5, 2.94), (3.56, 2.92)), ((3.3, 2.78), (3.36, 2.95), (3.42, 2.97))):
        stick(c, [wrist + (0.02, 0.0), d, e], 0.026)
        c.path([e, f], color="ink", width=1.4)
    # labels
    rows = [("teeth", 4.32, 2.62, True, [(4.27, 2.55), (3.98, 2.24)]), (["three free fingers", "with claws"], 3.98, 3.2, True, [(3.93, 3.12), (3.58, 2.92)]),
            (["long tail", "of bones"], 0.2, 2.02, True, [(0.75, 1.76), (0.98, 1.31)]),
            (["feathers", "with a vane"], 0.2, 2.98, False, [(1.07, 2.95), (1.68, 2.9)]), ("wishbone", 4.05, 1.32, False, [(3.98, 1.34), (3.26, 1.52)]),
            (["long arms"], 4.05, 1.78, False, [(3.98, 1.8), (2.98, 2.2)])]
    for words, x, y, old, line in rows:
        mark(c, x, y, old)
        say(c, x + 0.1, y, words, pos="right")
        lead(c, *line)
    c.segment((1.6, 0.4), (3.4, 0.4), color="muted", width=0.8)
    bar(c, 0.3, 0.55, 0.74, "10 cm")
