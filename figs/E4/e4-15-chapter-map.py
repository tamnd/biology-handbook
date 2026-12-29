"""E4, Chapter 15, fig:e4-15-chapter-map (index.md). The six stops of the chapter in two rows, each with a small drawing and its time."""

import numpy as np

from _e4_15 import beast, climate, line, mammoth, palm, say, w, whale
from bhb.figlib import figure, tint

W, H = w(1), 3.55
R = 0.42


def warm_arctic(c, x, y):
    line(c, (x - 0.35, y - 0.20), (x + 0.35, y - 0.20), color="muted", width=0.8)
    half = np.radians(np.linspace(0, 180, 24))
    c.polygon([(x + 0.17 + 0.10 * np.cos(t), y - 0.20 + 0.10 * np.sin(t)) for t in half], fill=tint("rna", 0.45), color="ink", width=0.6)
    palm(c, x - 0.10, y - 0.20, 0.46, width=0.6)


def bush(c, x, y):
    g = dict(color="ink", width=1.0)
    line(c, (x - 0.30, y - 0.14), (x - 0.12, y - 0.14), (x - 0.12, y + 0.12), (x + 0.12, y + 0.12), **g)
    line(c, (x - 0.12, y - 0.14), (x + 0.02, y - 0.14), (x + 0.02, y - 0.22), (x + 0.14, y - 0.22), **g)
    line(c, (x - 0.02, y + 0.12), (x - 0.02, y + 0.22), (x + 0.10, y + 0.22), **g)
    c.path([(x + 0.02, y - 0.14), (x + 0.02, y - 0.04), (x + 0.33, y - 0.04)], color="accent", width=1.6)


def saw(c, x, y):
    rows = [r for r in climate("last-million-years") if r["age_ka"] <= 440]
    c.path([(x + 0.32 - 0.64 * r["age_ka"] / 440, y + 0.17 - 0.36 * (r["d18o_smooth"] - 3.4) / 2.0) for r in rows], color="accent", width=1.0)


STOPS = [
    (0.85, 2.85, lambda c, x, y: beast(c, x - 0.10, y - 0.10, 0.36, width=0.7, dash="solid"), ["The empty world"], "66"),
    (2.60, 2.85, warm_arctic, ["A warm Arctic"], "53"),
    (4.25, 2.85, lambda c, x, y: whale(c, "Pakicetus", x - 0.36, y - 0.13, 0.72, width=0.35, ghost=False, fine=False), ["Whales that walked"], "48"),
    (0.85, 1.05, bush, ["A bush of horses"], "from 55"),
    (2.60, 1.05, saw, ["Ice comes and goes"], "the last 2.6"),
    (4.25, 1.05, lambda c, x, y: mammoth(c, x - 0.29, y - 0.22, 0.41, fine=False, width=0.6), ["The lost giants"], "the last 50,000 years"),
]


@figure("e4-15-chapter-map", size=(W, H), aspect="equal",
        alt="A path with six stops in two rows, each with a small drawing in a circle: 1 the empty world, 66, a small mammal; 2 a warm Arctic, 53, a palm and a low sun; 3 whales that walked, 48,"
            " a long animal with four legs; 4 a bush of horses, from 55, a branched line; 5 ice comes and goes, the last 2.6, a saw-tooth curve; 6 the lost giants, the last 50,000 years, a"
            " mammoth.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.85, 1.05, 1.80
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    for k, (x, y, draw, title, when) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, f"{k + 1}~~{title[0]}")
        say(c, x, y - R - 0.13 - 0.165, when, color="mutedtext")
    say(c, W / 2, 0.13, "times in million years ago, if no other unit stands there", color="mutedtext")
