"""F12, Chapter 2, fig:f12-02-summary (summary.md). The apple, the neighbours, the verdict."""

import numpy as np

from _f12_02 import BROWN, FAINT, FLESH, GREEN, RIPE, apple_half, banana, bottle, clock, head, put, say, sun, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.40
EDGES = [(0.02, 1.80), (1.86, 3.56), (3.62, W - 0.02)]


def apple(c, x):
    apple_half(c, put(x - 0.47, 1.36, 0.68), FLESH, 0.9)
    apple_half(c, put(x + 0.47, 1.36, 0.68), BROWN, 0.9)
    c.arrow((x - 0.10, 1.36), (x + 0.10, 1.36), width=1.5)
    for k, words in enumerate(("walls broken", "enzyme", "air")):
        say(c, x, 0.74 - 0.21 * k, words)


def table(c, x):
    banana(c, put(x - 0.42, 1.55, 0.66), RIPE, 0.9)
    banana(c, put(x + 0.42, 1.55, 0.66), GREEN, 0.9)
    for p in [(-0.08, 1.62), (-0.03, 1.48), (0.04, 1.66), (0.03, 1.57), (-0.12, 1.74), (0.02, 1.80), (-0.02, 1.38), (0.10, 1.78)]:
        c.circle((x + p[0], p[1]), 0.018, fill="accent", color=None)
    bottle(c, put(x + 0.34, 0.30, 0.92), 0.9, 0.40)
    sun(c, x - 0.46, 0.86, 0.13)
    for d in (0.0, 0.14, 0.28):
        c.arrow((x - 0.20, 0.82 - d), (x + 0.10, 0.70 - d), color="accent", width=1.1)


def verdict(c, x):
    clock(c, x, 1.60, 0.31)
    y = 0.70
    c.polygon([(x - 0.46, y + 0.22)] + list(sh.spline([(x - 0.46, y + 0.22), (x - 0.36, y + 0.02), (x - 0.18, y - 0.08), (x + 0.18, y - 0.08), (x + 0.36, y + 0.02), (x + 0.46, y + 0.22)], 8)), fill=FAINT, color="ink", width=1.2)
    t = np.linspace(0, np.pi, 24)
    c.polygon(np.stack([x + 0.48 * np.cos(t), y + 0.24 + 0.17 * np.sin(t)], axis=1), fill="white", color="ink", width=1.2)
    c.circle((x, y + 0.44), 0.035, fill="ink", color=None)
    say(c, x, 0.42, "the clock,")
    say(c, x, 0.21, "not the colour")


@figure("f12-02-summary", size=(W, H), aspect="equal",
        alt="Three panels. The apple: a white half apple, an arrow, and a brown half apple, with the words walls broken, enzyme and air. The neighbours: a yellow "
            "banana with dots of gas next to a green one, and a bottle of oil in the light of the Sun. The verdict: a clock beside a bowl with a cover, with the "
            "words the clock, not the colour.")
def summary(c):
    c.view(0, W, 0, H)
    for (x0, x1), name, draw in zip(EDGES, ("The apple", "The neighbours", "The verdict"), (apple, table, verdict), strict=True):
        c.rounded_rect(x0, 0.02, x1, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, (x0 + x1) / 2, H - 0.18, name)
        draw(c, (x0 + x1) / 2)
