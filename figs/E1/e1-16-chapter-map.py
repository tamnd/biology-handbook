"""E1, Chapter 16, fig:e1-16-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _e1_16 import CODE, boll, fish, hawksbeard, lines, maize_ear, moth, panther, pill, rod, teosinte_ear, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.37


def drugs(c, x, y):
    pill(c, x - 0.11, y + 0.02, 0.33, 55)
    for dx, dy, a in ((0.13, 0.17, 20), (0.2, -0.02, -15), (0.1, -0.2, 30)):
        rod(c, x + dx, y + dy, 0.15, a)


def two(c, x, y):
    pill(c, x - 0.1, y + 0.03, 0.4, 60)
    pill(c, x + 0.13, y - 0.02, 0.4, 60, fill=tint("ink", 0.5))


def refuge(c, x, y):
    boll(c, x - 0.07, y - 0.06, 0.36)
    moth(c, x + 0.15, y + 0.17, 0.2, angle=-35)


def crops(c, x, y):
    maize_ear(c, x + 0.08, y - 0.25, 0.5, rows=5, ranks=10)
    teosinte_ear(c, x - 0.18, y - 0.2, 0.36, seeds=6)


def fishes(c, x, y):
    fish(c, x + 0.02, y + 0.1, 0.56)
    fish(c, x + 0.01, y - 0.13, 0.32, fill=tint("accent", 0.5))


def street(c, x, y):
    for a, b in ((-0.3, -0.03), (0.03, 0.3)):
        c.polygon([(x + a, y - 0.2), (x + b, y - 0.2), (x + b, y - 0.12), (x + a, y - 0.12)], fill=tint("ink", 0.75), color="ink", width=0.6)
    hawksbeard(c, x, y - 0.17, 0.43)


def cat(c, x, y):
    panther(c, x, y - 0.01, 0.56)


STOPS = [
    (0.75, 2.65, drugs, ["Drugs that", "stop working"]),
    (2.6, 2.65, two, ["Two drugs", "at once"]),
    (4.45, 2.65, refuge, ["A refuge", "in the field"]),
    (0.75, 0.92, crops, ["Crops and", "wild relatives"]),
    (2.05, 0.92, fishes, ["Fish that grow", "up smaller"]),
    (3.35, 0.92, street, ["Seeds in", "the city"]),
    (4.6, 0.92, cat, ["A small", "population"]),
]


@figure("e1-16-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. What we want to kill: drugs that stop working, two drugs at once, a"
            " refuge in the field. What we eat: crops and wild relatives, fish that grow up smaller. Changed places, small"
            " numbers: seeds in the city, a small population.")
def chapter_map(c):
    c.view(0, W, 0, H)
    c.path([(0.2, 2.65), (4.98, 2.65)], color="muted", width=1.1)
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl, mid = 0.16, 5.14, 0.17, 1.7
    c.path([(xr - r + r * np.sin(t), 2.65 - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), 0.92 + r - r * np.sin(t)) for t in turn], color="muted", width=1.1)
    c.path([(0.33, 0.92), (5.2, 0.92)], color="muted", width=1.1, arrow="->")
    c.text((2.6, 3.33), "what we want to kill", color="mutedtext")
    c.text((1.4, 1.47), "\\strut what we eat", color="mutedtext")
    c.text((3.97, 1.47), "\\strut changed places, small numbers", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
