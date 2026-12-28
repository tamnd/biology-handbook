"""A1, Chapter 8, fig:a1-08-wave (section 3). One stride of a made-up worm with twelve rings. The border k between two rings moves ahead by the
stride S during five units of time, one unit later than the border before it; a ring is long and thin while its front border is ahead of its rear border."""

import numpy as np

from _a1_08 import say, w
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 3.55
N, L, S, SWING, CYCLE = 12, 0.44, 1.55, 5.0, 14.0
MOMENTS = (3.0, 7.0, 11.0, 15.5)
START = 2.15


def border(k, t):
    """Where the border k is at the time t: k = 0 is the lip."""
    s = sum(np.clip((t - k - m * CYCLE) / SWING, 0, 1) for m in (-1, 0, 1))
    return START - k * L + S * (s - 1)


def animal(c, t):
    for k in range(N):
        b, a = border(k, t), border(k + 1, t)
        d = b - a
        h = 0.155 * (L / d) ** 0.5
        thick = d < 1.25 * L
        if k == 0:
            pts = [(a, -h), (b - 0.16, -h * 0.9), (b - 0.03, -h * 0.5), (b, 0), (b - 0.03, h * 0.5), (b - 0.16, h * 0.9), (a, h)]
        elif k == N - 1:
            pts = [(b, -h), (a + 0.12, -h * 0.9), (a, -h * 0.4), (a, h * 0.4), (a + 0.12, h * 0.9), (b, h)]
        else:
            pts = [(a, -h), (b, -h), (b, h), (a, h)]
        if thick:
            for u in (0.38, 0.62):
                c.path([(a + u * d, -h), (a + u * d - 0.03, -h - 0.045)], color="ink", width=0.9)
        c.polygon(pts, fill=tint("ink", 0.45) if thick else tint("muted", 0.88), color="ink", width=0.8)
        if k == 5:
            c.circle(((a + b) / 2, 0), 0.045, fill="accent", color="white", width=0.8)
    return (border(5, t) + border(6, t)) / 2


@figure("a1-08-wave", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="Four side views of the same worm of twelve rings, one below the other, with the head at the right. Thick rings are dark and thin rings are light. Panel "
            "a: the front rings are thin and long, and all others are thick. Panel b: the front two are thick again, and the thin part lies behind them. Panel c: "
            "the thin part has moved on towards the tail. Panel d: the thin part has reached the tail, and at the front a new one starts. A dot marks the sixth ring. Two "
            "dashed lines mark its place in panel a and in panel d, and an arrow between them gives the stride.")
def wave(*panels):
    x0, x1 = ((border(5, t) + border(6, t)) / 2 for t in (MOMENTS[0], MOMENTS[-1]))
    for c, t, words in zip(panels, MOMENTS, ("front rings stretch", "front rings hold, the next ones stretch", "the wave runs to the tail", "one stride gained, and a new wave"), strict=True):
        c.view(-4.7, 4.7, -0.25, 0.46)
        animal(c, t)
        for x in (x0, x1):
            c.segment((x, -0.25), (x, -0.20), color="ink", width=0.8)
            c.segment((x, 0.20), (x, 0.36), color="ink", width=0.8, dash="dashed")
        c.caption = words
    c = panels[-1]
    c.arrow((x0, 0.33), (x1, 0.33), color="accent", width=1.6)
    say(c, x0 - 0.12, 0.36, "stride", pos="left")
    say(panels[0], border(N, MOMENTS[0]) - 0.12, 0.0, "tail", pos="left")
    say(panels[0], border(0, MOMENTS[0]) + 0.12, 0.0, "head", pos="right")
