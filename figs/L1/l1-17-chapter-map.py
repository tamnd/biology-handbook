"""L1, Chapter 17, fig:l1-17-chapter-map (index.md). The seven stops of the chapter in two rows. Our own drawing."""

import math

from _l1_17 import CODE, GLOW, GREEN, NIGHT, WATER, bend, box, cone, flower, house, lamp, mangrove, moth, peak, tint, tree, w, words  # noqa: F401
from bhb.figlib import figure

W, H = w(0.95), 3.35
R = 0.46
TOP, LOW = 2.68, 0.98


def warm(c, x, y):
    house(c, x - 0.30, x + 0.10, y - 0.26, 0.44, floors=2, wide=2, lit=((1, 0),), roof=0.14, width=0.6)
    box(c, x + 0.22, x + 0.28, y - 0.12, y + 0.26, "white", width=0.7)
    c.circle((x + 0.25, y - 0.16), 0.065, fill="accent", color="ink", width=0.7)
    box(c, x + 0.235, x + 0.265, y - 0.12, y + 0.10, "accent", edge=None)


def light(c, x, y):
    cone(c, x + 0.05, y + 0.20, y - 0.30, 0.22)
    lamp(c, x - 0.12, y - 0.30, 0.58, arm=0.17, width=1.6)
    moth(c, x + 0.27, y + 0.16, 0.18, -50)
    moth(c, x + 0.12, y - 0.04, 0.17, 30)


def squares(c, x, y):
    for i in range(4):
        for j in range(4):
            box(c, x - 0.30 + 0.15 * i, x - 0.17 + 0.15 * i, y - 0.30 + 0.15 * j, y - 0.17 + 0.15 * j, tint("membrane", 0.45) if i < 2 else GREEN, width=0.5)


def strip(c, x, y):
    box(c, x - 0.30, x + 0.30, y - 0.26, y + 0.26, tint("membrane", 0.72), width=0.7)
    for k in range(5):
        c.segment((x - 0.24, y - 0.02 + 0.055 * k), (x + 0.24, y - 0.02 + 0.055 * k), color=tint("membrane", 0.2), width=0.7)
    c.segment((x - 0.30, y - 0.08), (x + 0.30, y - 0.08), color="ink", width=0.6)
    for k in range(5):
        flower(c, x - 0.22 + 0.11 * k, y - 0.25, 0.10, r=0.022)


def climb(c, x, y):
    peak(c, x, y - 0.24, 0.36, 0.50, [(0.45, 0.72, tint("accent", 0.6))], width=0.8)
    c.arrow((x + 0.30, y + 0.02), (x + 0.16, y + 0.24), color="ink", width=1.0)
    moth(c, x - 0.24, y + 0.18, 0.18, 20)


def shore(c, x, y):
    c.polygon([(x - 0.42, y - 0.18), (x + 0.42, y - 0.18), (x + 0.36, y - 0.28), (x - 0.36, y - 0.28)], fill=WATER, color=None)
    c.path([(x - 0.42 + 0.84 * k / 60, y - 0.18 + (0.05 * math.exp(-k / 26)) * math.sin(k / 60 * 2 * math.pi * 6)) for k in range(61)], color="water", width=1.1)
    mangrove(c, x + 0.10, y - 0.24, 0.27, pencils=(-0.7, 0.55, 0.8), width=0.6)


def works(c, x, y):
    for m in (-1, 1):
        box(c, x + 0.22 * m - 0.14, x + 0.22 * m + 0.14, y - 0.20, y + 0.14, tint("membrane", 0.85), width=0.7)
        tree(c, x + 0.22 * m, y - 0.18, 0.28, width=0.5)
    for v in (-0.05, 0.0):
        c.segment((x - 0.04, y + v), (x + 0.04, y + v), color="ink", width=1.0)
    words(c, x, y + 0.27, "?")


STOPS = [
    (0.64, TOP, warm, ["A warm", "night"]), (1.88, TOP, light, ["Lamps, rats", "and owls"]), (3.12, TOP, squares, ["The land", "we use"]),
    (4.36, TOP, strip, ["The field", "and its edge"]), (0.90, LOW, climb, ["Moths", "that climb"]), (2.50, LOW, shore, ["What a", "mangrove does"]),
    (4.10, LOW, works, ["What", "works"]),
]


@figure("l1-17-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows: a house and a thermometer, a street lamp with moths, a grid of squares, a field with flowers, a mountain with a moth,"
            " a tree on stilt roots with a wave, and two squares of forest with an equals sign and a question mark.")
def chapter_map(c):
    c.view(0, W, 0, H)
    r, xr, xl, mid = 0.12, 4.94, 0.10, 1.66
    q = [math.radians(9 * k) for k in range(11)]
    c.path([(0.10, TOP)] + [(xr - r + r * math.sin(t), TOP - r + r * math.cos(t)) for t in q] + [(xr - r + r * math.cos(t), mid + r - r * math.sin(t)) for t in q]
           + [(xl + r - r * math.sin(t), mid - r + r * math.cos(t)) for t in q] + [(xl + r - r * math.cos(t), LOW + r - r * math.sin(t)) for t in q] + [(4.94, LOW)],
           color="muted", width=1.1, arrow="->")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        words(c, x, y - R - 0.13, f"{k + 1}~~{title[0]}", *title[1:])
