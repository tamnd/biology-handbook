"""A2, Chapter 15, fig:a2-15-first-week (section 4). The way of the egg cell and the embryo in the first ten days, seen from the front: one ovary,
one uterine tube and the half of the uterus beside them. The cells are drawn about a hundred times too large."""

import numpy as np

from _a2_15 import FAINT, ROSE, SHADE, ball, blastocyst, closed, curve, egg, head, lead, num, ovary, say, sperm, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4           # the numbers 1 to 4 along the way are the four steps
W, H = w(1), 3.45
WAY = [(0.78, 2.555), (1.10, 2.66), (1.50, 2.79), (2.10, 2.92), (2.80, 2.92), (3.40, 2.72), (3.86, 2.36), (4.05, 1.98)]


def tube(c):
    """The tube over the wall of the uterus: its own wall first, then the way inside, which is open at both ends."""
    p = curve(WAY, 120)
    n = sh.normals(p)
    t = np.linspace(0, 1, len(p))
    half = 0.115 + 0.10 * np.clip((t - 0.45) / 0.30, 0, 1) - 0.035 * np.clip((t - 0.82) / 0.18, 0, 1)
    up, low = p + n * half[:, None], p - n * half[:, None]
    top, foot = p + n * (half + 0.075)[:, None], p - n * (half + 0.075)[:, None]
    i, j, k = (int(np.argmax(q[:, 0] > x)) for q, x in ((top, 1.05), (foot, 1.20), (p, 1.05)))
    c.polygon(np.concatenate([top[k:], foot[k:][::-1]]), fill=ROSE, color=None)
    c.path(top[i:], color="ink", width=1.0)
    c.path(foot[j:], color="ink", width=1.0)
    end, v = p[-1], n[-1]
    along = p[-1] - p[-2]
    along = along / np.hypot(*along)
    for e in np.linspace(-1, 1, 6):
        a = end + v * e * 0.215
        c.spline([a - along * 0.03, a + along * 0.12 + v * e * 0.05, a + along * 0.25 + v * e * 0.13], color="ink", width=4.4, cap="round")
        c.spline([a - along * 0.05, a + along * 0.12 + v * e * 0.05, a + along * 0.245 + v * e * 0.13], color=ROSE, width=2.6, cap="round")
    c.polygon(np.concatenate([up, low[::-1]]), fill="white", color=None)
    c.path(up, color="ink", width=0.8)
    c.path(low, color="ink", width=0.8)


@figure("a2-15-first-week", size=(W, H), aspect="equal",
        alt="A simple front view of one ovary, one uterine tube and one half of the uterus. The four steps are numbered along the way. 1, day 0: an egg cell leaves the ovary, and a round cell lies "
            "in the wide part of the tube with a sperm at its edge. 2, days 1 to 3: a ball of four cells and further on a ball of 16 cells in the narrow tube. 3, days 4 and 5: a hollow ball with a small "
            "heap of cells inside, in the room of the uterus. 4, days 6 to 10: the hollow ball sits in the thick lining.")
def week(c):
    c.view(0, W, 0, H)
    x0 = 0.06
    wall = curve([(x0, 3.12), (0.62, 3.08), (1.06, 2.84), (1.17, 2.56), (1.10, 2.10), (0.86, 1.35), (0.62, 0.72), (0.56, 0.22)], 60)
    c.polygon(np.concatenate([wall, [(x0, 0.22)]]), fill=ROSE, color=None)
    c.path(wall, color="ink", width=1.1)
    lining = curve([(x0, 2.80), (0.52, 2.78), (0.86, 2.66), (0.90, 2.46), (0.80, 2.05), (0.60, 1.45), (0.36, 0.95), (0.22, 0.60)], 60)
    room = curve([(x0, 2.52), (0.46, 2.54), (0.82, 2.585), (0.62, 2.22), (0.44, 1.72), (0.24, 1.10), (0.13, 0.62)], 60)
    c.polygon(np.concatenate([lining, [(x0, 0.60)]]), fill=SHADE, color=None)
    c.path(lining, color="muted", width=0.7)
    c.polygon(np.concatenate([room, [(x0, 0.62)]]), fill="white", color=None)
    c.path(room, color="ink", width=0.9)
    c.polygon([(x0, 0.22), (0.13, 0.22), (0.13, 0.63), (x0, 0.63)], fill="white", color=None)
    c.path([(0.13, 0.63), (0.13, 0.22)], color="ink", width=0.9)
    tube(c)
    c.path([(x0, 0.22), (x0, 3.12)], color="muted", width=0.8, dash="dashed")

    ovary(c, 3.36, 1.42, 0.50, 0.33, ripe=True)
    c.arrow((3.72, 1.50), (4.00, 1.60), color="accent", width=1.2)
    egg(c, 4.16, 1.55, 0.085, nucleus=False)
    egg(c, 3.42, 2.70, 0.125)
    sperm(c, 3.575, 2.615, 0.26, 150)
    ball(c, 2.52, 2.945, 0.105, 4)
    ball(c, 1.62, 2.815, 0.098, 16)
    blastocyst(c, 0.33, 2.24, 0.15, turn=-60)
    blastocyst(c, 0.545, 1.58, 0.165, turn=0)

    num(c, 4.42, 1.55, 1)
    num(c, 3.05, 2.86, 1)
    num(c, 2.52, 2.60, 2)
    num(c, 1.62, 2.46, 2)
    num(c, 0.26, 1.88, 3)
    num(c, 0.69, 1.27, 4)

    say(c, 2.62, 3.30, "uterine tube")
    lead(c, (2.75, 3.21), (2.85, 3.10))
    say(c, 3.36, 0.96, "ovary")
    say(c, 0.62, 3.30, "wall of the uterus")
    lead(c, (0.55, 3.21), (0.52, 2.95))
    say(c, 1.62, 1.98, "lining")
    lead(c, (1.30, 1.98), (0.72, 1.94))
    x, y = 1.42, 0.80
    c.rounded_rect(x - 0.14, 0.03, W - 0.03, y + 0.02, 0.06, fill=FAINT, color=None)
    for k, (days, words) in enumerate((("day 0", "leaves, is fertilised"), ("days 1 to 3", "divides"), ("days 4 and 5", "hollow ball"), ("days 6 to 10", "settles"))):
        u, v = x + 0.02 + (k // 2) * 2.12, y - 0.19 - 0.36 * (k % 2)
        num(c, u, v, k + 1)
        head(c, u + 0.14, v + 0.075, days, pos="right")
        say(c, u + 0.14, v - 0.085, words, pos="right")
