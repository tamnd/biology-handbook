"""E1, Chapter 8, fig:e1-08-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _e1_08 import CODE, at, egg, feather, fly_mark, gull, lines, low_curve, shell, small_tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def word(c, x, y):
    gull(c, x + 0.01, y - 0.2, 0.132)


def rivals(c, x, y):
    t = np.linspace(np.radians(-215), np.radians(35), 30)
    drop = np.vstack([np.stack([0.15 * np.cos(t), 0.15 * np.sin(t) - 0.06], axis=1), [(0, 0.24)]])
    c.polygon(at(drop, x, y), fill="accent", color="accent", width=0.6)


def old_part(c, x, y):
    feather(c, x, y - 0.28, 0.56, left=0.13, right=0.2)


def change(c, x, y):
    egg(c, x - 0.13, y - 0.08, 0.27, angle=10)
    shell(c, x + 0.09, y + 0.05, 0.27)


def compare(c, x, y):
    small_tree(c, x, y - 0.2, 0.44, marks=(1, 3))


def costs(c, x, y):
    low_curve(c, x - 0.2, y - 0.17, 0.42)


def stripes(c, x, y):
    """A piece of a striped flank inside the circle, with a fly in front."""
    u = np.linspace(0, 1, 12)
    for k in range(-2, 3):
        x0 = 0.13 * k - 0.02
        half = np.sqrt(0.32 ** 2 - x0 ** 2) * 0.93
        yy = -half + 2 * half * u
        mid = x0 + 0.04 * np.sin(np.pi * u)
        wide = 0.031 * np.sin(np.pi * u) ** 0.4
        c.polygon(at(np.vstack([np.stack([mid - wide, yy], axis=1), np.stack([mid + wide, yy], axis=1)[::-1]]), x, y),
                  fill="ink", color=None)
    c.circle((x + 0.02, y + 0.0), 0.155, color=None, fill="white")
    fly_mark(c, x + 0.01, y - 0.01, 0.22)


STOPS = [
    (0.85, 2.65, word, ["The word"]),
    (2.55, 2.65, rivals, ["The rivals"]),
    (4.25, 2.65, old_part, ["An old part,", "a new effect"]),
    (0.75, 0.92, change, ["Change", "the trait"]),
    (2.0, 0.92, compare, ["Compare", "species"]),
    (3.25, 0.92, costs, ["Costs and", "predictions"]),
    (4.55, 0.92, stripes, ["One claim,", "all steps"]),
]


@figure("e1-08-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. What the claim says: the word, the rivals, an old part with a new"
            " effect. Three tools: change the trait, compare species, costs and predictions. The whole test: one claim"
            " through all steps.")
def chapter_map(c):
    c.view(0, W, 0, H)
    c.path([(0.2, 2.65), (4.98, 2.65)], color="muted", width=1.1)
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(xr - r + r * np.sin(t), 2.65 - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), 1.72 + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), 1.72 - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), 0.92 + r - r * np.sin(t)) for t in turn], color="muted", width=1.1)
    c.path([(0.33, 0.92), (5.18, 0.92)], color="muted", width=1.1, arrow="->")
    c.text((2.55, 3.32), "what the claim says", color="mutedtext")
    c.text((2.0, 1.47), "three tools", color="mutedtext")
    c.text((4.55, 1.47), "the whole test", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
