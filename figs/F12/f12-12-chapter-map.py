"""F12, Chapter 12, fig:f12-12-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _f12_11 import face
from _f12_12 import FAINT, GREY, RED, climbing, closed, drop, head, heart, put, say, w
from bhb.figlib import figure

W, H = w(1), 2.60
BH = 1.02
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def muscle(c, x, y):
    climbing(c, x + 0.02, y - 0.13, 0.40, 0.8)


def pump(c, x, y):
    """A heart with a pipe on each side; the arrows show the way of the blood."""
    for a, b in ((-0.66, -0.16), (0.16, 0.66)):
        c.polygon([(x + a, y - 0.09), (x + b, y - 0.09), (x + b, y + 0.09), (x + a, y + 0.09)], fill=RED, color="ink", width=0.9)
        c.arrow((x + a + 0.07 + 0.08 * (a > 0), y), (x + b - 0.05 - 0.06 * (a < 0), y), color="ink", width=1.3)
    heart(c, x, y + 0.0, 0.50)


def puff(c, x, y):
    q = put(x + 0.22, y - 0.02, 0.56)
    face(c, q, "open", 0.8)
    c.polygon(q(closed((-0.39, 0.24), (-0.28, 0.45), (-0.04, 0.545), (0.22, 0.50), (0.41, 0.32), (0.465, 0.08), (0.40, -0.16), (0.28, -0.24), (0.20, -0.06), (0.10, 0.12), (-0.06, 0.24), (-0.26, 0.25), n=6)),
              fill="ink", color="ink", width=0.7)
    t = np.linspace(0, 1, 16)
    for d, n in ((0.05, 0.36), (-0.03, 0.46), (-0.11, 0.36)):
        c.path(np.stack([x - 0.10 - n * t, y - 0.13 + d + 0.018 * np.sin(2 * np.pi * t)], axis=1), color="accent", width=1.5)


def sweat(c, x, y):
    c.spline([(x - 0.66, y - 0.20), (x - 0.30, y - 0.14), (x, y - 0.13), (x + 0.30, y - 0.14), (x + 0.66, y - 0.20)], color="ink", width=1.3)
    drop(c, x, y + 0.03, 0.34, fill=RED)
    for u in (-0.36, 0.36):
        drop(c, x + u, y - 0.03, 0.20, fill=RED)
    for u in (-0.18, 0.18):
        c.arrow((x + u, y + 0.04), (x + u * 1.25, y + 0.29), color="ink", width=1.1)


def rest(c, x, y):
    """A heart and a slow, even beat."""
    heart(c, x - 0.45, y, 0.36)
    p = [(-0.20, 0.0)]
    for u in (0.0, 0.42):
        p += [(u - 0.06, 0.0), (u - 0.01, 0.20), (u + 0.05, -0.13), (u + 0.09, 0.0)]
    p += [(0.68, 0.0)]
    c.path([(x + a, y + b) for a, b in p], color="ink", width=1.5)


def matter(c, x, y):
    """A small double-decker bus."""
    b = [(x - 0.40, y - 0.20), (x + 0.56, y - 0.20), (x + 0.56, y + 0.31), (x - 0.38, y + 0.31), (x - 0.42, y + 0.04)]
    c.polygon(b, fill=RED, color="ink", width=1.0)
    c.polygon([(x - 0.62, y - 0.20), (x - 0.41, y - 0.20), (x - 0.41, y - 0.02), (x - 0.60, y - 0.04)], fill=GREY, color="ink", width=0.9)
    for i in range(5):
        u = x - 0.33 + 0.175 * i
        c.polygon([(u, y + 0.11), (u + 0.13, y + 0.11), (u + 0.13, y + 0.24), (u, y + 0.24)], fill="white", color="ink", width=0.7)
        if i < 4:
            c.polygon([(u, y - 0.11), (u + 0.13, y - 0.11), (u + 0.13, y + 0.02), (u, y + 0.02)], fill="white", color="ink", width=0.7)
    c.polygon([(x + 0.38, y - 0.17), (x + 0.56, y - 0.17), (x + 0.56, y + 0.05), (x + 0.38, y + 0.05)], fill=FAINT, color="ink", width=0.8)
    for u in (-0.42, 0.24):
        c.circle((x + u, y - 0.21), 0.085, fill="white", color="ink", width=2.0)


@figure("f12-12-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Going up: 1 what the muscle asks, 2 the pump and the pipes. At the top: 3 why you puff, 4 sweat. Later: 5 the pulse at rest, 6 does it matter. Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Going up", [("1  the muscle asks", muscle), ("2  pump and pipes", pump)]),
              ("At the top", [("3  why you puff", puff), ("4  sweat", sweat)]),
              ("Later", [("5  the pulse at rest", rest), ("6  does it matter?", matter)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.565 - 1.13 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.37, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
