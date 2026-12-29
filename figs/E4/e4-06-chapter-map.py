"""E4, Chapter 6, fig:e4-06-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _e4_06 import CLEAR, CODE, SAND, curve, dickinsonia, frond, globe, kimberella, oval, rake, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def dropped(c, x, y):
    for k in range(5):
        v = y - 0.19 + 0.085 * k
        half = np.sqrt(0.33 ** 2 - (v - y) ** 2)
        u = np.linspace(-half, half, 30)
        sag = 0.07 * np.exp(-(u / 0.13) ** 2) * (1 if k in (1, 2) else 0.35 if k == 0 else -0.6 if k == 3 else -0.2)
        c.path(np.stack([x + u, v - sag], axis=1), color="ink", width=0.8)
    c.polygon([(x - 0.13, y + 0.0), (x - 0.06, y + 0.1), (x + 0.08, y + 0.09), (x + 0.13, y - 0.02), (x + 0.04, y - 0.1), (x - 0.09, y - 0.08)], fill=tint("muted", 0.35), color="ink", width=0.8)


def pond(c, x, y):
    u = np.linspace(-1, 1, 30)
    bowl = np.stack([x + 0.24 * u, y + 0.05 - 0.18 * (1 - u ** 2) ** 0.7], axis=1)
    c.polygon(bowl, fill=CLEAR, color="ink", width=0.8)
    low = bowl[3:-3]
    c.polygon(np.concatenate([low, (low + [0, 0.05])[::-1]]), fill=tint("series3", 0.25), color="ink", width=0.4)
    for a in (-1, 1):
        c.segment((x + 0.24 * a, y + 0.05), (x + 0.325 * a, y + 0.05), color="ink", width=0.8)


def scratches(c, x, y):
    kimberella(c, x - 0.12, y, 0.4, turn=-90, width=0.6, neck=False)
    rake(c, x - 0.02, y, 0.3, turn=-90, n=5, spread=70, gap=0.45, width=0.6)


def three(c, x, y):
    c.path([(x - 0.2, y + 0.02), (x - 0.2, y - 0.1), (x + 0.02, y - 0.1), (x + 0.02, y + 0.02)], color="ink", width=1.0)
    c.path([(x - 0.09, y - 0.1), (x - 0.09, y - 0.2), (x + 0.2, y - 0.2), (x + 0.2, y + 0.02)], color="ink", width=1.0)
    c.path([(x + 0.05, y - 0.2), (x + 0.05, y - 0.28)], color="ink", width=1.0)
    for dx in (-0.2, 0.02, 0.2):
        say(c, x + dx, y + 0.12, "?")


STOPS = [
    (0.75, 2.62, dropped, ["Stones", "of the ice"]),
    (1.95, 2.62, lambda c, x, y: globe(c, x, y, 0.27, ice=0, width=0.8), ["A white", "planet"]),
    (3.2, 2.62, pond, ["Green", "ponds"]),
    (4.4, 2.62, lambda c, x, y: dickinsonia(c, x, y, 0.56, turn=-15, n=16, width=0.6, fine=0.25), ["The oval", "print"]),
    (1.05, 0.9, scratches, ["Scratches", "in a mat"]),
    (2.65, 0.9, lambda c, x, y: frond(c, x, y - 0.3, 0.62, n=10, wide=0.42, width=0.5, fine=0.2, ribs=4), ["Fronds in", "the dark"]),
    (4.25, 0.9, three, ["Which were", "animals?"]),
]


@figure("e4-06-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a stone that bent the layers below it, a white globe, a pond with a green mat, an oval print, a small animal with a"
            " fan of scratches, a frond, and a small tree with a question mark on each tip.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    say(c, 1.35, 3.28, "how we know the ice", color="mutedtext")
    say(c, 3.8, 3.28, "life in it and after it", color="mutedtext")
    say(c, 2.65, 1.5, "large bodies", color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])
