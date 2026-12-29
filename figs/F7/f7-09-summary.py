"""F7, Chapter 9, fig:f7-09-summary. The four moves of the chapter."""

import numpy as np
from _f7_09 import CODE, DARK, GLOW, NEW, OLD, card, gel, head, inch  # noqa: F401
from bhb.figlib import figure

W, H = 1.29, 1.95


def copy(c, x):
    ys = [0.0]
    for k in range(3):
        d, nxt = 0.34 / 2 ** k, []
        for v in ys:
            for s in (1, -1):
                nxt.append(v + s * d)
                c.segment((x - 0.5 + 0.33 * k, v), (x - 0.17 + 0.33 * k, v + s * d), color=NEW, width=1.4)
        for v in ys:
            c.point((x - 0.5 + 0.33 * k, v), color=NEW if k else OLD, r=2.4)
        ys = nxt
    for v in ys:
        c.point((x + 0.49, v), color=NEW, r=2.4)


def back(c, x):
    c.segment((x - 0.5, -0.6), (x + 0.52, -0.6), width=0.9)
    c.segment((x - 0.5, -0.6), (x - 0.5, 0.6), width=0.9)
    u = np.linspace(-0.47, 0.52, 60)
    for m in (-0.1, 0.22):
        c.polyline([(x + a, -0.57 + 1.08 / (1 + np.exp(-(a - m) * 17))) for a in u], color=NEW, width=1.5)
    t = -0.3
    c.segment((x - 0.5, t), (x + 0.52, t), width=0.9, dash="dashed")
    d = np.log(1.08 / (t + 0.57) - 1) / 17
    c.arrow((x + 0.06, -0.45), (x + 0.22 - d, -0.45), width=0.9)
    c.arrow((x + 0.06, -0.45), (x - 0.1 - d, -0.45), width=0.9)
    for m in (-0.1, 0.22):
        c.point((x + m - d, t), r=2.0)


def doubt(c, x):
    gel(c, x - 0.5, -0.62, 1.0, 1.22, (0.5, 0.95, 0.95), at=0.4)


def dark(c, x):
    rng = np.random.default_rng(2)
    for i in range(7):
        for j in range(8):
            c.circle((x - 0.465 + 0.155 * i, -0.55 + 0.155 * j), 0.064, fill=DARK if rng.random() < 0.35 else GLOW, color="muted", width=0.5)


@figure(
    "f7-09-summary",
    size=(5.29, 2.2),
    alt=(
        "Four panels. Copy: a tree of lines that doubles from one to eight. Count back: two rising curves with a dashed "
        "threshold, and a double arrow between them. Doubt: a gel with a band in the lane of water. Count the dark: a field "
        "of bright and dark dots."
    ))
def summary(c):
    inch(c)
    for k, (title, draw) in enumerate((("Copy", copy), ("Count back", back), ("Doubt", doubt), ("Count the dark", dark))):
        x = k * (W + 0.03)
        card(c, x - W / 2, -0.85, x + W / 2, -0.85 + H)
        head(c, x, -0.85 + H - 0.16, title)
        draw(c, x)
