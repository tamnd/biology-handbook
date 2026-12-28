"""A1, Chapter 9, fig:a1-09-bend (section 3). The roundworm bends and the earthworm squeezes: a cut through each and a piece of each."""

import numpy as np

from _a1_09 import say, w
from _layers import MIDDLE, OUTER, hollow, inner, middle, outer, oval
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 2
W, H = w(1), 3.45


def sector(x, y, r1, r0, a0, a1, n=20):
    t = np.radians(np.linspace(a0, a1, n))
    ring = np.stack([np.cos(t), np.sin(t)], axis=1)
    return np.vstack([ring * r1, (ring * r0)[::-1]]) + (x, y)


def lead(c, x, y, words, at):
    c.path([(x - 0.02, y), at], color="ink", width=0.6)
    say(c, x, y, words, pos="right")


@figure("a1-09-bend", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="Two panels. Above, the roundworm: a round cut with a thick outer line, a thin outer layer, four bands of dotted muscle with gaps, a white cavity and a gut "
            "of the inner layer without muscle. Beside it a piece of the worm bends like the letter S with the same thickness all along. Below, the earthworm: a round cut with a ring coat and a "
            "lengthwise coat of muscle, a white cavity inside the middle layer, and a gut with a coat of muscle. Beside it a straight piece with thick and thin parts.")
def bend(a, b):
    for c in (a, b):
        c.view(-2.62, 2.62, -0.72, 0.72)
    x, r = -1.88, 0.66
    # the roundworm
    outer(a, oval(x, 0, r), width=3.4)
    hollow(a, oval(x, 0, r - 0.10))
    for k, (u, v) in enumerate(((8, 82), (98, 172), (188, 262), (278, 352))):
        middle(a, sector(x, 0, r - 0.10, r - 0.25, u, v), step=0.07, size=0.02, seed=f"band{k}")
    inner(a, oval(x, 0, 0.19), oval(x, 0, 0.09), cells=0.085)
    lead(a, -1.02, 0.56, "firm coat", (x + r * 0.80, r * 0.63))
    lead(a, -1.02, 0.19, "muscle", (x + 0.47, 0.12))
    lead(a, -1.02, -0.19, "cavity", (x + 0.32, -0.05))
    lead(a, -1.02, -0.56, "gut", (x + 0.12, -0.10))
    t = np.linspace(0, 1, 121)
    p = np.stack([0.22 + 2.26 * t, 0.34 * np.sin(2 * np.pi * t * 1.15 + 0.35)], axis=1)
    wide = 0.32
    nr, turn = sh.normals(p), np.sin(2 * np.pi * t * 1.15 + 0.35)
    for sg in (1, -1):
        a.path(p + sg * nr * wide / 2, color="ink", width=2.8)
    for sg in (1, -1):
        mus = p + sg * nr * (wide / 2 - 0.055)
        thick = np.clip(0.055 + sg * 0.045 * turn, 0.012, 0.10)
        a.polygon(sh.tube(mus[3:-3], thick[3:-3]), fill=MIDDLE, color="series2", width=0.5)
    a.caption = "roundworm: the body bends"
    # the earthworm
    outer(b, oval(x, 0, r), width=0.8)
    middle(b, oval(x, 0, r - 0.05), holes=[oval(x, 0, r - 0.13)], step=0.055, size=0.02)
    middle(b, oval(x, 0, r - 0.14), holes=[oval(x, 0, r - 0.27)], step=0.07, size=0.02, seed="long")
    hollow(b, oval(x, 0, r - 0.27))
    middle(b, oval(x, 0, 0.255), holes=[oval(x, 0, 0.19)], step=0.055, size=0.018, seed="gut")
    inner(b, oval(x, 0, 0.19), oval(x, 0, 0.09), cells=0.085)
    lead(b, -1.02, 0.56, "ring muscle", (x + 0.42, 0.40))
    lead(b, -1.02, 0.19, "lengthwise muscle", (x + 0.45, 0.08))
    lead(b, -1.02, -0.19, "cavity", (x + 0.32, -0.05))
    lead(b, -1.02, -0.56, "gut", (x + 0.12, -0.10))
    u = np.linspace(0, 1, 121)
    p = np.stack([0.32 + 2.16 * u, 0 * u], axis=1)
    half = 0.215 + 0.085 * np.cos(2 * np.pi * u * 1.5)
    b.polygon(np.vstack([p + np.stack([0 * u, half], axis=1), (p - np.stack([0 * u, half], axis=1))[::-1]]), fill=OUTER, color="ink", width=1.0)
    s = 0.09
    while s < 2.12:
        h = float(np.interp(s / 2.16, u, half))
        b.segment((0.32 + s, -h), (0.32 + s, h), color="ink", width=0.5)
        s += 0.020 / h * 1.35
    b.caption = "earthworm: the body gets thick and thin"
