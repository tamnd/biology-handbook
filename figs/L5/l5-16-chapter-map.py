"""L5, Chapter 16, fig:l5-16-chapter-map (index.md). The eight stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l5_16 import DARK, GREEN, SKIN, SOFT, WOOD, boot, lines, oval, penguin, person, put, tint, tuft, w, woodlouse
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
R = 0.36


def near(c, x, y):
    person(c, x - 0.17, y - 0.2, 0.42, pose="walk", plain=DARK)
    put(c, "pigeon-alert", x + 0.16, y - 0.2, 0.24).shadow("accent")
    c.segment((x - 0.29, y - 0.205), (x + 0.29, y - 0.205), color="ink", width=0.7)


def still(c, x, y):
    penguin(c, x + 0.03, y - 0.22, 0.52)
    c.path([(x - 0.27, y + 0.16), (x - 0.12, y + 0.16), (x - 0.09, y + 0.26), (x - 0.05, y + 0.08), (x - 0.02, y + 0.16), (x + 0.1, y + 0.16), (x + 0.13, y + 0.26),
            (x + 0.17, y + 0.08), (x + 0.2, y + 0.16), (x + 0.27, y + 0.16)], color="accent", width=1.1)


def ground(c, x, y):
    c.polygon([(x - 0.12, y - 0.24), (x + 0.12, y - 0.24), (x + 0.045, y + 0.12), (x - 0.045, y + 0.12)], fill=tint(WOOD, 0.55), color="ink", width=0.7)
    for k, (dx, dy, h) in enumerate(((-0.24, -0.1, 0.16), (0.24, -0.1, 0.16), (-0.16, 0.04, 0.12), (0.16, 0.04, 0.12))):
        tuft(c, x + dx, y + dy, h, n=5, key=f"m{k}")


def hand(c, x, y):
    palm = sh.union([oval(x - 0.02, y - 0.13, 0.17, 0.055), oval(x - 0.17, y - 0.17, 0.10, 0.045)] + [
        sh.tube([(x + 0.05, y - 0.115 - 0.018 * k), (x + 0.24, y - 0.085 - 0.03 * k)], [0.05, 0.035]) for k in range(3)], 0.006, 1.6, step=0.015)
    c.polygon(palm, fill=SKIN, color="ink", width=0.7)
    woodlouse(c, x + 0.0, y - 0.03, 0.26, 0, fill=tint("accent", 0.35))


def boots(c, x, y):
    boot(c, x - 0.19, y - 0.17, 0.38, seeds=True)


def ask(c, x, y):
    person(c, x - 0.15, y - 0.26, 0.42, pose="stand", plain=DARK)
    person(c, x + 0.15, y - 0.26, 0.42, pose="stand", flip=True, plain=SOFT)
    c.rounded_rect(x - 0.12, y + 0.17, x + 0.12, y + 0.30, 0.04, color="accent", width=0.9, fill="white")


def scales(c, x, y):
    put(c, "pigeon-alert", x - 0.12, y - 0.16, 0.26).shadow(DARK)
    for a, b, s in ((0.1, 0.06, 0.09), (0.19, -0.03, 0.09), (0.05, -0.1, 0.09), (0.2, 0.14, 0.09), (0.0, 0.17, 0.09), (0.19, -0.15, 0.09)):
        put(c, "dove", x + a, y + b, s).shadow("accent", legs=False)


def wrong(c, x, y):
    put(c, "pigeon-peck", x, y - 0.1, 0.44).shadow(SOFT)
    c.segment((x - 0.2, y - 0.2), (x + 0.2, y + 0.2), color="accent", width=1.6)


STOPS = [
    (0.65, 2.55, near, ["How near is", "too near?"]),
    (1.95, 2.55, still, ["It sits", "still"]),
    (3.25, 2.55, ground, ["The ground", "beside the path"]),
    (4.5, 2.55, hand, ["In the", "hand"]),
    (0.75, 0.85, boots, ["What your", "boots carry"]),
    (2.0, 0.85, ask, ["Ask", "first"]),
    (3.25, 0.85, scales, ["Across", "scales"]),
    (4.5, 0.85, wrong, ["Wrong", "ideas"]),
]


@figure("l5-16-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops in two rows, each with a small drawing. Under the heading the animal and the ground: 1, how near"
            " is too near; 2, it sits still; 3, the ground beside the path; 4, in the hand. Under the heading you and the others:"
            " 5, what your boots carry; 6, ask first; 7, across scales; 8, wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "the animal and the ground", color="mutedtext")
    c.text((2.65, 1.42), "you and the others", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
