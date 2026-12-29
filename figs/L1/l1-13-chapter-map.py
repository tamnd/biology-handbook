"""L1, Chapter 13, fig:l1-13-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l1_13 import BLUE, CODE, GREEN, WOOD, beetle, lines, seedling, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def kinds(c, x, y):
    for kind, q, s in (("umbrella", -0.14, 0.36), ("cone", 0.03, 0.28), ("round", 0.2, 0.32)):
        tree(c, kind, x + q, y - 0.19, s, width=0.5)


def globe(c, x, y):
    r = 0.27
    for lat0, lat1, k in ((-90, -45, 0.9), (-45, -15, 0.65), (-15, 15, 0.25), (15, 45, 0.65), (45, 90, 0.9)):
        a = np.radians(np.linspace(lat0, lat1, 12))
        c.polygon([*zip(x + r * np.cos(a), y + r * np.sin(a)), *zip(x - r * np.cos(a[::-1]), y + r * np.sin(a[::-1]))], fill=tint(GREEN, k), color="ink", width=0.5)


def squares(c, x, y):
    a, b = x - 0.22, y - 0.22
    for s, k in ((0.44, 0.85), (0.28, 0.6), (0.14, 0.3)):
        c.polygon([(a, b), (a + s, b), (a + s, b + s), (a, b + s)], fill=tint("accent", k), color="accent", width=0.8)


def slope(c, x, y):
    c.polygon([(x - 0.28, y + 0.02), (x - 0.1, y - 0.01), (x + 0.12, y - 0.16), (x + 0.28, y - 0.18), (x + 0.24, y - 0.24), (x - 0.24, y - 0.24)], fill=tint(WOOD, 0.6), color="ink", width=0.5)
    tree(c, "umbrella", x - 0.13, y - 0.01, 0.25, width=0.5)
    tree(c, "palm", x + 0.15, y - 0.17, 0.36, width=0.5)


def enemy(c, x, y):
    c.segment((x - 0.26, y - 0.17), (x + 0.26, y - 0.17), color="ink", width=0.7)
    seedling(c, x - 0.1, y - 0.17, 0.4)
    beetle(c, x + 0.12, y - 0.10, 0.2, angle=200)


def die(c, x, y):
    s = 0.2
    c.rounded_rect(x - s, y - s, x + s, y + s, 0.06, color="ink", width=0.9, fill="white")
    for a, b in ((-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0)):
        c.circle((x + 0.105 * a, y + 0.105 * b), 0.034, color="ink", fill="ink", width=0.3)


def pots(c, x, y):
    c.segment((x - 0.27, y - 0.19), (x + 0.27, y - 0.19), color="ink", width=0.7)
    for a, h, k in ((-0.24, 0.2, 0.7), (-0.05, 0.26, 0.45), (0.14, 0.38, 0.15)):
        c.polygon([(x + a, y - 0.19), (x + a + 0.11, y - 0.19), (x + a + 0.11, y - 0.19 + h), (x + a, y - 0.19 + h)], fill=tint(GREEN, k), color="ink", width=0.6)


STOPS = [
    (0.72, 2.62, kinds, ["Count", "the kinds"]),
    (2.02, 2.62, globe, ["Pole to", "tropics"]),
    (3.32, 2.62, squares, ["Room", "and time"]),
    (4.55, 2.62, slope, ["Many", "places"]),
    (0.95, 0.90, enemy, ["Enemies near", "the parent"]),
    (2.65, 0.90, die, ["The lottery"]),
    (4.35, 0.90, pots, ["What diversity", "does"]),
]


@figure("l1-13-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: three trees of three shapes, a globe with bands, three squares inside each other, a slope with two trees, a seedling with a beetle, a die, and three bars that rise.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.17, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)], color="muted", width=1.1, arrow="->")
    c.text((1.37, 3.28), "the pattern", color="mutedtext")
    c.text((3.93, 3.28), "the causes", color="mutedtext")
    c.text((4.35, 1.45), "the effect", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
