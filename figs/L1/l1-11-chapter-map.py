"""L1, Chapter 11, fig:l1-11-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l1_11 import CODE, SEA, arch, bush, fence, fish, hopper, kelp, lines, midge, mussel, otter, rect, rice, sea_star, spider, urchin, w, willow  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.36


def field(c, x, y):
    c.segment((x - 0.27, y - 0.19), (x + 0.27, y - 0.19), color="water", width=1.4)
    rice(c, x - 0.10, y - 0.24, 0.44, stems=5)
    midge(c, x + 0.16, y + 0.10, 0.24, width=0.6)
    hopper(c, x + 0.17, y - 0.10, 0.17, width=0.5)


def hunter(c, x, y):
    spider(c, x + 0.02, y - 0.10, 0.36, width=0.6)
    midge(c, x - 0.02, y + 0.19, 0.26, width=0.6)


def star(c, x, y):
    for u, v, a in ((-0.20, -0.16, 100), (-0.08, -0.20, 80), (0.05, -0.20, 95), (0.17, -0.17, 75), (0.23, -0.05, 110)):
        mussel(c, x + u, y + v, 0.15, a, width=0.5)
    sea_star(c, x - 0.03, y + 0.07, 0.42, width=0.6)


def stone(c, x, y):
    arch(c, x, y - 0.13, 0.27, stones=3, width=0.6)


def pond(c, x, y):
    c.polygon([(x - 0.29, y - 0.14), (x + 0.02, y - 0.14), (x + 0.02, y - 0.29), (x - 0.20, y - 0.29)], fill=SEA, color=None)
    fish(c, x - 0.12, y - 0.205, 0.20, width=0.5)
    bush(c, x + 0.10, y - 0.20, 0.42, flowers=7, width=0.6)


def forest(c, x, y):
    kelp(c, x - 0.15, y - 0.26, 0.44, key=1, pairs=5)
    urchin(c, x + 0.06, y - 0.20, 0.08, key=2, width=0.5)
    urchin(c, x + 0.21, y - 0.13, 0.07, key=3, width=0.5)
    otter(c, x + 0.03, y + 0.17, 0.38, prey=False, width=0.6)


def bank(c, x, y):
    willow(c, x, y - 0.24, 0.48, key=2, stems=5, width=0.8)
    fence(c, x - 0.24, x + 0.24, y - 0.24, 0.20, posts=4)


STOPS = [
    (0.95, 2.62, field, ["A rice field"]),
    (2.65, 2.62, hunter, ["Food for", "spiders"]),
    (4.35, 2.62, star, ["A sea star", "goes"]),
    (0.80, 0.90, stone, ["Small part,", "large effect"]),
    (2.02, 0.90, pond, ["Fish help", "flowers"]),
    (3.24, 0.90, forest, ["Otters", "and kelp"]),
    (4.55, 0.90, bank, ["Wolves and", "willows"]),
]


@figure("l1-11-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing. Read a web: 1 a rice field, 2 food for spiders. Take one out: 3 a sea star goes, 4 small part, large effect."
            " Follow the change: 5 fish help flowers, 6 otters and kelp, 7 wolves and willows.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)], color="muted", width=1.1, arrow="->")
    c.text((1.80, 3.28), "Read a web", color="mutedtext")
    c.text((4.35, 3.28), "Take one out", color="mutedtext")
    c.text((0.80, 1.45), "Take one out", color="mutedtext")
    c.text((3.24, 1.45), "Follow the change", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
