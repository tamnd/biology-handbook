"""E4, Chapter 12, fig:e4-12-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _e4_12 import ASH, DARK, LIMESTONE, MELT, ROCK, SEA, branching_coral, brachiopod, claraia, microbe_mound, put, say, sea_lily, skull, thermometer, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.9
R = 0.4


def slab(c, x, y, a, b, fill, r=R - 0.02):
    """The part of a circle between the heights a and b, measured from its centre."""
    t0, t1 = np.arcsin(a / r), np.arcsin(b / r)
    t = np.linspace(t0, t1, 14)
    right = np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)
    left = np.stack([x - r * np.cos(t[::-1]), y + r * np.sin(t[::-1])], axis=1)
    c.polygon(np.vstack([right, left]), fill=fill, color=None, width=0)


def world(c, x, y):
    slab(c, x, y, -0.37, -0.2, tint("muted", 0.7))
    sea_lily(c, x - 0.12, y - 0.2, 0.58, sway=0.06)
    brachiopod(c, x + 0.16, y - 0.12, 0.23)


def clay(c, x, y):
    for a, b, f in ((-0.379, -0.17, LIMESTONE), (-0.17, -0.08, ASH), (-0.08, 0.02, DARK), (0.02, 0.17, LIMESTONE), (0.17, 0.25, ASH), (0.25, 0.379, tint("ink", 0.72))):
        slab(c, x, y, a, b, f)
    for a in (-0.17, -0.08, 0.02, 0.17, 0.25):
        h = np.sqrt((R - 0.02) ** 2 - a * a)
        c.segment((x - h, y + a), (x + h, y + a), color="ink", width=0.6)


def fire(c, x, y):
    slab(c, x, y, -0.379, 0.04, ROCK)
    for k, (h, off) in enumerate(((0.35, 0), (0.27, -0.03), (0.17, 0.02))):         # flows on flows, like stairs
        c.polygon(put([(-h, 0.04 + 0.06 * k), (h, 0.04 + 0.06 * k), (h - 0.02, 0.1 + 0.06 * k), (-h + 0.02, 0.1 + 0.06 * k)], x + off, y), fill=MELT, color="ink", width=0.6)
    c.path([(x, y + 0.2), (x, y - 0.36)], color="ink", width=3.4)
    c.path([(x, y + 0.21), (x, y - 0.37)], color=MELT, width=2.2)
    for v, h in ((-0.1, 0.25), (-0.24, 0.2)):
        c.polygon(sh.tube(np.array([(x - h, y + v), (x + h, y + v)]), np.array([0.055, 0.055])), fill=tint("ink", 0.35), color="ink", width=0.5)


def heat(c, x, y):
    slab(c, x, y, -0.379, 0.08, SEA)
    c.path([(x + 0.375 * np.cos(t), y + 0.08) for t in (np.pi, 0)], color="water", width=0.8)
    thermometer(c, x, y - 0.2, 0.46, level=0.78)


def breath(c, x, y):
    slab(c, x, y, -0.2, 0.379, tint("water", 0.72))
    slab(c, x, y, -0.379, -0.2, tint("ink", 0.35))
    for u, t in ((-0.16, 10), (0.03, 175), (0.2, -12)):
        claraia(c, x + u, y - 0.18, 0.13, turn=t, fine=False, width=0.5)
    for u, v, r in ((-0.1, 0.2, 0.03), (0.08, 0.1, 0.022), (0.14, 0.25, 0.026), (-0.02, 0.05, 0.016)):
        c.circle((x + u, y + v), r, fill="white", color="water", width=0.6, n=20)


def lived(c, x, y):
    skull(c, x - 1.12, y - 0.47, 0.0155, width=0.6)
    claraia(c, x - 0.17, y - 0.2, 0.25, fine=False, width=0.6)


def back(c, x, y):
    slab(c, x, y, -0.379, -0.17, tint("muted", 0.7))
    microbe_mound(c, x - 0.15, y - 0.17, 0.3, 0.13, layers=4)
    branching_coral(c, x + 0.14, y - 0.18, 0.36)


STOPS = [
    (0.62, 2.42, world, ["The Permian", "world"]),
    (1.88, 2.42, clay, ["The clay", "at Meishan"]),
    (3.14, 2.42, fire, ["Fire in", "Siberia"]),
    (4.4, 2.42, heat, ["Heat", "and acid"]),
    (0.95, 0.77, breath, ["Water without", "oxygen"]),
    (2.6, 0.77, lived, ["Who ended", "and who lived"]),
    (4.25, 0.77, back, ["The slow", "return"]),
]


@figure("e4-12-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a drawing in a circle: a sea lily and a shell; layers with two pale bands; lava "
            "above dark sheets; a thermometer in water; a dark sea floor; a flat shell and a skull with two tusks; a mound and a branching coral.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.42, 0.77, 1.56
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.1, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=2.0, arrow="->")
    for k, (x, y, draw, words) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color=None, width=0)
        draw(c, x, y)
        c.circle((x, y), R, fill=None, color="ink", width=1.0)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{words[0]}", words[1]])
